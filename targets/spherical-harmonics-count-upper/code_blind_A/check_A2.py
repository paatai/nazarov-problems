# Checks for statement A2, Theorem 5 (evidence only).
# f(x) = Re sum_j c_j (v_j . x)^n with null vectors v_j in C^3 (v_j.v_j = 0) is a spherical harmonic of degree n; F is its extension to C^3.
import numpy as np
from numpy.polynomial import legendre as L
from scipy.special import i0, i0e
rng=np.random.default_rng(3)
def null_vectors(m):
    out=[]
    for _ in range(m):
        Q,_=np.linalg.qr(rng.normal(size=(3,3))); out.append(Q[:,0]+1j*Q[:,1])
    return np.array(out)
def make(n,kind):
    if kind=='sectoral': V=np.array([[1,1j,0]]); c=np.array([1.0+0j])
    elif kind=='zonal':
        al=2*np.pi*np.arange(4*n+4)/(4*n+4); V=np.stack([1j*np.cos(al),1j*np.sin(al),np.ones_like(al)],1); c=np.ones(len(al))+0j
    else: V=null_vectors(3*n+3); c=rng.normal(size=len(V))+1j*rng.normal(size=len(V))
    F=lambda z: .5*((z@V.T)**n@c+(z@V.conj().T)**n@c.conj())
    return F
def Pn(n,x):
    a=np.zeros(n+1); a[n]=1; return L.legval(x,a)
nx,nph=400,1200
gx,gw=L.leggauss(nx); ph=2*np.pi*(np.arange(nph)+.5)/nph+0.1234567
S=np.stack([np.outer(np.sqrt(1-gx**2),np.cos(ph)),np.outer(np.sqrt(1-gx**2),np.sin(ph)),np.outer(gx,np.ones(nph))],-1).reshape(-1,3)
W=(np.outer(gw,np.ones(nph))/(2*nph)).ravel()
worst=np.inf
for n in (1,2,3,5,8,12):
    for kind in ('zonal','sectoral','random','random'):
        F=make(n,kind); f=np.real(F(S.astype(complex)))
        msq=np.sum(W*f**2); kappa=.5*np.log(msq)-np.sum(W*np.log(np.abs(f)))
        # random frames: mean square on the complex orbit, number of real zeros on great circles
        G=4000; fine=2*np.pi*(np.arange(6000)+.3)/6000; E=np.exp(1j*np.outer(fine,np.arange(n,-n-1,-1))); A=rng.normal(size=(G,3,3)); Q=np.linalg.qr(A)[0]
        idev=0
        for t in (.1/n,1./n,3./n):
            z=Q[:,:,0]*np.cosh(t)+1j*Q[:,:,1]*np.sinh(t)
            idev=max(idev,abs(np.mean(np.abs(F(z))**2)/(msq*Pn(n,np.cosh(2*t)))-1))
        s=2*np.pi*np.arange(2*n+2)/(2*n+2); cnt=[]; jen=np.inf
        for q in ([] if kind=='sectoral' else Q[:600]):
            vals=np.real(F((np.outer(np.cos(s),q[:,0])+np.outer(np.sin(s),q[:,1])).astype(complex)))
            c=np.fft.fft(vals)/len(s); coef=np.array([c[(k)%len(s)] for k in range(n,-n-1,-1)])
            r=np.roots(coef); r=r[np.abs(r)>0]; g=np.sign(np.real(E@coef)); nr=int(np.sum(g!=np.roll(g,1))); cnt.append(nr)   # sign changes on the circle
            t=1./n; lam=np.log(np.abs(r)); jen=min(jen,np.sum(np.maximum(t-np.abs(lam),0))/2-t*nr/2)
        H=2*np.pi*n if kind=='sectoral' else np.pi*np.mean(cnt)   # exact for the 2n half-meridians, else Crofton (Monte Carlo)
        T=np.geomspace(.05/n,40./n,200); B=2*np.pi/T*(.5*np.log(Pn(n,np.cosh(2*T)))+kappa); ratio=np.min(B)/H; worst=min(worst,ratio)
        print(f'n={n:2d} {kind:8s} kappa={kappa:.4f} H1(Z)~{H:.3f} best bound {np.min(B):.3f} ratio {ratio:.3f}; dev of mean square {idev:.3f}; Jensen {"(exact length)" if kind=="sectoral" else ("ok" if jen>-1e-3 else "FAILS")}',flush=True)
print('smallest ratio bound/length (Monte Carlo length):',round(worst,4))
x=np.concatenate([np.linspace(.01,30,300000),np.geomspace(30,1e6,200000)])
for K in (0.25,0.5,1,3):
    y=(np.log(i0e(x))+x+2*K)/x; print(f'Theta({K}) = {y.min():.5f} at 2tau={x[y.argmin()]:.3f}; Theta/j1 = {y.min()/2.404825557695773:.5f}')
s=sum(4.0**k/float(np.prod(np.arange(1,k+1,dtype=float)))**2 for k in range(0,25)); print('I_0(4) =',s,' (log I_0(4)+1)/(4 j1) =',(np.log(s)+1)/4/2.404825557695773)

# Curated by Paata Ivanisvili
# Evidence only: K_S = <A_S^{-1}1,1> with A_S = compression to S of the weight rho = (sum of w_j * 1_{R\I_j}), I_j intervals containing 0.
# Theorem 4 says K_S <= K_J for |J| = |S|. Also: energies of the transfer operator g = Lf.
import numpy as np
rng=np.random.default_rng(1)
gx,gw=np.polynomial.legendre.leggauss(24)
def nodes(S):
    x=[];w=[]
    for a,b in S:
        x.append((a+b)/2+(b-a)/2*gx); w.append((b-a)/2*gw)
    return np.concatenate(x),np.concatenate(w)
def kern(d,al,be):   # int_{-al}^{be} e^{-2 pi i d xi} d xi
    out=np.full(d.shape,al+be,dtype=complex); m=np.abs(d)>1e-13
    out[m]=(np.exp(2j*np.pi*d[m]*al)-np.exp(-2j*np.pi*d[m]*be))/(2j*np.pi*d[m])
    return out
def K(S,I,W):
    x,w=nodes(S); s=np.sqrt(w); d=x[:,None]-x[None,:]
    A=sum(W)*np.eye(len(x),dtype=complex)
    for (al,be),c in zip(I,W): A-=c*s[:,None]*kern(d,al,be)*s[None,:]
    return float(np.real(s @ np.linalg.solve(A,s)))
worst=0
for trial in range(400):
    m=rng.integers(2,5); L=rng.dirichlet(np.ones(m)); g=rng.exponential(rng.choice([.05,.5,3.]),m-1)
    S=[];p=0
    for i in range(m):
        S.append((p,p+L[i])); p+=L[i]+(g[i] if i<m-1 else 0)
    r=rng.integers(1,4); I=[tuple(rng.uniform(0,1.3,2)) for _ in range(r)]; W=list(rng.uniform(.2,1,r))
    worst=max(worst,K(S,I,W)/K([(0,1)],I,W))
print('max of K_S/K_J over 400 random cases:',worst)
# transfer operator: high-frequency energies
def B_inv(S,y):
    a=[s[0] for s in S]; b=[s[1] for s in S]; l=sum(b)-sum(a)
    Pa=np.poly(a); Pb=np.poly(b); N=np.trim_zeros(Pa-Pb,'f')
    r=np.roots(np.polysub(l*Pa,y*N)); r=np.sort(r.real)
    dB=l*(np.polyval(np.polyder(Pa),r)*np.polyval(N,r)-np.polyval(Pa,r)*np.polyval(np.polyder(N),r))/np.polyval(N,r)**2
    return r,1/dB
S=[(0,.3),(.45,.8),(1.7,2.05)]; l=sum(b-a for a,b in S)
yy,wy=nodes([(0,l)]); xs=[B_inv(S,y) for y in yy]
print('sum 1/B\' deviates from 1 by at most',max(abs(t[1].sum()-1) for t in xs),'; all preimages in S:',all(any(a-1e-9<=v<=b+1e-9 for a,b in S) for t in xs for v in t[0]))
# energies off an interval I = (-al,be) containing 0: ||u||^2 - int_I |u^|^2 (exact finite window)
gl,wl=np.polynomial.legendre.leggauss(200)
def off(u,X,W,al,be):
    xi=(be-al)/2+(be+al)/2*gl; F=np.exp(-2j*np.pi*np.outer(xi,X)) @ (W*u)
    return float(np.sum(W*np.abs(u)**2)-np.sum((be+al)/2*wl*np.abs(F)**2))
bad=-9; x,w=nodes(S); mean=0
for trial in range(300):
    c=rng.normal(size=(6,2)) @ [1,1j]; k=rng.uniform(-3,3,6)
    f=lambda t:(np.exp(2j*np.pi*np.outer(np.atleast_1d(t),k)) @ c)
    gy=np.array([(f(t[0])*t[1]).sum() for t in xs]); fx=f(x)
    mean=max(mean,abs(np.sum(wy*gy)-np.sum(w*fx)))
    for _ in range(10):
        al,be=rng.uniform(0,4,2); bad=max(bad,(off(gy,yy,wy,al,be)-off(fx,x,w,al,be))/np.sum(w*np.abs(fx)**2))
print('int Lf - int f, largest error:',mean)
print('max of (energy of Lf off I - energy of f off I)/||f||^2 over 3000 cases (Lemma B: <= 0):',bad)

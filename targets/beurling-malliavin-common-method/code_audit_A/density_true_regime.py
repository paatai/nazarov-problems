# Curated by Paata Ivanisvili
# Independent check (evidence only) of Section 6, Steps 2-4, with the parameters of the proof: eps_1 = L^-6, cells |a| <= 4 inf_a l, r = L l.
# Window of a very distant block (local coordinates, B_c = 1).  Lambda: random background with multiple points plus heavy clusters (multiplicities up to 300).
# Reported: number of cells a in tau with more than d|a| points (must be 0), and max |S/(pi d) - 1| near the clusters; the claim is <= C/L.
import numpy as np
from numpy.fft import fft,ifft,fftfreq
rng=np.random.default_rng(23); d=1.0
# kernel rho = pi delta - (H Phi)' for |z|<=60 by quadrature of (3.2): rho = -H(g), g = -(Phi') - 1/x  (regular part), beyond: tail formula
def bump(t):
    a=np.where(t>0,np.exp(-1/np.maximum(t,1e-12)),0); b=np.where(t<1,np.exp(-1/np.maximum(1-t,1e-12)),0); return a/(a+b)
def g(x):
    ax=np.maximum(abs(x),1e-12); chi=1-bump(ax-1); h=1e-5; dchi=((1-bump(ax+h-1))-(1-bump(ax-h-1)))/(2*h)*np.sign(x)
    return dchi*np.log(4/ax)+np.where(ax<1,0,(1-chi)/np.where(ax<1,1,x))
u,w=np.polynomial.legendre.leggauss(4000)
def Hg(z):                                                   # (1/pi) pv int g(t)/(z-t) dt = (1/pi) int_0^oo (g(z-s)-g(z+s))/s ds
    s1=(u+1)*2.0; I=(w*2.0*(g(z-s1)-g(z+s1))/s1).sum()        # 0..4
    q=(u+1)/2/4.0; s2=1/q; return (I+(w/2/4.0*(g(z-s2)-g(z+s2))*s2).sum())/np.pi
zz=np.concatenate([np.linspace(0,8,1601),np.linspace(8.05,60,1040)]); rr=np.array([-Hg(z) for z in zz])
sgrid=np.linspace(0,2,200001)[1:]; mass=2*np.trapezoid((1-bump(sgrid-1))*np.log(4/sgrid),sgrid)
rho=lambda z:np.where(abs(z)<60,np.interp(abs(z),zz,rr),mass/np.pi/np.maximum(abs(z),1)**2)
print("int rho/pi = %.5f"%((2*np.trapezoid(rr,zz)+2*mass/np.pi/60)/np.pi),flush=True)
def run(L,W):
    e1=float(L)**-6; n=int(.35*W); pts=list(np.repeat(rng.uniform(0,W,n//2),2))+list(rng.uniform(0,W,n//3))
    ctr=W/2+rng.uniform(-.1,.1,6)*W
    for q,m in zip(ctr,(300,120,60,37,20,9)): pts+= [q]*(m//2)+list(q+rng.uniform(-3,3,m-m//2))
    p=np.sort(np.array(pts)); cnt=lambda a,b:np.searchsorted(p,b)-np.searchsorted(p,a)
    H=[]                                                      # maximal heavy cells, level by level
    size=float(W); a=np.array([0.0])
    while len(a) and size>2**-8:
        k=cnt(a,a+size); hv=k>d*size; H+= [(x+size/2,size) for x in a[hv]]; a=a[(k>0)&~hv]; a=np.concatenate([a,a+size/2]); size/=2
    H=np.array(H); big=H[H[:,1]>=H[:,1].max()/2]                # 2|c|(1+eps_1 W/|c|)^(-3/2) >= |c| here, so smaller cells never reach the maximum
    assert (1+e1*W/H[:,1].max())**1.5<2 and len(big)<200
    ell=lambda t:np.maximum(1,(2*big[:,1]*(1+e1*abs(np.atleast_1d(t)[:,None]-big[:,0])/big[:,1])**-1.5).max(1))
    cells=[]; size=float(W); a=np.array([0.0])
    while len(a):
        m=np.minimum(np.minimum(ell(a),ell(a+size)),ell(a+size/2)); ok=size<=4*m*(1-1e-9); cells.append(np.c_[a[ok],np.full(ok.sum(),size)]); a=a[~ok]; a=np.concatenate([a,a+size/2]); size/=2
    C=np.concatenate(cells); C=C[np.argsort(C[:,0])]; k=cnt(C[:,0],C[:,0]+C[:,1]); fill=d-k/C[:,1]
    x4,w4=np.polynomial.legendre.leggauss(6); T=(C[:,:1]+C[:,1:]*(x4+1)/2).ravel(); Wt=(C[:,1:]*w4/2*fill[:,None]).ravel()
    T=np.concatenate([p,T]); Wt=np.concatenate([np.ones(len(p)),Wt]); R=L*ell(T)
    xs=np.concatenate([ctr,ctr+rng.uniform(-1,1,6)*L*ell(ctr),W/2+rng.uniform(-.2,.2,60)*W]); S=[]
    for x in xs:
        z=(x-T)/R; s=(Wt*rho(z)/R).sum(); rx=L*ell(x)[0]; s+=d*mass/np.pi*rx*(1/x+1/(W-x)); S.append(s)      # tail outside the window: density d
    S=np.array(S)/np.pi/d
    print("L=%3d eps1=%.1e  points %d, heavy cells %d (max %g), cells %d, too full: %d,  l in [%g,%g],  max|S/(pi d)-1| = %.4f  (times L: %.2f)"%(L,e1,len(p),len(H),H[:,1].max(),len(C),(fill<-1e-12).sum(),(R/L).min(),(R/L).max(),abs(S-1).max(),L*abs(S-1).max()),flush=True)
for L,W in ((8,2**20),(16,2**21),(32,2**21)): run(L,W)

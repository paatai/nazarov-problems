# Curated by Paata Ivanisvili
# Theorem 6: how large is log(||f||_p/||P_t f||_p)/(t I_p(f)) in Gauss space, n=1? For t -> oo it tends to d/I_p(f), d = lowest degree of f.
import numpy as np
from numpy.polynomial.hermite_e import hermegauss
from scipy.optimize import minimize
x,wt=hermegauss(160); wt=wt/wt.sum()
def H(N):
    h=[np.ones_like(x),x]
    for k in range(1,N): h.append((x*h[k]-np.sqrt(k)*h[k-1])/np.sqrt(k+1))
    return np.array(h[:N+1])
rng=np.random.default_rng(3)
def low(p,d,D,st=30):       # min of I_p/d over real f with degrees d..D
    B=H(D)[d:]; lev=np.arange(d,D+1.); b=(9,)
    def q(c): f=c @ B; return (wt*np.abs(f)**(p-2)*f*((c*lev) @ B)).sum()/(wt*np.abs(f)**p).sum()/d
    for _ in range(st):
        o=minimize(q,rng.normal(size=D-d+1)*np.exp(-rng.uniform(0,1.5)*np.arange(D-d+1)),method='BFGS',options=dict(maxiter=400)); b=min(b,(o.fun,tuple(o.x/np.abs(o.x).max())),key=lambda z:z[0])
    return b
for p in (4.,6.):
    for d,D in ((4,8),(4,10),(8,14),(12,20)):
        v,c=low(p,d,D); print("p=%g degrees %d..%d: min I_p/d = %.4f, so the ratio for t -> oo is %.4f; coefficients %s"%(p,d,D,v,1/v,np.round(c,3).tolist() if D<=8 else '...'))
B=H(8); v,c=low(4.,4,8); c=np.r_[np.zeros(4),c]; lev=np.arange(9.); f=c @ B; I=(wt*f**3*((c*lev) @ B)).sum()/(wt*f**4).sum()
for t in (1.,4.,20.): g=(c*np.exp(-t*lev)) @ B; print("  same f, p=4, t=%g: %.4f"%(t,np.log((wt*f**4).sum()/(wt*g**4).sum())/4/(t*I)))

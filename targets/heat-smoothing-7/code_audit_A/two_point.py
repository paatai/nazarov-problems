# Curated by Paata Ivanisvili. Two-point inequality of Section 4.7 for scalars and for vectors in a plane; Hoelder constant of h^{-1}.
import numpy as np
from scipy.optimize import minimize
Phi=lambda x,p:np.linalg.norm(x)**(p-2)*x; h=lambda x,p:np.linalg.norm(x)**(p/2-1)*x
def R(v,p,k):
    a,b=v[:k],v[k:]; den=np.sum((h(a,p)-h(b,p))**2)
    return np.dot(Phi(a,p)-Phi(b,p),a-b)/den if den>1e-14 else np.nan
def Hq(v,th,k):
    y,z=v[:k],v[k:]; g=lambda x:np.linalg.norm(x)**(th-1)*x; d=np.linalg.norm(y-z)
    return np.linalg.norm(g(y)-g(z))/d**th if d>1e-12 else 0
rng=np.random.default_rng(3)
for p in (2.05,2.5,3.,4.):
    for k in (1,2):
        lo,hi,hc=9,0,0
        for s in range(60):
            v0=rng.normal(size=2*k)
            r=minimize(lambda v:R(v,p,k) if np.isfinite(R(v,p,k)) else 9,v0,method="Nelder-Mead",options=dict(maxiter=3000,xatol=1e-9,fatol=1e-12)); lo=min(lo,r.fun)
            r=minimize(lambda v:-(R(v,p,k) if np.isfinite(R(v,p,k)) else 0),v0,method="Nelder-Mead",options=dict(maxiter=3000,xatol=1e-9,fatol=1e-12)); hi=max(hi,-r.fun)
            r=minimize(lambda v:-Hq(v,2/p,k),v0,method="Nelder-Mead",options=dict(maxiter=3000,xatol=1e-9,fatol=1e-12)); hc=max(hc,-r.fun)
        print("p=%.2f dim=%d: inf R=%.4f (4(p-1)/p^2=%.4f)  sup R=%.4f  Hoelder const of h^-1=%.4f (2^(1-2/p)=%.4f)"%(p,k,lo,4*(p-1)/p**2,hi,hc,2**(1-2/p)))

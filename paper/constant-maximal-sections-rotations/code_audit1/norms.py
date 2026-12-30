# Curated by Paata Ivanisvili
# sup|f|+sup|grad f| against max(|f|+|grad f|+|Hess f|) for zonal functions f=F(s) on S^2 (Hessian eigenvalues F'', F' cot s; operator norm and Hilbert-Schmidt norm)
import numpy as np
from scipy.optimize import minimize
s=np.linspace(1e-4,np.pi-1e-4,1500)
def ratio(c,ks,hs):
    F=sum(a*np.cos(k*s) for a,k in zip(c,ks)); D=sum(-a*k*np.sin(k*s) for a,k in zip(c,ks)); DD=sum(-a*k*k*np.cos(k*s) for a,k in zip(c,ks))
    e2=D/np.tan(s); H=np.sqrt(DD**2+e2**2) if hs else np.maximum(abs(DD),abs(e2))
    return (abs(F).max()+abs(D).max())/(abs(F)+abs(D)+H).max()
rng=np.random.default_rng(0)
for name,ks in (('all k<=7',range(0,8)),('odd k<=9',range(1,10,2))):
    for hs in (0,1):
        best=max((minimize(lambda c:-ratio(c,ks,hs),rng.normal(size=len(ks))/(1+np.array(list(ks)))**2,method='Nelder-Mead',options=dict(maxiter=4000)) for _ in range(12)),key=lambda r:-r.fun)
        print(name,'HS' if hs else 'operator','largest quotient found %.3f'%(-best.fun),np.round(best.x/abs(best.x).max(),3))

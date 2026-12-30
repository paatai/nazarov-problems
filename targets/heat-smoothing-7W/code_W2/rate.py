# Curated by Paata Ivanisvili
# n = 1, Gauss space: minimise Q(f) = E|f|^(p-2) f Nf / (d E|f|^p) over real f with Hermite degrees d..D; compare with 2/p and 1/(p-1)
import numpy as np
from scipy.optimize import minimize
x=np.linspace(-46,46,6001); dx=x[1]-x[0]
rng=np.random.default_rng(0)
for p in (3,4,6):
    h=[np.exp(-x*x/(2*p))*(2*np.pi)**(-1/(2*p))]; h.append(x*h[0])
    for k in range(1,260): h.append((x*h[-1]-np.sqrt(k)*h[-2])/np.sqrt(k+1))
    Hm=np.array(h)
    for d in (2,6,16,40,80):
        D=min(3*d+12,250); ks=np.arange(d,D+1); S=Hm[d:D+1]
        nrm=(np.sum(np.abs(S)**p,1)*dx)**(1/p); S=S/nrm[:,None]
        def fun(c):
            f=c @ S; g=(c*ks) @ S; a=np.abs(f); N=np.sum(a**(p-2)*f*g)*dx; P=np.sum(a**p)*dx; q=N/P
            u=a**(p-2)*f*dx
            return q/d,((S @ ((p-1)*a**(p-2)*g*dx)+ks*(S @ u))/P-q*p*(S @ u)/P)/d
        best=9; s=p/(2*(p-1)); X=2*np.sqrt(s*d)
        for t in range(9):
            if t<6:
                XX=X*(1+0.08*t); F=np.exp(XX*x/p-XX*XX/(2*p)); 
                c0=np.array([np.exp(-0.5*(0)) for _ in ks]); tau=XX/p
                lg=ks*np.log(tau)-0.5*np.cumsum(np.log(np.maximum(1,np.arange(1,D+1))))[ks-1]; c0=np.exp(lg-lg.max())*nrm/nrm.max()
            else: c0=rng.normal(size=len(ks))/ks**(rng.random()*2)
            c0=c0/np.linalg.norm(c0); res=minimize(fun,c0,jac=True,method="L-BFGS-B",options=dict(maxiter=6000,maxfun=9000)); best=min(best,res.fun)
        print("p",p,"d",d,"min Q",round(best,4)," 2/p",round(2/p,4)," 1/(p-1)",round(1/(p-1),4),flush=True)

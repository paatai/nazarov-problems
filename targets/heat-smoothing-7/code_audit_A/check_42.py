# Curated by Paata Ivanisvili. (4.2) of constructor_A.md: for f in T_d, d <= (1-e^{-2T1})^{-1/L} Q(t1). Minimize the quotient over f in T_d.
import numpy as np
from scipy.optimize import minimize
rng=np.random.default_rng(21); worst=9
for n,d in ((5,2),(6,3),(7,3)):
    N=1<<n; lev=np.array([bin(k).count("1") for k in range(N)]); flip=[np.arange(N)^(1<<i) for i in range(n)]; idx=np.where(lev>=d)[0]
    H=np.array([[1.0]])
    for _ in range(n): H=np.block([[H,H],[H,-H]])
    P=lambda t,u:H @ (np.exp(-t*lev)*(H @ u))/N
    def quot(a,q,t1,T1,L):
        c=np.zeros(N); c[idx]=a; f=H @ c; u=P(t1,f); g=P(T1,u*u); G=P(T1,sum(((u-u[fl])/2)**2 for fl in flip)); w=g**q; s=w.sum()
        if s<1e-280: return 9.
        Q=(np.sum(w*G/g)+(L+1)/2*np.sum(w*sum((g-g[fl])/2 for fl in flip)/g))/s
        return Q*(1-np.exp(-2*T1))**(-1/L)/d
    for q in (1.1,1.6,2.):
        for t1,T1,L in ((0.,.02,1.),(.05,.1,3.),(0.,.005,6.),(.2,.5,.5)):
            for s in range(3):
                r=minimize(quot,rng.normal(size=len(idx)),args=(q,t1,T1,L),method="L-BFGS-B",options=dict(maxiter=150)); worst=min(worst,r.fun)
print("min of Q(t1)(1-e^{-2T1})^{-1/L}/d over f in T_d: %.4f (claim >= 1)"%worst)

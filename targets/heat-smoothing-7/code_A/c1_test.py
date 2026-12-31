# Curated by Paata Ivanisvili
# test of (C1): E[a g^{a-1}(Ng)^2+(1-a) Ng N(g^a) - g^{1-a}(N g^a)^2] >= 0
import numpy as np, sys
from scipy.optimize import minimize
rng=np.random.default_rng(int(sys.argv[1]) if len(sys.argv)>1 else 0)
def mk(n):
    M=2**n; return [np.arange(M)^(1<<i) for i in range(n)]
def N(u,fl): return sum((u-u[f])/2 for f in fl)
def ratio(h,a,fl):
    h=np.clip(h,-25,25); g=np.exp(h-h.max()); A=N(g,fl); B=N(g**a,fl)
    t1=a*g**(a-1)*A**2; t2=(1-a)*A*B; t3=g**(1-a)*B**2
    return np.sum(t1+t2-t3)/np.sum(t1+abs(t2)+t3+1e-300)
for n in (1,2,3,4):
    fl=mk(n)
    for a in (.1,.3,.5,.7,.9):
        best=1
        for tr in range(12 if n<4 else 6):
            h0=rng.normal(size=2**n)*rng.choice([.1,1,4]); r=minimize(ratio,h0,args=(a,fl),method='L-BFGS-B',options=dict(maxiter=150)); best=min(best,r.fun)
        print(n,a,"min ratio %.3e"%best,flush=True)

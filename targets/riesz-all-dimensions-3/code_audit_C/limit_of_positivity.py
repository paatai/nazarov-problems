# Curated by Paata Ivanisvili
# Hostile audit of constructor_C.md: how large can kappa be for POSITIVE measures? (floating point, not used in any proof)
# Model: equal clusters at log-distances 0,L,2L,... in one direction, smeared in many orthogonal directions, so that all
# cosines equal c in (0,1) (possible in the limit of large dimension d). Per cluster: Q/E = [q(0)+2 sum_k q(kL)]/[P(0)+2 sum_k P(kL)].
import numpy as np
def ratio(lam,h,L,c,K=60):
    k=np.arange(1,K+1); u=k*L
    lD=np.log(2*np.cosh(np.minimum(u,300))-2*c); lD=np.where(u>300,u,lD); l0=np.log(2-2*c)
    rel=np.exp(-lam*(lD-l0)); lp=-lam*(lD-l0)
    coth=1-2*np.sinh(np.minimum(u,300))*np.tanh(h*u)/np.exp(lD)
    lc=np.logaddexp(h*u,-h*u)-np.log(2)
    q=np.exp(lp+lc)*coth
    return (1+2*q.sum())/(1+2*rel.sum())
def worst(lam,h):
    best=9
    for L in np.logspace(-3,1,161)*4/np.sqrt(lam)*3:
        for c in 1-np.logspace(-6,-0.001,140):
            r=ratio(lam,h,L,c)
            if r<best: best=r; arg=(L,c)
    return best,arg
print(" lambda   s     kappa          min Q/E on arrays of equal clusters   (L,c)    1-kappa/(s-1)")
for lam in [3,5,10,30,100,1000]:
    s=2*lam+1
    for name,h in [("(s+1)/2",(lam+1)/2),("(s+3)/2",(lam+2)/2),("(s+7)/2",(lam+4)/2),("0.6(s-1)",.6*lam),("0.75(s-1)",.75*lam),("0.98(s-1)",.98*lam)]:
        if h>=lam: continue
        b,a=worst(lam,h); print("%6g %6g  %-10s %12.4f     (%.3f,%.4f)   %.3f"%(lam,s,name,b,a[0],a[1],1-h/lam))

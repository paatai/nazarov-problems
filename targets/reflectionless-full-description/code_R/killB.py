# Curated by Paata Ivanisvili
# weights lam^{|j|}, j=-n..m; equilibrium with common field value (force differences) i.e. minimise energy with confinement -> compare gap ratios near 0
import numpy as np
from scipy.optimize import least_squares
def equil(w,b):
    N=len(w)
    def pos(g): return np.concatenate([[0],np.cumsum(np.exp(g))])
    def F(g):
        p=pos(g); d=p[:,None]-p[None,:]; np.fill_diagonal(d,1); K=np.sign(d)*np.abs(d)**-b; np.fill_diagonal(K,0)
        f=K @ w; W=w.sum(); cm=(w*p).sum()/W
        return np.concatenate([(f-(p-cm)*1.0)*1.0])      # harmonic confinement, scale free afterwards
    g=np.log(np.maximum(w[:-1]+w[1:],1e-9))-np.log(w.sum())*0.5
    r=least_squares(F,g,xtol=1e-15,ftol=1e-15,gtol=1e-15,max_nfev=4000); return pos(r.x),abs(r.fun).max()/ (1+abs(w).sum()**.5)
for b in (0.5,):
  for lam in (1.0,1.5,3.0):
    for (n,m) in ((6,6),(8,8),(6,9),(6,12),(4,12)):
        j=np.arange(-n,m+1); w=lam**np.abs(j).astype(float); w/=w.sum(); p,res=equil(w,b); i=n; g=np.diff(p)
        print("beta",b,"lam",lam,"n,m",n,m,"g(-1,0)/g(0,1)=%.5f g(1,2)/g(0,1)=%.5f"%(g[i-1]/g[i],g[i+1]/g[i]),"res %.1e"%res)

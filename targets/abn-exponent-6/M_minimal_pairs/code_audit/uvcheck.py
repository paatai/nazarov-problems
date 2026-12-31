# Curated by Paata Ivanisvili
# is the polynomial routine uvals reliable in the range used in island.py (<=5 components), cor3.py, omega.py? comparison with the collocation solver
import numpy as np
from cor3 import uvals,ivs
from fubini import solve,uval
rng=np.random.default_rng(7); 
for kmax,name in ((6,'k<=5 as in island.py'),(4,'k<=3 as T in cor3.py')):
    w=0
    for tr in range(600):
        k=rng.integers(1,kmax); L=rng.dirichlet(np.ones(k)*1.2)+.03; L/=L.sum(); G=10**rng.uniform(-1.7,.3,size=k-1); S=ivs(L,G); c,r,C=solve(sorted(S),14); s=np.array([-.6,0.,.7])
        a=np.concatenate([uval(c,r,C,i,s) for i in range(k)]); b=np.array(uvals(S,[ci+ri*q for ci,ri in zip(c,r) for q in s])); w=max(w,np.abs(a/b-1).max())
    print(name,': largest relative difference %.1e'%w)

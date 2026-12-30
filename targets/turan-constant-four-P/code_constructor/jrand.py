# Curated by Paata Ivanisvili
# Test of (J), |p(xi)| >= max_I|p| prod_k |xi-t_k|/|I|, for random SIMPLE irregular lists; usage: jrand.py seed runs
import sys,random,math
import numpy as np
sys.path.insert(0,'.')
import sp2
from sp2 import *
from jtest import testJ
ctx.prec=2600
random.seed(int(sys.argv[1]))
for it in range(int(sys.argv[2])):
    n=random.choice([20,40]); D=random.choice([2,3,4,6,9]); ty=random.choice(["iid","jit","two"])
    if ty=="iid": g=[D*random.uniform(.3,1.7) for _ in range(n-1)]
    elif ty=="jit": 
        lam=[D*(j+.35*random.uniform(-1,1)) for j in range(n)]; g=[lam[j+1]-lam[j] for j in range(n-1)]
    else: g=[random.choice([.4*D,1.6*D]) for _ in range(n-1)]
    lam=[0]; 
    for x in g: lam.append(lam[-1]+x)
    c=(lam[0]+lam[-1])/2; L=[(l-c,1) for l in lam]
    r=random.choice([1,2,3]); cs=[random.random() for _ in range(r)]; wd=random.choice([.01,.05,.15,.4])
    tz=np.array(sorted(min(max(random.choice(cs)+wd*(random.random()-.5),0.0),1.0) for _ in range(n-1)))+1e-6*np.arange(n-1)
    dm,xi,xs=testJ(L,tz); dist=np.min(np.abs(xi-tz))
    print("%.4f %-4s n=%d D=%d xi=%.3f (dist %.3f) x*=%.3f centers %s wd %.2f"%(dm,ty,n,D,xi,dist,xs,[round(c,2) for c in cs],wd),flush=True)

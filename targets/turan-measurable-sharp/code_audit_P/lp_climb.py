# Curated by Paata Ivanisvili
# hostile audit of N129 Theorem P: hill climbing over E (finite unions of intervals) and h|I|; quantity q = ratio / ((1/2)(4|I|/|E|)^N), must stay <= 1
import numpy as np, sys
from lp import ratio
rng=np.random.default_rng(int(sys.argv[1])); T=int(sys.argv[2])
def val(N,hL,p):
    p=np.sort(np.clip(p,0,1)); E=[(p[2*i],p[2*i+1]) for i in range(len(p)//2) if p[2*i+1]-p[2*i]>1e-3]
    if not E or hL<=.05: return -1,0
    r,d=ratio(N,hL,E,nx=13,ng=120)
    if not np.isfinite(r): return -1,d
    return r/(.5*(4/d)**N),d
res=[]
for N in (1,2,3,4):
  for band in ((.05,2),(2,2.2),(2.2,6.3),(6.3,14)):
    best=(-1,)
    for s in range(3):
        q=int(rng.integers(1,4)); p=np.sort(rng.random(2*q)); hL=rng.uniform(*band); v,d=val(N,hL,p); st=.15
        for k in range(T):
            p2=np.sort(np.clip(p+rng.normal(size=2*q)*st*(rng.random(2*q)<.5),0,1)); h2=float(np.clip(hL+rng.normal()*st,*band)); v2,d2=val(N,h2,p2)
            if v2>v: v,d,p,hL=v2,d2,p2,h2
            elif k%15==14: st*=.75
        if v>best[0]: best=(v,N,hL,d,np.round(p,3))
    print('N',N,'band',band,'max q',round(best[0],4),'hL',round(best[2],3),'delta',round(best[3],3),'E',best[4],flush=True)

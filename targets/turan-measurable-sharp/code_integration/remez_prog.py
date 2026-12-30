# Curated by Paata Ivanisvili
# is sup_I|p| <= T_N(2|I|/|E|-1) sup_E|p| for frequencies in an (N+1)-term progression and measurable E? linear programming, hill climbing over E and h|I|
import numpy as np, sys
sys.path.insert(0,'.')
from lp import ratio
rng=np.random.default_rng(int(sys.argv[1])); T=int(sys.argv[2])
def TN(N,y): return .5*((y+np.sqrt(y*y-1))**N+(y+np.sqrt(y*y-1))**(-N))
def val(N,hL,p):
    p=np.sort(np.clip(p,0,1)); E=[(p[2*i],p[2*i+1]) for i in range(len(p)//2) if p[2*i+1]-p[2*i]>2e-3]
    if not E or hL<=.05: return -1,0
    r,d=ratio(N,hL,E,nx=17,ng=160)
    return (r/TN(N,2/d-1) if np.isfinite(r) else -1),d
for N in (2,3,4,5):
  for band in ((.05,1),(1,3.2),(3.2,6.283),(6.284,8),(8,20)):
    best=(-1,)
    for s in range(3):
        q=int(rng.integers(1,4)); p=np.sort(rng.random(2*q)); hL=rng.uniform(*band); v,d=val(N,hL,p); st=.15
        for k in range(T):
            p2=np.sort(np.clip(p+rng.normal(size=2*q)*st*(rng.random(2*q)<.5),0,1)); h2=float(np.clip(hL+rng.normal()*st*3,*band)); v2,d2=val(N,h2,p2)
            if v2>v: v,d,p,hL=v2,d2,p2,h2
            elif k%12==11: st*=.75
        if v>best[0]: best=(v,hL,d,np.round(p,3))
    print('N',N,'band',band,'max ratio/T_N(2/d-1)',round(best[0],4),'hL',round(best[1],3),'delta',round(best[2],3),'E',best[3],flush=True)

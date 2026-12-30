# Curated by Paata Ivanisvili
# random search over the partition edges for given s, r=4
import sys, numpy as np, time
from count2 import *
s=int(sys.argv[1]); seed=int(sys.argv[2]); n=int(sys.argv[3]); rng=np.random.default_rng(seed); bestT=9; be=None
base=np.array([0.45,1.1,1.8])
for it in range(n):
    if it==0 and seed==0: ed=base
    else:
        c=be if (be is not None and rng.random()<0.75) else base
        ed=np.sort(np.abs(c+rng.normal(0,0.12,3)))
    lo=0.0 if rng.random()<0.7 or it==0 else 0.05*rng.integers(1,3)
    if np.min(np.diff(np.concatenate([[lo],ed])))<0.12: continue
    edges=[lo]+list(ed)+[np.inf]
    try: S=Setup(s,edges,nq=6)
    except Exception as e: continue
    b=best(S,(0.1,0.25),starts=2,seed=it)
    if b[0]<bestT:
        bestT=b[0]; be=ed; e=S.e0.sum()*b[1]; print('s=%d'%s,[round(float(v),3) for v in edges[:-1]],'T=%.5f fr=%.2f own=%.5f cross=%.5f'%(b[0],b[1],*S.parts(e,b[2])),'it',it,flush=True)

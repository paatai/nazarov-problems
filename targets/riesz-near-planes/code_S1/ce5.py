# Curated by Paata Ivanisvili
# random search over partition edges, r=5 intervals
import sys, numpy as np
from count2 import *
s=int(sys.argv[1]); seed=int(sys.argv[2]); n=int(sys.argv[3]); rng=np.random.default_rng(seed); bestT=9; be=None; bF=None
base=np.array([0.2,0.55,1.05,2.1])
for it in range(n):
    c=be if (be is not None and rng.random()<0.8) else base
    ed=c if (it==0 and seed==0) else np.sort(np.abs(c*(1+rng.normal(0,0.18,4))))
    if np.min(np.diff(np.concatenate([[0],ed])))<0.08: continue
    edges=[0.0]+list(ed)+[np.inf]
    S=Setup(s,edges,nq=5); b=best(S,(0.1,0.2),starts=2,seed=it)
    if b[0]<bestT:
        bestT=b[0]; be=ed; e=S.e0.sum()*b[1]; print('s=%d'%s,[round(float(v),3) for v in edges[:-1]],'T=%.5f fr=%.2f own=%.5f cross=%.5f'%(b[0],b[1],*S.parts(e,b[2])),'it',it,flush=True)

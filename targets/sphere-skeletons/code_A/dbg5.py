import numpy as np
from skel import *
N=7; seed=99; it=15
rng=np.random.default_rng([seed,it]); A=random_config(N,rng)
allf=[]
for t in range(8):
    while True:
        c=rng.standard_normal(3); c/=np.linalg.norm(c)
        if np.min(np.linalg.norm(A-c,axis=1))>0.3: break
    cs=chart_candidates(A,c)
    xs=[(x,r) for x,r in cs]
    res=[np.linalg.norm(field(x,A,1.0)) for x,_ in xs]
    print('chart',t,'n',len(xs),'nmax',sum(r<1 for _,r in xs),'resid max',max(res) if res else None)
    for x,r in xs:
        if all(np.linalg.norm(x-y)>1e-6 for y,_ in allf): allf.append((x,r))
print('union',len(allf),'max',sum(r<1 for _,r in allf))
for x,r in allf: print(np.round(x,6), round(r,6), np.linalg.norm(field(x,A,1.0)))
print('min dist between crit', min(np.linalg.norm(allf[i][0]-allf[j][0]) for i in range(len(allf)) for j in range(i)))

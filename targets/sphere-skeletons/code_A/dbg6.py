import numpy as np
from skel import *
from scipy.optimize import minimize
N=7; seed=99; it=15
rng=np.random.default_rng([seed,it]); A=random_config(N,rng)
print('min zero dist', min(np.linalg.norm(A[i]-A[j]) for i in range(N) for j in range(i)))
def g2(x):
    x=x/np.linalg.norm(x); f=field(x,A,1.0); return f@f
found=[]
r2=np.random.default_rng(0)
for t in range(3000):
    x=r2.standard_normal(3); x/=np.linalg.norm(x)
    if np.min(np.linalg.norm(A-x,axis=1))<0.02: continue
    res=minimize(g2,x,method='BFGS',options={'gtol':1e-14})
    y=res.x/np.linalg.norm(res.x)
    if g2(y)<1e-16 and np.min(np.linalg.norm(A-y,axis=1))>1e-3:
        if all(np.linalg.norm(y-z)>1e-5 for z in found): found.append(y)
print(len(found))
X3=[]
for t in range(8):
    while True:
        c=rng.standard_normal(3); c/=np.linalg.norm(c)
        if np.min(np.linalg.norm(A-c,axis=1))>0.3: break
    for x,r in chart_candidates(A,c):
        if all(np.linalg.norm(x-z)>1e-6 for z in X3): X3.append(x)
for y in found:
    d=min(np.linalg.norm(y-z) for z in X3)
    print(np.round(y,6), 'dist to chart set', d, 'dist to zeros', np.min(np.linalg.norm(A-y,axis=1)))

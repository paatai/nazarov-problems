import numpy as np, sys
from skel import *
N=3
rng=np.random.default_rng(1)
for it in range(38):
    A=random_config(N,rng)
it=37
print('A',A)
X3,kinds,rps,ok=critical_points(A,np.random.default_rng(100+it))
print('crit',X3,kinds,rps)
maxima=X3[kinds==1]; saddles=X3[kinds==-1]
m=maxima[0]
for j,s in enumerate(saddles):
    lu,vu,ls,vs,e1,e2=hessian_dirs(s,A)
    print('saddle',j,s,'lu',lu,'ls',ls)
    for sg in (1.0,-1.0):
        for r in (0.3,0.1,0.03,0.01):
            x0=s+sg*1e-6*vs; x0/=np.linalg.norm(x0)
            k,xe,L,md,st=trace(x0,A,-1.0,maxima,np.array([r]),np.zeros((0,3)),50.0,1e-10,0.05)
            print('  sg',sg,'r',r,'k',k,'L',round(L,4),'ang',round(tangent_angle(m,xe),4),'st',st)

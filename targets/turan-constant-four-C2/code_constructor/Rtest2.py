# Curated by Paata Ivanisvili
# test of |q(x)| >= |q(b)| prod |x-t_k| for q with zeros t_k in [0,1], b, x in [0,1], gaps <= h
import numpy as np, sys
from mpmath import mp, matrix, det, mpf, expj, log, fabs
mp.dps=60
rng=np.random.default_rng(int(sys.argv[1]) if len(sys.argv)>1 else 0)
def V(L,T):
    n=len(L); M=matrix(n,n)
    for i in range(n):
        for k in range(n): M[i,k]=expj(mpf(L[i])*mpf(T[k]))
    return fabs(det(M))
for h in (.65,1.39,2.19,3.0,4.5):
    mn=9
    for it in range(400):
        m=int(rng.integers(1,8)); g=rng.random(m)*h if rng.random()<.5 else np.where(rng.random(m)<.5,h,.05*h); L=np.concatenate([[0],np.cumsum(g+1e-3)])
        r=rng.random()
        if r<.4: t=rng.random(m)
        else: t=np.abs((rng.random(m)<rng.random()).astype(float)-.03*rng.random(m))
        b,x=rng.random(2)*(1 if rng.random()<.5 else .1)
        if rng.random()<.5: x=rng.random()
        if min(np.min(np.abs(t-x)),np.min(np.abs(t-b)))<1e-3 or (m>1 and np.min(np.diff(np.sort(t)))<1e-4): continue
        R=float(log(V(L,list(t)+[x])/V(L,list(t)+[b])))-np.log(np.abs(x-t)).sum(); mn=min(mn,R/m)
    print("h",h,"min R/m",mn,flush=True)

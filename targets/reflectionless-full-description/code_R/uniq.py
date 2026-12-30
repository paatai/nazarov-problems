# Curated by Paata Ivanisvili
# two-sided uniqueness: central gap ratios for the truncations (n left, N right) and (N left, n right), N = 34
import numpy as np
from ineq import solve
rng=np.random.default_rng(7)
for b in (0.3,0.7):
    for sig in (1.0,3.0):
        for rep in range(3):
            N=34; w=np.exp(sig*rng.normal(size=2*N+1)); c=N; out=[]
            for n in (2,5,10,18,26):
                r=[]
                for (L,R) in ((n,N),(N,n)):
                    x,e=solve(w[c-L:c+R+1],b); g=np.diff(x); r.append(np.log(g[L]/g[L-1])); assert e<1e-6,e
                out.append(abs(r[0]-r[1]))
            print("beta",b,"sigma",sig,"|log ratio difference| for n=2,5,10,18,26:",["%.1e"%v for v in out],flush=True)

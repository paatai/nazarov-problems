# Curated by Paata Ivanisvili
# Many runs: worst values over seeds. Errors (max), ratios left/right side (max, must be <= 1), slacks right-left (min, must be >= 0).
import sys, numpy as np
import test_B7 as T
from run_sets import sets
N=int(sys.argv[2]); seeds=int(sys.argv[3]); T.rng=np.random.default_rng(int(sys.argv[1])); worst={}
for name,K in sets(T.rng).items():
    for tau,mode in [(1.0,"max"),(0.5,"rand"),(0.05,"near"),(0.05,"rand")]:
        for _ in range(seeds):
            x,M=T.leja(K,N,tau,mode); r=T.analyse(x,M,-np.log(tau),int(T.rng.integers(0,max(1,N//2))),paths=60)
            for k,v in r.items():
                f=min if k in("pimin","cmin","lmin","hmin","s36","s37","s38") else max; worst[k]=v if k not in worst else f(worst[k],v)
    print(name,"done",flush=True)
print("N=%d"%N," ".join("%s=%.3g"%kv for kv in worst.items()),flush=True)

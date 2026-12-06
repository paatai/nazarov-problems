import numpy as np, time, sys
from explore import *
seeds = range(int(sys.argv[1]), int(sys.argv[2]))
totS=totN=cnt=0
for seed in seeds:
    Z = ginibre_zeros(100, seed)
    L = Land(Z)
    sk = skeleton(L, R=5.0)
    res, conf = analyse(L, sk, Rin=3.0)
    for k,(S,N,bad) in res.items():
        if not bad:
            totS+=S; totN+=N; cnt+=1
    print(seed, 'nsad', len(sk['sad']), 'nmax', len(sk['mx']), 'conf', conf, flush=True)
print('mean S', totS/cnt, 'mean N', totN/cnt, 'count', cnt)

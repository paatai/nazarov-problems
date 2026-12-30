# Curated by Paata Ivanisvili
# growth of the total positive cost with the level, four-corner Cantor set of ratio 0.2. All rates are positive EXCEPT for s=0.2, level 5 (min rate density -12): that line is not a Markov process and is not evidence.
import numpy as np
from dust_check import gen
from strategy_test import total_cost
for s in (0.05,0.2):
    for m in (2,3,4,5):
        P,mu,M,A0,L,fun=gen(0.2,m,0); n=len(P); Q=-fun(1+s); rng=np.random.default_rng(0); y=int(rng.integers(n)); oth=np.array([i for i in range(n) if i!=y]); r=np.abs(P[oth]-P[y]); res=[]
        for nm,sq in {'random':rng.permutation(oth),'near first':oth[np.argsort(r)],'far first':oth[np.argsort(-r)],'lexicographic':oth}.items():
            t=total_cost(P,Q,y,list(sq)); res.append('%s %.2f/%.2f'%(nm,t[0],t[1]))
        print('ratio 0.20 s=%.2f level %d n=%d min rate density %.1e : %s'%(s,m,n,(Q/mu[None,:])[~np.eye(n,dtype=bool)].min(),'; '.join(res)),flush=True)

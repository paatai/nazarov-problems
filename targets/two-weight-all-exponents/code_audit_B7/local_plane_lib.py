# Curated by Paata Ivanisvili
import numpy as np
def cloud(rng,K,mode):
    P=np.zeros((K,2)); sel=[rng.choice(4,2,replace=False) for _ in range(8)]
    for j in range(8):
        c=rng.choice(sel[j],K) if mode=='cantor' else rng.integers(0,4,K); P[:,0]+=2.**-(j+1)*(c%2); P[:,1]+=2.**-(j+1)*(c//2)
    P+=rng.uniform(0,2.**-8,(K,2))
    if mode=='slab': P[:,0]=.5+1e-2*P[:,0]
    return P

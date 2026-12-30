# Curated by Paata Ivanisvili
# Issue 10 of the report: probability that A_n (p = 1/2) contains a progression with l = 4 terms, that is, l*beta = 2.
import numpy as np
rng=np.random.default_rng(7)
def has4(A):
    S=set(A.tolist()); L=sorted(S)
    for i,a in enumerate(L):
        for b in L[i+1:]:
            d=b-a
            if b+d in S and b+2*d in S: return True
    return False
for n in (400,1600,6400,25600): print(n, np.mean([has4(rng.choice(np.arange(1,n+1),int(n**.5),replace=False)) for _ in range(400)]))

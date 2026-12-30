# Curated by Paata Ivanisvili
# Z(q,S): largest size of I in Z/q such that some u = 1 + sum_{r in S} c_r e(jr/q) vanishes on I.
# u exists iff the constant vector is in the span of the columns r in S restricted to I.
import itertools, math
import numpy as np
def Z(q, S):
    F = np.exp(2j*np.pi*np.outer(np.arange(q), np.arange(q))/q)
    for size in range(q, 0, -1):
        for I in itertools.combinations(range(1, q), size-1):          # translation: we may assume 0 in I
            I = (0,)+I
            A = F[np.ix_(I, S)]
            c, *_ = np.linalg.lstsq(A, -np.ones(size, complex), rcond=None)
            if np.linalg.norm(A @ c+1) < 1e-9: return size
    return 0
bad = 0
for q in (3,5,7,11):
    for s in range(1, min(q,4)):
        for S in itertools.combinations(range(1,q), s):
            z = Z(q,S)
            if z > s: bad += 1
print("primes 3,5,7,11, |S|<=3: number of violations of Z<=|S|:", bad)
print("Z(q,{r})=gcd(q,r) for q<=12:", all(Z(q,(r,))==math.gcd(q,r) for q in range(2,13) for r in range(1,q)))
print("composite q can exceed |S|: Z(6,(2,4)) =", Z(6,(2,4)), " Z(8,(4,)) =", Z(8,(4,)), " Z(9,(3,6)) =", Z(9,(3,6)))

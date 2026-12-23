# Curated by Paata Ivanisvili
# Hostile audit A, Theorem 1: vol_k(K|H) in R^d (support function restricted to H) against Cauchy's formula for the body of revolution
# in R^(k+1) with the same meridian.  Functions from reduction_k.py.
from reduction_k import *
print('Curated by Paata Ivanisvili\n'); K = from_support([1, .05, .10, .12, -.04, -.10])
for d, k in ((4, 2), (5, 2), (5, 3), (6, 3)):
    I = np.eye(d); cases = [('random', np.linalg.qr(rng.normal(size=(d, k)))[0].T) for _ in range(3)]+[('e in H', I[:k]), ('H perp e', I[1:k+1])]
    for name, B in cases:
        s = np.sqrt(max(0., 1-np.sum(B[:, 0]**2))); a, b = Pk_direct(K, B, k), Pk_low(K, s, k)
        print('d=%d k=%d %-8s s=%.4f  direct %.12f  R^(k+1) %.12f  diff %.1e' % (d, k, name, s, a, b, a-b), flush=True)

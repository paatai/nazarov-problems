"""Curated by Paata Ivanisvili
Numerical check of the positivity lemma for the fractional s-plane (five points: one base point, two pairs).
Kernel det(I - z C^T C)^(-delta/2), C = U_A^T U_B, for random 2-dimensional subspaces A, B of R^D (z < 1 regularises the diagonal).
Expected: smallest eigenvalue >= 0 (up to rounding) for delta >= 1, and negative values possible for 0 < delta < 1.
Also: the mass of a ball centred on the affine hull, int_{B(0,r)} dist(y,H)^(-delta) dy = c r^(d-delta), by direct integration.
"""
import numpy as np
from scipy.integrate import dblquad
rng = np.random.default_rng(1)
def frames(D, n):
    return [np.linalg.qr(rng.normal(size=(D, 2)))[0] for _ in range(n)]
def gram(F, delta, z):
    n = len(F); M = np.empty((n, n))
    for i in range(n):
        for j in range(n):
            C = F[i].T @ F[j]; M[i, j] = np.linalg.det(np.eye(2)-z*C.T @ C)**(-delta/2)
    return M
def polyproj(F, delta, z):
    """quadratic form on random polynomial-type test vectors is covered by the eigenvalues of the Gram matrix"""
    return np.linalg.eigvalsh(gram(F, delta, z))
for D in (2, 3, 4):
    for delta in (0.3, 0.7, 1.0, 1.5, 2.6):
        lo = min((lambda e: e[0]/e[-1])(polyproj(frames(D, 260), delta, z)) for z in (0.5, 0.9))
        print("D=%d delta=%.1f  smallest/largest eigenvalue %.2e" % (D, delta, lo))
from math import pi, gamma
def ball(d, hull, delta, r):
    a, b = hull, d-hull     # y=(u,v), u in R^a (hull directions), v in R^b
    sa = 2*pi**(a/2)/gamma(a/2); sb = 2*pi**(b/2)/gamma(b/2)
    f = lambda v, u: sa*u**(a-1)*sb*v**(b-1-delta)
    return dblquad(f, 0, r, 0, lambda u: np.sqrt(r*r-u*u), epsabs=1e-10)[0]
for d, hull, delta in ((6, 2, 1.7), (7, 3, 2.4)):
    v = [ball(d, hull, delta, r)/r**(d-delta) for r in (0.5, 1.0, 2.0)]
    print("d=%d dim of hull %d delta=%.1f  mass/r^s for r=1/2,1,2:" % (d, hull, delta), ["%.6f" % x for x in v])

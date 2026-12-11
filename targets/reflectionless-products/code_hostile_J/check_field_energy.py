"""Hostile audit J (evidence only).
(a) Level L = 1 (theta = 1/2): max |field| at interior midpoints between slab particles as K grows (the discrete minimiser
    has zero field at the particles; the midpoint field measures how close the continuum field on the slab is to 0).
(b) Punctured energy per period E_L = sum_{i != j} c_i c_j d(q_i - q_j)^{-beta} of the discrete minimisers (the quantity of
    Proposition J.6, constructor's table in section 11), for K = 10 and K = 20.
"""
import sys
import numpy as np
from finite_levels import Problem, scheme, build, analyse

b = float(sys.argv[1]) if len(sys.argv) > 1 else 0.5
print(f"beta={b}")
ints, holes = scheme(1, 0.5)
for K in (10, 20, 40, 80, 160):
    s, c, kind = build(ints, holes, K)
    pr = Problem(c, b)
    q, E, gn = pr.minimise(s.copy())
    Qm = q[:K]
    # midpoints in the middle half of the slab (away from the edge layers)
    lo, hi = K // 4, 3 * K // 4
    mids = 0.5 * (Qm[lo:hi - 1] + Qm[lo + 1:hi])
    Fm = np.array([np.sum(c * pr.Phi(x - q)) for x in mids])
    print(f"(a) K={K}: max|field| at midpoints of the middle half of the slab = {np.max(np.abs(Fm)):.2e}", flush=True)


def punct(q, c):
    D = np.abs(q[:, None] - q[None, :]); D = np.minimum(D, 1 - D)
    np.fill_diagonal(D, np.inf)
    return float(c @ ((c[None, :] * D ** (-b)).sum(axis=1)))


for K in (10, 20):
    row = []
    for L in range(1, 6):
        ints, holes = scheme(L, 0.5)
        s, c, kind = build(ints, holes, K)
        pr = Problem(c, b)
        q, E, gn = pr.minimise(s.copy())
        row.append(punct(q, c))
    print(f"(b) K={K}: E_L (L=1..5) = " + ", ".join(f"{e:.4f}" for e in row), flush=True)

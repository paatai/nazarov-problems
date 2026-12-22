# Curated by Paata Ivanisvili
"""Audit 1.  Problem 9.3: numerical search for the quartic inequality with values in R^d (d=2: complex-valued g).  Evidence only."""
import os
for k in ("OMP_NUM_THREADS", "OPENBLAS_NUM_THREADS", "MKL_NUM_THREADS"):
    os.environ[k] = "1"
import sys, time
import numpy as np
from scipy.optimize import minimize
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from optimise import setup

def rho(gv, T, N, d, q=4.0):
    g = gv.reshape(N, d)
    m = g.mean(0)
    h = np.einsum("jxy,yk->jxk", T, g)
    r2 = (h ** 2).sum((0, 2))
    m2 = (m ** 2).sum()
    A = m2 ** (q / 2) + (r2 ** (q / 2)).mean()
    n2 = (g ** 2).sum(1)
    B = (n2 ** (q / 2)).mean()
    dA = q * m2 ** (q / 2 - 1) * np.tile(m, (N, 1)) / N + q / N * np.einsum("jx,jxk,jxy->yk", np.tile(r2 ** (q / 2 - 1), (T.shape[0], 1)), h, T)
    dB = q / N * (n2 ** (q / 2 - 1))[:, None] * g
    return A / B, (dA / B - A * dB / B ** 2).ravel()

rng = np.random.default_rng(5)
for n, d, runs in ((1, 2, 60), (2, 2, 400), (3, 2, 400), (3, 3, 200), (4, 2, 300), (4, 4, 80), (5, 2, 150)):
    X, W, sz, D, T = setup(n)
    N = 1 << n
    t0, best, worst_gap = time.time(), -1, None
    for k in range(runs):
        t = k % 4
        if t == 0:
            g = rng.standard_normal((N, d))
        elif t == 1:                                   # near an equality case sum_j x_j e_j with orthonormal vectors, or a coordinate
            U = np.linalg.qr(rng.standard_normal((max(n, d), max(n, d))))[0][:n, :d]
            g = X @ U + 10.0 ** (-rng.uniform(0, 3)) * rng.standard_normal((N, d))
        elif t == 2:
            g = np.zeros((N, d)); j = min(n, d)
            g[:, :j] = X[:, :j]
            g += 10.0 ** (-rng.uniform(0, 3)) * rng.standard_normal((N, d))
        else:
            g = (W @ (rng.standard_normal((N, d)) * np.exp(-rng.uniform(0, 3) * sz)[:, None]))
        f0 = rho(g.ravel(), T, N, d)[0]
        r = minimize(lambda z: tuple(-u for u in rho(z, T, N, d)), g.ravel(), jac=True, method="L-BFGS-B", options=dict(maxiter=2000, ftol=1e-16, gtol=1e-11))
        best = max(best, f0, -r.fun)
    print("n=%d values in R^%d: runs %d, max ratio = 1%+.2e  (%.0fs)" % (n, d, runs, best - 1, time.time() - t0), flush=True)

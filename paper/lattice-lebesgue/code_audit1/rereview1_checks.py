"""Paper audit 1, re-review round 1: independent checks of two statements of the Method paragraph of Section 8 of ../main.tex.

(a) closed square: grid value of L_N on the M x M grid, M = 8(3N+1), against the exact value ||{0,...,N}||^2;
(b) ||Q_8|| = ||{0,...,7}||^2 on the grids M = 256 and M = 1024, against the exact value.
Both norms factor over the coordinates, so only one-dimensional sums are needed.  The exact one-dimensional norm
int_0^1 |sin(pi K t)/sin(pi t)| dt is computed by 30-point Gauss-Legendre quadrature between consecutive zeros t = j/K.
Single-threaded numpy, a few seconds.  Usage: python3 rereview1_checks.py
"""
import os
os.environ.setdefault("OMP_NUM_THREADS", "1")
os.environ.setdefault("OPENBLAS_NUM_THREADS", "1")
import numpy as np

X, Wt = np.polynomial.legendre.leggauss(30)


def dirichlet_abs(K, t):
    """|sum_{k=0}^{K-1} e(kt)| = |sin(pi K t) / sin(pi t)|, with value K at integers."""
    t = np.asarray(t, dtype=float)
    s = np.sin(np.pi * t)
    out = np.full_like(t, float(K))
    nz = np.abs(s) > 1e-15
    out[nz] = np.abs(np.sin(np.pi * K * t[nz]) / s[nz])
    return out


def exact_norm_1d(K):
    total = 0.0
    for j in range(K):
        a, b = j / K, (j + 1) / K
        t = 0.5 * (b - a) * X + 0.5 * (a + b)
        total += 0.5 * (b - a) * np.dot(Wt, dirichlet_abs(K, t))
    return total


def grid_norm_1d(K, M):
    return dirichlet_abs(K, np.arange(M) / M).mean()


print("(a) closed square, K = N+1 points per side, grid M = 8(3N+1)")
print("N | grid ||{0..N}||^2 | exact ||{0..N}||^2 | grid - exact")
for N in (16, 32, 64, 128, 256, 384):
    M = 8 * (3 * N + 1)
    g, e = grid_norm_1d(N + 1, M) ** 2, exact_norm_1d(N + 1) ** 2
    print(f"{N} | {g:.5f} | {e:.5f} | {g - e:+.5f}")
print("(b) ||Q_8|| = ||{0..7}||^2")
e8 = exact_norm_1d(8) ** 2
print(f"exact {e8:.5f}")
for M in (256, 1024, 2048):
    print(f"grid M = {M}: {grid_norm_1d(8, M) ** 2:.5f}")

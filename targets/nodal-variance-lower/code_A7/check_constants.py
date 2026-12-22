# Curated by Paata Ivanisvili
"""Checks for constructor_A7.md.

1. Section 2: 2 J_1(s)/s >= 0.88 on [0,1] and >= -0.14 for all s >= 0 (for s >= 60 use |J_1(s)| <= 0.6).
2. Section 1: Q_L for spherical harmonics (exact value 4 pi L^2/(2n+1)) and for Kostlan's ensemble (limit 2 pi).
3. Lemma 3.2: the inequality sum_p <Gamma w_p, w_p> <= 18 E and the pointwise bound for b_p(x)^2, on random point sets
   with the kernel P_n on the sphere (this also covers matrices Gamma with eigenvalues outside [1/2, 3/2]).
"""
import numpy as np
from numpy.polynomial.legendre import leggauss, legval
from scipy.special import j1

s = np.linspace(1e-6, 60, 600001)
g = 2 * j1(s) / s
print("1. min of 2J_1(s)/s on [0,1]: %.5f, on [0,60]: %.5f, bound for s>=60: %.5f" % (g[s <= 1].min(), g.min(), 2 * 0.6 / 60))

for n in (20, 80, 320):
    x, w = leggauss(2 * n + 10)
    c = np.zeros(n + 1)
    c[n] = 1
    L2 = n * (n + 1)
    q1 = 2 * np.pi * L2 * np.sum(w * legval(x, c) ** 2)
    q2 = 2 * np.pi * n * np.sum(w * x ** (2 * n))
    print("2. n=%d: harmonics Q_L=%.4f exact %.4f;  Kostlan Q_L=%.4f, 2 pi=%.4f" % (n, q1, 4 * np.pi * L2 / (2 * n + 1), q2, 2 * np.pi))

rng = np.random.default_rng(7)
worst1 = worst2 = 0.0
outside = 0
for trial in range(400):
    n = int(rng.integers(5, 40))
    k = int(rng.integers(2, 40))
    c = np.zeros(n + 1)
    c[n] = 1
    p = rng.normal(size=(k, 3))
    p[:, 2] = np.abs(p[:, 2])
    p /= np.linalg.norm(p, axis=1)[:, None]
    Gam = legval(np.clip(p @ p.T, -1, 1), c)
    np.fill_diagonal(Gam, 1.0)
    lam, V = np.linalg.eigh(Gam)
    ok = (lam >= 0.5) & (lam <= 1.5)
    outside += int((~ok).any())
    P = V[:, ok] @ V[:, ok].T
    GP = V[:, ok] @ np.diag(1 / lam[ok]) @ V[:, ok].T
    D = np.diag(rng.choice([-1.0, 1.0], size=k))
    E = np.sum(Gam ** 2) - k
    W = P @ D @ P @ GP - D
    omega = 2 * np.einsum("ip,ij,jp->p", W, Gam, W)
    worst1 = max(worst1, omega.sum() / (36 * E))
    y = rng.normal(size=(50, 3))
    y /= np.linalg.norm(y, axis=1)[:, None]
    Kx = legval(np.clip(p @ y.T, -1, 1), c)
    for q in range(k):
        v = P @ D @ P @ GP @ Kx
        v[q] -= D[q, q] * Kx[q]
        b2 = np.einsum("ix,ij,jx->x", v, Gam, v)
        bound = 12 * (np.sum(Kx ** 2, axis=0) - Kx[q] ** 2) + omega[q]
        worst2 = max(worst2, np.max(b2 / bound))
print("3. 400 random sets (%d with eigenvalues outside [1/2,3/2]): max of (sum omega_p)/(36 E) = %.4f, max of b_p^2/bound = %.4f (both must be <= 1)" % (outside, worst1, worst2))

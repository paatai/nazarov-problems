"""Adversarial numerics (evidence only) for B1.

Maximise |G(x; lam) - 1| (and minimise |G|) over centred x with RMS spread s = 0.26 and lam in the closed unit disc,
G computed exactly from the determinant (HCIZ) formula in mpmath. The proof in blind_B.md gives |G - 1| <= 0.4478.
"""
import numpy as np
import mpmath as mp
from math import factorial
from scipy.optimize import minimize

mp.mp.dps = 40
rng = np.random.default_rng(2026)


def vdm(a):
    out = mp.mpc(1)
    for j in range(len(a)):
        for k in range(j + 1, len(a)):
            out *= (a[k] - a[j])
    return out


def G_det(x, lam):
    n = len(x)
    M = mp.matrix(n, n)
    for j in range(n):
        for k in range(n):
            M[j, k] = mp.exp(1j * lam[k] * x[j])
    c = 1
    for p in range(1, n):
        c *= factorial(p)
    return c * mp.det(M) / (vdm([1j * v for v in x]) * vdm(lam))


def unpack(v, n, s):
    x = v[:n] + 1j * v[n:2 * n]
    x = x - x.mean()
    x = s * x / np.sqrt(np.mean(np.abs(x) ** 2))
    w = v[2 * n:3 * n] + 1j * v[3 * n:4 * n]
    lam = w / np.sqrt(1 + np.abs(w) ** 2) * 1.0  # maps C onto the open unit disc
    return x, lam


def objective(v, n, s, mode):
    x, lam = unpack(v, n, s)
    g = complex(G_det([mp.mpc(z) for z in x], [mp.mpc(z) for z in lam]))
    return -abs(g - 1) if mode == 'far' else abs(g)


s = 0.26
for n in (3, 4, 5, 6):
    best_far, best_small = 0, 10
    for trial in range(6):
        v0 = rng.standard_normal(4 * n) * 2
        r1 = minimize(objective, v0, args=(n, s, 'far'), method='Nelder-Mead',
                      options={'maxiter': 3000, 'xatol': 1e-6, 'fatol': 1e-9})
        best_far = max(best_far, -r1.fun)
        r2 = minimize(objective, v0, args=(n, s, 'small'), method='Nelder-Mead',
                      options={'maxiter': 3000, 'xatol': 1e-6, 'fatol': 1e-9})
        best_small = min(best_small, r2.fun)
    print(f"n={n}, s={s}: max |G-1| found = {best_far:.4f} (proved bound 0.4478); min |G| found = {best_small:.4f}")

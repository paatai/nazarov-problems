"""Brute-force sanity check of Lemma D: Phi(l) = p*(l)/2 - c_l <= kappa for
l = c0 + sum_i w_i h_{s_i} (up to 4 kinks), using exact generator formulas."""
import numpy as np
from scipy.optimize import brentq, minimize

KAPPA = 0.09028658295807028


def G_h(s, p):
    return (1 + s) * (p + 0.5 - s / 2) if s <= p else p + 0.5 + s * s / 2


def Phi(c0, w, s):
    A = c0 + np.sum(w * (1 - s**2) / 2)
    M = -c0 / 2 - np.sum(w * (1 + s**3) / 6)
    g = lambda p: c0 * (1 + p) + sum(wi * G_h(si, p) for wi, si in zip(w, s))
    ps = brentq(g, -1.0, 0.0) if g(-1.0) < 0 else -1.0
    return ps / 2 - M / A


def unpack(z, n):
    c0 = np.exp(z[0]) if z[0] > -30 else 0.0
    w = np.exp(z[1:n + 1])
    s = -1 / (1 + np.exp(-z[n + 1:]))  # in (-1,0)
    return c0, w, s


rng = np.random.default_rng(7)
best = (-1, None)
for trial in range(400):
    n = rng.integers(1, 5)
    z0 = np.concatenate([[rng.normal(-1, 2)], rng.normal(0, 1, n), rng.normal(0, 2, n)])
    f = lambda z: -Phi(*unpack(z, n))
    res = minimize(f, z0, method="Nelder-Mead", options={"maxiter": 4000, "xatol": 1e-12, "fatol": 1e-15})
    if -res.fun > best[0]:
        best = (-res.fun, (n, unpack(res.x, n)))
print("best Phi found:", best[0], " kappa:", KAPPA, " diff:", best[0] - KAPPA)
n, (c0, w, s) = best[1]
A = c0 + np.sum(w * (1 - s**2) / 2)
print("kinks s:", s, " weights (area-normalized):", w * (1 - s**2) / 2 / A, " const share:", c0 / A)

"""Adversarial search: maximize |B(conj G/G)(0)| over the positions of n simple zeros (z0 = 0 WLOG).
Uses the closed form B nu(0) = sum_a conj(P(a)) / (G'(a) a^2), P(w) = int_0^w G, evaluated with mpmath.
Evidence only.  nice -n 10 python3 adversarial.py
"""
import numpy as np
import mpmath as mp
from scipy.optimize import minimize

mp.mp.dps = 50


def bnu0(zs):
    zs = [mp.mpc(complex(a)) for a in zs]
    c = [mp.mpc(1)]
    for a in zs:
        new = [mp.mpc(0)] * (len(c) + 1)
        for i, ci in enumerate(c):
            new[i + 1] += ci
            new[i] -= a * ci
        c = new
    pc = [mp.mpc(0)] + [c[i] / (i + 1) for i in range(len(c))]
    s = mp.mpc(0)
    for j, a in enumerate(zs):
        if abs(a) < mp.mpf(10) ** (-30):
            continue
        Pa = mp.mpc(0)
        for coef in reversed(pc):
            Pa = Pa * a + coef
        g = mp.mpc(1)
        for k, b in enumerate(zs):
            if k != j:
                g *= (a - b)
        s += mp.conj(Pa) / (g * a * a)
    return complex(s)


def neg(x, n, with_zero_at_0):
    zs = x[:n] + 1j * x[n:]
    if with_zero_at_0:
        zs = np.concatenate([[0.0], zs])
    return -abs(bnu0(zs))


if __name__ == "__main__":
    rng = np.random.default_rng(5)
    for with0 in (False, True):
        for n in (2, 3, 4, 6, 8, 10):
            best = 0
            for trial in range(6):
                x0 = rng.normal(size=2 * n)
                r = minimize(neg, x0, args=(n, with0), method="Nelder-Mead",
                             options=dict(maxiter=3000, xatol=1e-7, fatol=1e-9))
                best = max(best, -r.fun)
            print(f"zero at z0: {with0}  n={n}: best |B nu(0)| found = {best:.4f}", flush=True)

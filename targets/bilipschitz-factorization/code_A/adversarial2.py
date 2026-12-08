"""Stronger adversarial search for max |B(conj G/G)(0)| over n simple zeros (z0 = 0 not a zero).
Double precision with Gauss-Legendre for P(a) = int_0^a G (exact for polynomials), BFGS + continuation in n.
Prints the best value and the optimal configuration (moduli and arguments, sorted by modulus).
Evidence only.  nice -n 10 python3 adversarial2.py
"""
import numpy as np
from scipy.optimize import minimize

XG, WG = np.polynomial.legendre.leggauss(64)


def bnu0(zs):
    n = len(zs)
    t = 0.5 * (XG + 1.0)
    tot = 0j
    for j, a in enumerate(zs):
        w = a * t[:, None]                          # nodes on [0, a]
        G = np.prod(w - zs[None, :], axis=1)
        Pa = 0.5 * a * np.sum(WG * G)
        gp = np.prod(a - np.delete(zs, j))
        tot += np.conj(Pa) / (gp * a * a)
    return tot


def f(x, n):
    zs = x[:n] + 1j * x[n:]
    if np.min(np.abs(zs)) < 1e-3:
        return 0.0
    d = np.abs(zs[:, None] - zs[None, :]) + np.eye(n)
    if np.min(d) < 1e-4:
        return 0.0
    return -abs(bnu0(zs))


if __name__ == "__main__":
    rng = np.random.default_rng(3)
    best_cfg = None
    for n in range(2, 25):
        cands = []
        starts = []
        if best_cfg is not None:
            for _ in range(4):
                new = rng.normal() + 1j * rng.normal()
                starts.append(np.concatenate([best_cfg, [new]]))
        for _ in range(4):
            starts.append(rng.normal(size=n) + 1j * rng.normal(size=n))
        for zs0 in starts:
            x0 = np.concatenate([zs0.real, zs0.imag])
            try:
                r = minimize(f, x0, args=(n,), method="BFGS", options=dict(maxiter=400, gtol=1e-7))
                cands.append((r.fun, r.x))
            except Exception:
                pass
        val, x = min(cands, key=lambda c: c[0])
        zs = x[:n] + 1j * x[n:]
        # normalize scale: B nu is scale/rotation invariant up to phase
        zs = zs / np.min(np.abs(zs))
        best_cfg = zs
        order = np.argsort(np.abs(zs))
        print(f"n={n:2d} best |Bnu(0)| = {-val:.4f}", flush=True)
        if n in (4, 8, 12, 16, 20, 24):
            print("    |a| sorted:", np.round(np.abs(zs[order]), 3).tolist(), flush=True)
            print("    arg/pi    :", np.round(np.angle(zs[order]) / np.pi, 3).tolist(), flush=True)

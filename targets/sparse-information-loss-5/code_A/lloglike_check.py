"""Numerical experiment for (9.1) of constructor_A.md, n = 1.   Curated by Paata Ivanisvili
f >= 0 on the circle, mean 1;  T = d/dtheta int (u^m-1) tau^{-1/2} dtau, u = heat extension of f.
Minimize  E|T|^{1/m}  for given entropy E f log f = e.  (9.1) predicts at least linear growth in e.
f = sum of smooth bumps with nonnegative coefficients on a coarse grid (Mc), evaluated on M = 8 Mc points."""
import os, sys
os.environ.setdefault("OMP_NUM_THREADS", "1")
import numpy as np
from scipy.optimize import minimize

m = int(sys.argv[1]); Mc = int(sys.argv[2]); over = 8; M = over * Mc
seeds = int(sys.argv[3]) if len(sys.argv) > 3 else 4
th = 2 * np.pi * np.arange(M) / M
k = np.fft.rfftfreq(M, 1.0 / M)
s = np.linspace(np.log(0.05 / Mc ** 2), np.log(12.0), 60); ds = s[1] - s[0]; tau = np.exp(s)
E = np.exp(-np.outer(tau, k ** 2)); wt = tau ** 0.5 * ds
# cubic B-spline bump of width 4 coarse cells
x = (np.arange(M) - M // 2) / over
b = np.where(np.abs(x) < 1, 2 / 3 - x ** 2 + np.abs(x) ** 3 / 2, np.where(np.abs(x) < 2, (2 - np.abs(x)) ** 3 / 6, 0.0))
bh = np.fft.rfft(np.roll(b, -(M // 2)))


def spread(c):
    z = np.zeros(M); z[::over] = c
    return np.fft.irfft(np.fft.rfft(z) * bh, n=M)


def spread_adj(v):
    return np.fft.irfft(np.fft.rfft(v) * np.conj(bh), n=M)[::over]


def evaluate(c, eps):
    f = spread(c)
    u = np.fft.irfft(E * np.fft.rfft(f)[None, :], n=M, axis=1)
    um1 = u ** (m - 1)
    U = (wt[:, None] * (um1 * u - 1)).sum(axis=0) + 2 * tau[0] ** 0.5 * (f ** m - 1)
    T = np.fft.irfft(1j * k * np.fft.rfft(U), n=M)
    q = 1.0 / m
    A = (T ** 2 + eps ** 2) ** (q / 2)
    val = A.mean() - eps ** q
    dT = q * T * (T ** 2 + eps ** 2) ** (q / 2 - 1) / M
    w = np.fft.irfft(-1j * k * np.fft.rfft(dT), n=M)
    df = 2 * tau[0] ** 0.5 * m * f ** (m - 1) * w
    df = df + np.fft.irfft((E * np.fft.rfft(wt[:, None] * m * um1 * w[None, :], axis=1)).sum(axis=0), n=M)
    ff = np.maximum(f, 1e-300)
    ent = np.mean(f * np.log(ff)); dent = (np.log(ff) + 1) / M
    return val, ent, spread_adj(df), spread_adj(dent), T, f


def fun(g, e0, mu, lam, eps):
    e = np.exp(g - g.max()); Z = e.mean(); c = e / Z
    val, ent, dc, de, _, _ = evaluate(c, eps)
    r = ent - e0
    F = val + lam * r + 0.5 * mu * r * r
    d = dc + (lam + mu * r) * de
    dg = d * c - c * np.sum(d * c) / Mc
    return F, dg


def solve(g, e0):
    lam = 0.0
    for eps, mu, it in ((0.5, 5, 200), (0.1, 20, 300), (0.02, 60, 400), (0.004, 100, 500)):
        for _ in range(3):
            r = minimize(fun, g, args=(e0, mu, lam, eps), jac=True, method="L-BFGS-B", options=dict(maxiter=it, maxfun=2 * it))
            g = np.clip(r.x - r.x.max(), -60, 0)
            c = np.exp(g); c /= c.mean()
            ent = evaluate(c, eps)[1]
            lam += mu * (ent - e0)
    val, ent, _, _, T, f = evaluate(c, 1e-4)
    return g, val, ent, lam, T, f


if __name__ == "__main__":
    rng = np.random.default_rng(1)
    emax = np.log(Mc) - 1.2
    es = np.arange(0.5, emax, 0.5)
    best = {}
    for sd in range(seeds):
        xg = 2 * np.pi * np.arange(Mc) / Mc
        g = sum(rng.normal() * np.cos((j + 1) * xg + rng.uniform(0, 6.3)) / (1 + j) ** 0.5 for j in range(Mc // 4)) * 0.4
        for e0 in es:
            g, val, ent, lam, T, f = solve(g + 0.02 * rng.normal(size=Mc), e0)
            if e0 not in best or val < best[e0][0]:
                best[e0] = (val, ent, lam, np.median(np.abs(T)), f.max())
    print("m", m, "Mc", Mc)
    for e0 in es:
        v = best[e0]
        print("  e %.2f (%.3f)  min E|T|^{1/m} %.4f  ratio %.3f  multiplier %.3f  median|T| %.3g  max f %.3g" % (e0, v[1], v[0], v[0] / v[1], -v[2], v[3], v[4]), flush=True)

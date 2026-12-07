"""Forced zeros: prescribe n-1 zeros (pivots) a_j in D(0, 0.9 r), take the (unique up to a constant) p in E_n(Lambda)
vanishing there, and count N_p(D(0, r)) - (n-1) by the argument principle on |z| = r (mpmath, high precision).
Usage: python3 forced_zeros.py"""
import sys
import numpy as np
import mpmath as mp

mp.mp.dps = 70
rng = np.random.default_rng(1)


def spectrum(kind, n):
    if kind == "grid":
        m = int(round(np.sqrt(n)))
        g = np.array([complex(j, k) for j in range(m) for k in range(m)])
        g = g - g.mean()
        return g / np.abs(g).max()
    if kind == "random":
        r = np.sqrt(rng.random(n)); t = 2 * np.pi * rng.random(n)
        return r * np.exp(1j * t)
    if kind == "circle":
        return np.exp(2j * np.pi * np.arange(n) / n)
    if kind == "real":
        return np.linspace(-1, 1, n) + 0j
    raise ValueError(kind)


def pivots(kind, n, r):
    m = n - 1
    if kind == "uniform":
        rr = 0.9 * r * np.sqrt(rng.random(m)); t = 2 * np.pi * rng.random(m)
        return rr * np.exp(1j * t)
    if kind == "line":
        return np.linspace(-0.9 * r, 0.9 * r, m) * np.exp(1j * 2 * np.pi * rng.random()) + 0j
    if kind == "circle":
        return 0.6 * r * np.exp(2j * np.pi * (np.arange(m) + rng.random()) / m)
    raise ValueError(kind)


def coeffs(lam, a):
    n = len(lam)
    M = mp.matrix(n - 1, n - 1)
    b = mp.matrix(n - 1, 1)
    L = [mp.mpc(complex(x)) for x in lam]
    A = [mp.mpc(complex(x)) for x in a]
    for j in range(n - 1):
        for k in range(n - 1):
            M[j, k] = mp.exp(1j * L[k] * A[j])
        b[j] = -mp.exp(1j * L[n - 1] * A[j])
    c = mp.lu_solve(M, b)
    return L, [c[k] for k in range(n - 1)] + [mp.mpf(1)]


def winding(L, c, r, S=2048):
    while True:
        th = [2 * mp.pi * s / S for s in range(S)]
        vals = []
        for t in th:
            z = r * mp.expj(t)
            vals.append(complex(mp.fsum(ck * mp.exp(1j * lk * z) for lk, ck in zip(L, c))))
        vals = np.array(vals)
        d = np.angle(np.roll(vals, -1) / vals)
        if np.abs(d).max() < 0.5 or S >= 16384:
            return int(round(d.sum() / (2 * np.pi))), np.abs(d).max()
        S *= 2


if __name__ == "__main__":
    trials = int(sys.argv[1]) if len(sys.argv) > 1 else 10
    for n in (9, 16):
        for sk in ("grid", "random", "circle"):
            for pk in ("uniform", "line", "circle"):
                for r in (1.0, 2.0, 4.0):
                    res = []
                    for _ in range(trials):
                        lam = spectrum(sk, n)
                        a = pivots(pk, n, r)
                        L, c = coeffs(lam, a)
                        N, dmax = winding(L, c, r)
                        res.append(N - (n - 1))
                    print("n=%2d spec=%-6s piv=%-7s r=%.0f forced: max %d mean %.2f  %s"
                          % (n, sk, pk, r, max(res), np.mean(res), res), flush=True)

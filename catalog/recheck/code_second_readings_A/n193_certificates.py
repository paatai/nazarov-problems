# Curated by Paata Ivanisvili
"""N193: condition (H) of Proposition 7 for the phase lists of the extension (second reading, floating point).

z' = E z - (h(z)/a_T) e_T on each phase.  Exact propagation with exp(M D), D = 1/40000 (Taylor series, norm of M D < 0.01).
Lower bounds on the closed steps: minimum of the end points minus D^2/8 |row M^2|_inf, because |z|_1 <= 1.
Rounding errors are about 1e-11; all margins are larger than 1e-6."""
import json, sys
import numpy as np


def model(d, k):
    ty = [(a, c) for a in range(d + 1) for c in range(2, k + 1) if a <= d - (k - c)]
    ix = {t: i for i, t in enumerate(ty)}
    n = len(ty)
    E = np.zeros((n, n))
    for (a, c), i in ix.items():
        E[i, i] -= a
        if a >= 1:
            if (a - 1, c) in ix:
                E[ix[(a - 1, c)], i] += a * (k - c) / k
            else:
                assert k == c
            if c >= 3:
                E[ix[(a - 1, c - 1)], i] += a * c / k
    S = np.array([a for a, c in ty], float)
    h = np.array([a - (2 / k) * a * (a - 1) * (c == 2) for a, c in ty], float)
    B = np.array([a * (a - 2) for a, c in ty], float)
    return ty, ix, E, S, h, B


def check(d, k, phases, N=200):
    ty, ix, E, S, h, B = model(d, k)
    D = 1 / 40000
    z = np.zeros(len(ty)); z[ix[(d, k)]] = 1
    mh = mz = 1e9; tot = 0.0; neg = 0.0; cache = {}
    for T, (p, q) in phases:
        T = tuple(T); i = ix[T]
        if T not in cache:
            M = E.copy(); M[i] -= h / T[0]
            P = np.eye(len(ty)); t = np.eye(len(ty))
            for j in range(1, 12):
                t = t @ M * D / j; P = P + t
            cache[T] = (P, D * D / 8 * np.abs(h @ M @ M).max(), D * D / 8 * np.abs(M @ M)[i].max())
        P, eh, ez = cache[T]
        steps = 40000 * p // q; assert steps * q == 40000 * p
        for _ in range(steps):
            z1 = P @ z
            mh = min(mh, min(h @ z, h @ z1) - eh); mz = min(mz, min(z[i], z1[i]) - ez)
            z = z1
        neg = min(neg, z.min()); tot += p / q
    print("(%d,%d): %d phases, length %.3f, h >= %.5f, z_T >= %.2e, B(end) = %.6f, S(end) = %.5f (d exp(-2s) = %.5f), min z = %.1e, sum z = %.4f -> %s"
          % (d, k, len(phases), tot, mh, mz, B @ z, S @ z, d * np.exp(-2 * tot), neg, z.sum(), "(H) holds" if mh > 0 and mz > 0 and B @ z < 0 else "NOT CONFIRMED"), flush=True)


base = "/agent/repos/nazarov-problems/targets/fiid-three-colouring/"
for f in sys.argv[1:]:
    P = json.load(open(base + f))
    for key in P:
        d, k = map(int, key.split(","))
        check(d, k, P[key])

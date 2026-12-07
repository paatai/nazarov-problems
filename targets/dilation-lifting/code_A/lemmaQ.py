"""Test of the sufficient condition Lemma Q (comonotone Hoelder route to Lemma M'), bounded K = (0,1). Evidence only.

a(u) = V(b + uR) (R = 1 - b), c = increasing rearrangement of V on (0,1).
Q:  R^delta |K|^(1-delta) int_0^1 (delta a + (1-delta) c)^-(m+1) du  >=  M_{-1/m}( int_b^1 V^-(m+1), int_0^1 V^-(m+1); delta ).
"""
import numpy as np
import sys

rng = np.random.default_rng(int(sys.argv[1]) if len(sys.argv) > 1 else 3)
N = 400000
u = (np.arange(N) + 0.5) / N


def randV():
    k = rng.integers(1, 6)
    slopes = np.sort(rng.uniform(-5, 5, size=k))
    bps = np.sort(rng.uniform(0, 1, size=k - 1))
    knots = np.concatenate([[0.0], bps, [1.0]])
    vals = np.zeros(k + 1)
    for i in range(1, k + 1):
        vals[i] = vals[i - 1] + slopes[i - 1] * (knots[i] - knots[i - 1])
    vals = vals - vals.min() + rng.uniform(0.02, 2.0)
    return knots, vals


def V(knots, vals, x):
    return np.interp(x, knots, vals)


fails, worst, ntot = 0, (np.inf, None), 0
for trial in range(400):
    knots, vals = randV()
    Vx = V(knots, vals, u)
    c = np.sort(Vx)
    xstar = knots[np.argmin(vals)]
    for b in xstar + (1 - xstar) * rng.uniform(0.001, 0.999, size=3):
        R = 1 - b
        a = V(knots, vals, b + u * R)
        for m in [0.25, 0.5, 1, 2, 5, 20]:
            Zmu = np.mean(Vx ** (-(m + 1)))
            Tmu = R * np.mean(a ** (-(m + 1)))
            for d in [0.01, 0.1, 0.5, 0.9, 0.99]:
                lhs = R ** d * np.mean((d * a + (1 - d) * c) ** (-(m + 1)))
                rhs = (d * Tmu ** (-1 / m) + (1 - d) * Zmu ** (-1 / m)) ** (-m)
                rel = (lhs - rhs) / rhs
                ntot += 1
                if rel < worst[0]:
                    worst = (rel, (list(np.round(knots, 3)), list(np.round(vals, 3)), round(b, 3), m, d, lhs, rhs))
                if rel < -1e-6:
                    fails += 1
print("cases", ntot, "Q-fails", fails, "worst rel", worst[0])
print("worst case", worst[1])

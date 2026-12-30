# Curated by Paata Ivanisvili
"""Continuation of coercivity_kdv.py: more modes, more starts; also continuation of the best profile in K."""
import numpy as np, sys
from scipy.optimize import minimize
from coercivity_kdv import make

def opt(k, K, v0):
    parts, n = make(k, K)
    def fun(v):
        h = 1e-6
        W = v[:, None] + h * np.concatenate([np.zeros((n, 1)), np.eye(n), -np.eye(n)], axis=1)
        E, N = parts(W)
        r = E / N
        return r[0], (r[1:n + 1] - r[n + 1:]) / (2 * h)
    res = minimize(fun, v0, jac=True, method="BFGS", options={"maxiter": 1500, "gtol": 1e-8})
    return res.fun, res.x

rng = np.random.default_rng(5)
for k in [1, 2]:
    best, bv = 9e9, None
    for s in range(40):
        K = 4
        n = 2 * K + 1
        j = np.concatenate([[0], np.repeat(np.arange(1, K + 1), 2)])
        v0 = 10 ** rng.uniform(-0.5, 1.7) * rng.normal(size=n) / (1 + j) ** rng.uniform(0, 2)
        f, v = opt(k, K, v0)
        if f < best:
            best, bv = f, v
    print("k=%d K=%d best %.5f" % (k, K, best), flush=True)
    for K in ([6, 8, 11, 14] if k == 1 else [6, 8, 11, 14, 18]):
        v0 = np.concatenate([bv, np.zeros(2 * K + 1 - len(bv))])
        cands = [opt(k, K, v0 * sc + 1e-2 * np.abs(bv).max() * rng.normal(size=2 * K + 1) * (s > 0)) for s, sc in enumerate([1, 1, 1.5, 2.5])]
        best, bv = min(cands, key=lambda q: q[0])
        print("k=%d K=%d continued best %.5f, mean V %.3f max|V| %.3f" % (k, K, best, bv[0], np.abs(bv).max()), flush=True)

# Curated by Paata Ivanisvili
"""Audit 1.  The best critical point of the quartic ratio away from the equality cases, and the second variation there."""
import os
for k in ("OMP_NUM_THREADS", "OPENBLAS_NUM_THREADS", "MKL_NUM_THREADS"):
    os.environ[k] = "1"
import sys, itertools
import numpy as np
from scipy.optimize import minimize
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from optimise import setup, rho_q
rng = np.random.default_rng(1)
for n in (2, 3):
    X, W, sz, D, T = setup(n)
    subs = [c for k in range(n + 1) for c in itertools.combinations(range(1, n + 1), k)]
    best = None
    for _ in range(3000):
        r = minimize(lambda z: tuple(-u for u in rho_q(z, T, 4.0)), rng.standard_normal(1 << n), jac=True, method="L-BFGS-B", options=dict(maxiter=3000, ftol=1e-16, gtol=1e-12))
        g = r.x / np.abs(r.x).max()
        c = W.T @ g / len(g)
        c2 = c ** 2 / (c ** 2).sum()
        if c2.max() > 1 - 1e-5 and sz[c2.argmax()] <= 1:
            continue
        if best is None or -r.fun > best[0]:
            best = (-r.fun, g, c, np.abs(r.jac).max() * np.abs(r.x).max())
    v, g, c, gr = best
    print("n=%d: ratio %.9f, scaled gradient %.1e, values of g: %s" % (n, v, gr, np.round(g, 5)))
    print("      Walsh coefficients:", {"".join(map(str, S)) or "0": round(float(x), 5) for S, x in zip(subs, c) if abs(x) > 1e-7})
# second variation of F(g) = E g^4 - (E g)^4 - E|Tg|^4 at g = x_1 and g = 1
for n in (3, 4, 5):
    X, W, sz, D, T = setup(n)
    N = 1 << n
    F = lambda g: (g ** 4).mean() - g.mean() ** 4 - (((T @ g) ** 2).sum(0) ** 2).mean()
    for name, g0 in (("x_1", X[:, 0].astype(float)), ("1", np.ones(N))):
        eps, lam = 1e-3, []
        for k in range(N):
            h = W[:, k]
            if abs((h * g0).mean()) > 0.5:
                continue
            lam.append((F(g0 + eps * h) + F(g0 - eps * h)) / 2 / eps ** 2)
        print("n=%d base %s: F(g0+eps h)/eps^2 over the Walsh functions h orthogonal to g0: min %.4f max %.4f" % (n, name, min(lam), max(lam)))

# Curated by Paata Ivanisvili
"""Adversarial numerical test (evidence only) of  |E g|^q + E|T g|^q <= E|g|^q  for exponents q > 4 (and q = 4 as a control)
for real g on {-1,1}^n.  The ratio of the two sides is maximised by L-BFGS from random starts; a value <= 1 is no violation.
usage: python3 weak_form_search.py [nmax]
"""
import sys
import numpy as np
from scipy.optimize import minimize
from theoremA_search import Cube, wht


def ratio_and_grad(g, cube, q):
    N, F = cube.N, cube.That(g)
    m, V = F[:, 0].mean(), F.copy()
    V[:, 0] = 0.0
    r2 = (V ** 2).sum(axis=1)
    A = (r2 ** (q / 2)).mean() + abs(m) ** q
    B = (np.abs(g) ** q).mean()
    w = r2 ** (q / 2 - 1)
    gA = q * cube.adj(w[:, None] * V) / N + q * abs(m) ** (q - 1) * np.sign(m) / N
    gB = q * np.abs(g) ** (q - 1) * np.sign(g) / N
    return A / B, gA / B - A * gB / B ** 2


rng = np.random.default_rng(5)
for n in range(2, (int(sys.argv[1]) if len(sys.argv) > 1 else 7) + 1):
    cube = Cube(n)
    X = 1 - 2 * cube.has
    for q in (4.0, 6.0, 8.0, 9.0):
        best, second = 0.0, 0.0
        for s in range(60 if n <= 5 else 24):
            g0 = [rng.standard_normal(cube.N), np.sign(X @ rng.standard_normal(n) + 0.3 * rng.standard_normal()) + 0.05 * rng.standard_normal(cube.N),
                  X @ np.ones(n) / np.sqrt(n) + 0.1 * rng.standard_normal(cube.N), rng.standard_t(1.5, size=cube.N)][s % 4]
            res = minimize(lambda g: tuple(-v for v in ratio_and_grad(g, cube, q)), g0, jac=True, method="L-BFGS-B", options={"maxiter": 800})
            c = np.abs(wht(res.x) / cube.N)
            if c.max() / np.linalg.norm(c) < 0.999:
                second = max(second, -res.fun)        # local maxima that are not constants or single coordinates
            best = max(best, -res.fun)
        print(f"n={n} q={q:.0f} p={q/(q-1):.4f} max ratio {best:.9f}   best local maximum away from constants and coordinates {second:.6f}", flush=True)

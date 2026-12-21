"""Curated by Paata Ivanisvili.
Evidence only, for Lemma 5.1 of constructor_A.md.  The proof uses the hypothesis ("half of the points are low") only through
    sum_{y in Y, |x-y| <= rho_t} G(y) >= (1/2) n_t(x)^{1+1/d} log(R_0/rho_t)   whenever n_t(x) >= 2   (c_H = 1),  rho_t = 2^{-t} rho_0.
For a given finite set Y the smallest possible average of G under these constraints is a linear programme; we solve it exactly and print
    r1 = kappa^{1/d} / avg G,    r2 = kappa^{1/d} * avg_{x != y} log(rho_0/|x-y|) / avg G,
which Lemma 5.1 bounds by a constant C_A(d).  r2 is evaluated at the LP optimum, and also at the optimum of the LP that minimises
avg G alone, which is the worst case for both ratios because avg log does not depend on G.
Also checked: (5.3), g(t+1) <= w_{t+1} g(t)^{(d-1)/(2d)}, with s computed from the LP optimum.
"""
import math

import numpy as np
from scipy.optimize import linprog
from scipy.sparse import csr_matrix

R0 = 1.0
RHO0 = R0 / 16
rng = np.random.default_rng(5)


def lp(Y, d):
    n = len(Y)
    D = np.sqrt(((Y[:, None, :] - Y[None, :, :]) ** 2).sum(-1))
    pos = D[D > 0].min()
    rows, rhs, g = [], [], []
    t = 0
    while True:
        rho = RHO0 * 2.0**-t
        B = D <= rho
        nt = B.sum(1)
        g.append(((nt - 1) / (n - 1)).mean())
        for x in range(n):
            if nt[x] >= 2:
                rows.append(B[x].astype(float))
                rhs.append(0.5 * nt[x] ** (1 + 1 / d) * math.log(R0 / rho))
        if rho < pos:
            break
        t += 1
    A = csr_matrix(-np.array(rows))
    res = linprog(np.ones(n) / n, A_ub=A, b_ub=-np.array(rhs), bounds=[(0, None)] * n, method="highs")
    av = res.fun
    off = D[~np.eye(n, dtype=bool)]
    ell = np.log(RHO0 / off).mean()
    cd = math.ceil(2 * math.sqrt(d)) ** d
    s = 2 * cd * (n - 1) ** (-1 / d) * av
    th = (d - 1) / (2 * d)
    ok = all(g[i + 1] <= s / math.log(R0 / (RHO0 * 2.0 ** -(i + 1))) * g[i] ** th + 1e-12 for i in range(len(g) - 1))
    return av, n ** (1 / d) / av, n ** (1 / d) * ell / av, ok


def sets(n, d):
    side = RHO0 / math.sqrt(d)
    yield "uniform", rng.random((n, d)) * side
    yield "one cluster 1e-8", rng.random((n, d)) * side * 1e-8
    k = n // 4
    yield "sparse + cluster 1e-12 (1/4)", np.vstack([rng.random((n - k, d)) * side, side / 2 + rng.random((k, d)) * side * 1e-12])
    c = rng.random((n // 2, d)) * side * 0.999
    v = rng.standard_normal((n // 2, d))
    v /= np.linalg.norm(v, axis=1)[:, None]
    yield "pairs at distance 1e-10", np.vstack([c, c + 1e-10 * side * v])
    r = np.exp(-rng.random(n) * 25)
    v = rng.standard_normal((n, d))
    v /= np.linalg.norm(v, axis=1)[:, None]
    yield "log-uniform radii", side / 2 + side / 2 * r[:, None] * v
    yield "collinear geometric 2^-i", np.hstack([(side * 2.0 ** (-np.arange(n) * 30.0 / n))[:, None], np.zeros((n, d - 1))])
    pts, sc = np.zeros((n, d)), side
    for _ in range(9):
        pts += sc * rng.integers(0, 2, (n, d)) * 0.95
        sc *= 0.05
    yield "Cantor dust ratio 0.05", pts + sc * rng.random((n, d))
    p = 2 * d / (d + 1)
    r = np.exp(-(rng.random(n) ** (-1 / (p - 0.02)) - 1))
    yield "critical power profile", side / 2 + side / 2 * np.maximum(r, 1e-11)[:, None] * v


print("%2s %5s %-32s %9s %7s %7s %s" % ("d", "kappa", "set", "min avg G", "r1", "r2", "(5.3)"))
best = {}
for d in (2, 3):
    for n in (40, 160, 480):
        for name, Y in sets(n, d):
            av, r1, r2, ok = lp(Y, d)
            best.setdefault((d, n), []).append((r1, r2))
            print("%2d %5d %-32s %9.3f %7.3f %7.3f %s" % (d, n, name, av, r1, r2, ok))
for key, v in best.items():
    print("d=%d kappa=%d: max r1 = %.3f, max r2 = %.3f" % (key[0], key[1], max(a for a, _ in v), max(b for _, b in v)))

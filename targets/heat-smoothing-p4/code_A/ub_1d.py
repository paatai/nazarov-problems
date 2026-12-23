# Curated by Paata Ivanisvili
# Explicit upper bounds for the best constant lambda in E f^3 Lf >= lambda E f^4 on Hermite degrees [d, D] (any dimension):
# a one-variable polynomial g = sum_{n in [d,D]} a_n He_n with rational a_n and its exact ratio E g^3 Lg / E g^4.
# usage: python3 ub_1d.py d D [d D ...]
import sys
from fractions import Fraction as Fr
from math import factorial, sqrt
import numpy as np
from scipy.optimize import minimize
from scipy.special import roots_hermitenorm


def moments(D):
    # exact E He_a He_b He_c He_e via integer polynomials
    He = [[1], [0, 1]]
    for n in range(1, D):
        a = [0] + He[n]
        b = [-n * x for x in He[n - 1]] + [0] * (len(a) - len(He[n - 1]))
        He.append([x + y for x, y in zip(a, b)])
    df = [1]
    for j in range(1, 2 * D + 2):
        df.append(df[-1] * (2 * j - 1))
    def mul(p, q):
        r = [0] * (len(p) + len(q) - 1)
        for i, x in enumerate(p):
            for j, y in enumerate(q):
                r[i + j] += x * y
        return r
    def E(p):
        return sum(c * df[k // 2] for k, c in enumerate(p) if k % 2 == 0)
    return He, mul, E


def ratio(g, He, mul, E):
    P = [Fr(0)]
    LP = [Fr(0)]
    for n, a in g.items():
        h = [Fr(a) * c for c in He[n]]
        P = [x + y for x, y in zip(P + [Fr(0)] * max(0, len(h) - len(P)), h + [Fr(0)] * max(0, len(P) - len(h)))]
        h = [n * c for c in h]
        LP = [x + y for x, y in zip(LP + [Fr(0)] * max(0, len(h) - len(LP)), h + [Fr(0)] * max(0, len(LP) - len(h)))]
    P3 = mul(mul(P, P), P)
    return Fr(E(mul(P3, LP))) / Fr(E(mul(P3, P)))


args = [int(t) for t in sys.argv[1:]]
for d, D in zip(args[::2], args[1::2]):
    Q = 2 * D + 1
    x, w = roots_hermitenorm(Q); w = w / w.sum()
    H = np.zeros((D + 1, Q)); H[0] = 1; H[1] = x
    for a in range(1, D): H[a + 1] = (x * H[a] - sqrt(a) * H[a - 1]) / sqrt(a + 1)
    H = H[d:]; deg = np.arange(d, D + 1)
    def R(c):
        f = c @ H; return (w * f**3 * ((c * deg) @ H)).sum() / (w * f**4).sum()
    best = None; rng = np.random.default_rng(0)
    for _ in range(60):
        r = minimize(R, rng.standard_normal(D - d + 1) * 3.0 ** (-(deg - d) / 2), method="BFGS", options={"gtol": 1e-12, "maxiter": 5000})
        if best is None or r.fun < best.fun: best = r
    c = best.x / np.abs(best.x).max()
    # coefficients for He_n = sqrt(n!) h_n
    a = [c[i] / sqrt(factorial(n)) for i, n in enumerate(deg)]
    s = max(abs(v) for v in a)
    He, mul, E = moments(D)
    for den in (50, 200, 1000, 10000):
        g = {int(n): Fr(int(round(v / s * den)), den) for n, v in zip(deg, a) if round(v / s * den) != 0}
        r = ratio(g, He, mul, E)
        if float(r) - best.fun < 1e-5:
            break
    print("[%d,%d]: numerical infimum %.7f; g = %s: exact ratio %s = %.7f"
          % (d, D, best.fun, " + ".join("%s He_%d" % (v, n) for n, v in g.items()), r if len(str(r)) < 60 else "(long fraction)", float(r)))

"""Curated by Paata Ivanisvili.

Sanity check of Theorem 1 with Q(xi) = i xi_1 (claim P7; evidence only).
Field F_1 = d_1 G, G = q*W, q = sech(x_1) sech(x_2), m = 2.  Its spectral density
xi_1^2 |q^|^2 vanishes on a line; (L_Q) holds with Q = i xi_1 (degree s = 1), b > pi sqrt 2.
Theorem 1: density of (F_1, grad F_1) at x_1..x_n is <= C^n prod coth(alpha|x_i-x_j|)^{(s+2)(m+1)} = ^9.

Cov(d^g G(x), d^h G(y)) = (-1)^{|h|} (d^{g+h} K)(x-y), K = k(x_1) k(x_2), k(t) = 2t/sinh t.
k and its derivatives are evaluated from the power series 2t/sinh t = 2 sum (2-2^{2j}) B_{2j} t^{2j}/(2j)!,
so the points are kept in the unit square.
"""
import random
from mpmath import mp, mpf, matrix, log, coth, pi, sqrt, bernoulli, factorial

mp.dps = 260
ALPHA = pi / (4 * mpf("4.6"))
NT = 290
COEF = [2 * (2 - mpf(2) ** (2 * j)) * bernoulli(2 * j) / factorial(2 * j) for j in range(NT)]


def kder(t, r):
    """r-th derivative of k at t, |t| <= 1"""
    s = mpf(0)
    t = mpf(t)
    for j in range((r + 1) // 2, NT):
        e = 2 * j
        c = COEF[j]
        for i in range(r):
            c *= e - i
        s += c * (t ** (e - r) if e > r else 1)
    return s


FUN = [(1, 0), (2, 0), (1, 1)]  # F_1, d_1 F_1, d_2 F_1 as derivatives of G


def stats(pts):
    n = len(pts)
    G = matrix(3 * n, 3 * n)
    for i, a in enumerate(pts):
        for j, b in enumerate(pts):
            d1 = [kder(a[0] - b[0], r) for r in range(5)]
            d2 = [kder(a[1] - b[1], r) for r in range(3)]
            for p, g in enumerate(FUN):
                for q, h in enumerate(FUN):
                    G[3 * i + p, 3 * j + q] = (-1) ** (h[0] + h[1]) * d1[g[0] + h[0]] * d2[g[1] + h[1]]
    L = mp.cholesky(G)
    ld = 2 * sum(log(L[i, i]) for i in range(3 * n))
    s = mpf(0)
    for i in range(n):
        for j in range(i):
            s += log(coth(ALPHA * sqrt((pts[i][0] - pts[j][0]) ** 2 + (pts[i][1] - pts[j][1]) ** 2)))
    return float(-ld / 2), float(s), float((-ld / 2 - 9 * s) / n)


random.seed(1)
P = lambda x, y: (mpf(x), mpf(y))
print("%-36s %3s %12s %14s %10s" % ("configuration", "n", "-logdet/2", "sum log coth", "L(n)"))
tests = [("two points, e_1, 1e-2", [P(0, 0), P("1e-2", 0)]),
         ("two points, e_1, 1e-6", [P(0, 0), P("1e-6", 0)]),
         ("two points, e_2, 1e-2", [P(0, 0), P(0, "1e-2")]),
         ("two points, e_2, 1e-6", [P(0, 0), P(0, "1e-6")]),
         ("line e_1, spacing 0.1, n=6", [P(mpf(i) / 10, 0) for i in range(6)]),
         ("line e_2, spacing 0.1, n=6", [P(0, mpf(i) / 10) for i in range(6)]),
         ("grid 3x3, spacing 0.1", [P(mpf(i) / 10, mpf(j) / 10) for i in range(3) for j in range(3)]),
         ("random in [0,1]^2, n=8", [P(random.random(), random.random()) for _ in range(8)]),
         ("random in [0,1]^2, n=12", [P(random.random(), random.random()) for _ in range(12)])]
for name, pts in tests:
    a, s, v = stats(pts)
    print("%-36s %3d %12.3f %14.3f %10.3f" % (name, len(pts), a, s, v), flush=True)

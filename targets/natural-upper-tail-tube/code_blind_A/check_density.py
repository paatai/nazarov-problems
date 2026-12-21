"""Curated by Paata Ivanisvili.

Sanity check of P1 (evidence only, not part of any proof).
Field: m = 2, q(x) = sech(x_1) sech(x_2); covariance K(x) = k(x_1) k(x_2),
k(t) = int sech(s) sech(s+t) ds = 2t/sinh(t), k(0) = 2.
|q^(xi)|^2 = pi^4 sech^2(pi xi_1/2) sech^2(pi xi_2/2), so (L) holds for every
b > pi*sqrt(2) = 4.443; we take b = 4.6, alpha = pi/(4b) = 0.1707.

For point sets x_1..x_n we compute the covariance matrix G of (F, grad F)(x_j)
in high precision and report

  L(n) = [ -(1/2) log det G - 2(m+1) sum_{i<j} log coth(alpha |x_i-x_j|) ] / n ,

which P1 says is bounded above by a constant independent of the point set and of n.
We also report the ratio  rho = -(1/2) log det G / sum_{i<j} log coth(...).
"""
import random
import sys
from mpmath import mp, mpf, matrix, sinh, cosh, log, coth, pi, sqrt, exp, taylor

mp.dps = 700
B = mpf("4.6")
ALPHA = pi / (4 * B)

# Taylor coefficients of k(t) = 2t/sinh t at 0, for small t
KT = taylor(lambda t: 2 * t / sinh(t) if t != 0 else mpf(2), 0, 0)


def k012(t):
    """k, k', k'' at t (exact formulas; series for tiny t)."""
    t = mpf(t)
    if abs(t) < mpf(10) ** (-300):
        # k(t) = 2 - t^2/3 + 7 t^4/180 - ...
        return 2 - t * t / 3 + 7 * t**4 / 180, -2 * t / 3 + 7 * t**3 / 45, -mpf(2) / 3 + 7 * t * t / 15
    s, c = sinh(t), cosh(t)
    k0 = 2 * t / s
    k1 = 2 / s - 2 * t * c / s**2
    k2 = -4 * c / s**2 - 2 * t / s + 4 * t * c**2 / s**3
    return k0, k1, k2


def cov(points):
    n = len(points)
    G = matrix(3 * n, 3 * n)
    for i, (a1, a2) in enumerate(points):
        for j, (b1, b2) in enumerate(points):
            k = k012(a1 - b1)
            l = k012(a2 - b2)
            # Cov(d^g F(x), d^h F(y)) = (-1)^{|h|} d^{g+h}K(x-y)
            G[3 * i, 3 * j] = k[0] * l[0]
            G[3 * i + 1, 3 * j] = k[1] * l[0]
            G[3 * i + 2, 3 * j] = k[0] * l[1]
            G[3 * i, 3 * j + 1] = -k[1] * l[0]
            G[3 * i, 3 * j + 2] = -k[0] * l[1]
            G[3 * i + 1, 3 * j + 1] = -k[2] * l[0]
            G[3 * i + 2, 3 * j + 2] = -k[0] * l[2]
            G[3 * i + 1, 3 * j + 2] = -k[1] * l[1]
            G[3 * i + 2, 3 * j + 1] = -k[1] * l[1]
    return G


def logdet_spd(G):
    n = G.rows
    L = mp.cholesky(G)
    return 2 * sum(log(L[i, i]) for i in range(n))


def stats(points):
    n = len(points)
    ld = logdet_spd(cov(points))
    s = mpf(0)
    for i in range(n):
        for j in range(i):
            d = sqrt((points[i][0] - points[j][0]) ** 2 + (points[i][1] - points[j][1]) ** 2)
            s += log(coth(ALPHA * d))
    val = (-ld / 2 - 6 * s) / n
    return float(-ld / 2), float(s), float(val), float(-ld / 2 / s) if s else float("nan")


def P(x, y):
    return (mpf(x), mpf(y))


random.seed(5)
print("b = %s, alpha = %.4f, claimed exponent 2(m+1) = 6" % (B, float(ALPHA)))
print("%-44s %3s %12s %12s %10s %8s" % ("configuration", "n", "-logdet/2", "sum log coth", "L(n)", "ratio"))


def row(name, pts):
    a, s, v, r = stats(pts)
    print("%-44s %3d %12.3f %12.3f %10.3f %8.3f" % (name, len(pts), a, s, v, r))
    sys.stdout.flush()


for e in ("1", "1e-1", "1e-2", "1e-4", "1e-8"):
    row("two points, distance %s" % e, [P(0, 0), P(e, 0)])
for n in (2, 4, 8, 12, 16):
    row("line, spacing 0.1", [P(mpf(i) / 10, 0) for i in range(n)])
for n in (2, 4, 8, 12):
    row("line, spacing 1e-3", [P(mpf(i) / 1000, 0) for i in range(n)])
for k in (2, 3, 4):
    row("grid %dx%d, spacing 0.1" % (k, k), [P(mpf(i) / 10, mpf(j) / 10) for i in range(k) for j in range(k)])
for k in (2, 3, 4):
    row("grid %dx%d, spacing 1" % (k, k), [P(i, j) for i in range(k) for j in range(k)])
for n in (4, 8, 16):
    for _ in range(2):
        row("random in [0,1]^2", [P(random.random(), random.random()) for _ in range(n)])
for n in (4, 8, 16):
    row("random in [0,5]^2", [P(5 * random.random(), 5 * random.random()) for _ in range(n)])


def cantor(level):
    """binary hierarchical set: two halves at distance exp(-2^l) at level l"""
    pts = [P(0, 0)]
    for l in range(level):
        r = exp(-mpf(2) ** l)
        th = random.random() * 6.283
        off = (r * mp.cos(th), r * mp.sin(th))
        pts = pts + [(p[0] + off[0], p[1] + off[1]) for p in pts]
    return pts


for lev in (2, 3, 4):
    row("hierarchical, %d levels" % lev, cantor(lev))

"""Brute-force check of R4 (evidence only).

K = [-1,1]^n, U = (0,1) x (-R,R)^(n-1).  delta(c) = l^inf distance from c to the complement of U
= min(c_1, 1-c_1, R-|c_j|), S(c) = c + delta(c) K, and
    rho_U(y) = int_U 1{|y-c|_inf <= delta(c)} / (2 delta(c))^n dc.
We evaluate this integral by a midpoint rule on a grid of centres (no use of the structure of the
proof), and compare with (1/2) log(1/(y_1(1-y_1))).

Reduction used for speed only: delta(c) <= min(c_1, 1-c_1) <= 1/2 for every c in U, so only centres
with |c_j - y_j| <= 1/2 (j >= 2) can contribute.
"""
import numpy as np


def delta(c1, rest, R):
    d = np.minimum(c1, 1.0 - c1)
    for cj in rest:
        d = np.minimum(d, R - np.abs(cj))
    return d


def rho_2d(y, R, m1=4000, m2=4000):
    y1, y2 = y
    h1 = 1.0 / m1
    lo, hi = max(-R, y2 - 0.5), min(R, y2 + 0.5)
    h2 = (hi - lo) / m2
    c2 = lo + (np.arange(m2) + 0.5) * h2
    total = 0.0
    for i in range(m1):
        c1 = (i + 0.5) * h1
        d = delta(c1, [c2], R)
        ok = (np.abs(y1 - c1) <= d) & (np.abs(y2 - c2) <= d) & (d > 0)
        total += np.sum(1.0 / (2.0 * d[ok]) ** 2)
    return total * h1 * h2


def rho_3d(y, R, m=500):
    y1, y2, y3 = y
    h1 = 1.0 / m
    lo2, hi2 = max(-R, y2 - 0.5), min(R, y2 + 0.5)
    lo3, hi3 = max(-R, y3 - 0.5), min(R, y3 + 0.5)
    h2, h3 = (hi2 - lo2) / m, (hi3 - lo3) / m
    c2 = lo2 + (np.arange(m) + 0.5) * h2
    c3 = lo3 + (np.arange(m) + 0.5) * h3
    C2, C3 = np.meshgrid(c2, c3, indexing="ij")
    total = 0.0
    for i in range(m):
        c1 = (i + 0.5) * h1
        d = delta(c1, [C2, C3], R)
        ok = (np.abs(y1 - c1) <= d) & (np.abs(y2 - C2) <= d) & (np.abs(y3 - C3) <= d) & (d > 0)
        total += np.sum(1.0 / (2.0 * d[ok]) ** 3)
    return total * h1 * h2 * h3


def rho_3d_adaptive(y, R, m1=2000, m=300):
    """Same integral; since delta(c) <= h(c_1) := min(c_1, 1-c_1) on U, a centre can contribute only if
    |c_1 - y_1| <= h(c_1) and |c_j - y_j| <= h(c_1); grid those boxes with m x m points each."""
    y1, y2, y3 = y
    a, b = y1 / 2.0, (1.0 + y1) / 2.0
    h1 = (b - a) / m1
    total = 0.0
    for i in range(m1):
        c1 = a + (i + 0.5) * h1
        hc = min(c1, 1.0 - c1)
        lo2, hi2 = max(-R, y2 - hc), min(R, y2 + hc)
        lo3, hi3 = max(-R, y3 - hc), min(R, y3 + hc)
        h2, h3 = (hi2 - lo2) / m, (hi3 - lo3) / m
        C2, C3 = np.meshgrid(lo2 + (np.arange(m) + 0.5) * h2, lo3 + (np.arange(m) + 0.5) * h3, indexing="ij")
        d = delta(c1, [C2, C3], R)
        ok = (np.abs(y1 - c1) <= d) & (np.abs(y2 - C2) <= d) & (np.abs(y3 - C3) <= d) & (d > 0)
        total += np.sum(1.0 / (2.0 * d[ok]) ** 3) * h2 * h3
    return total * h1


def formula(y1):
    return 0.5 * np.log(1.0 / (y1 * (1.0 - y1)))


if __name__ == "__main__":
    R = 1.5
    print("n = 2, R = %.2f (formula claimed for |y_2| <= R-1 = %.2f)" % (R, R - 1))
    for y in [(0.5, 0.0), (0.1, 0.3), (0.02, -0.5), (0.9, 0.5), (0.3, 0.9), (0.3, 1.3)]:
        r = rho_2d(y, R)
        tag = "in claimed region" if abs(y[1]) <= R - 1 else "outside claimed region"
        print("  y = %-14s rho = %.5f  formula = %.5f  diff = %+.2e  (%s)"
              % (str(y), r, formula(y[0]), r - formula(y[0]), tag))
    print("n = 3, R = %.2f" % R)
    for y in [(0.5, 0.0, 0.0), (0.15, 0.4, -0.2), (0.05, 0.5, 0.5), (0.3, 1.2, 0.0)]:
        r = rho_3d(y, R)
        tag = "in claimed region" if max(abs(y[1]), abs(y[2])) <= R - 1 else "outside claimed region"
        print("  y = %-18s rho = %.5f  formula = %.5f  diff = %+.2e  (%s)"
              % (str(y), r, formula(y[0]), r - formula(y[0]), tag))
    print("n = 3, R = %.2f, adaptive grid (box of half-width min(c_1,1-c_1) around y for each c_1)" % R)
    for y in [(0.5, 0.0, 0.0), (0.15, 0.4, -0.2), (0.05, 0.5, 0.5), (0.01, -0.3, 0.45), (0.3, 1.2, 0.0)]:
        r = rho_3d_adaptive(y, R)
        tag = "in claimed region" if max(abs(y[1]), abs(y[2])) <= R - 1 else "outside claimed region"
        print("  y = %-18s rho = %.5f  formula = %.5f  diff = %+.2e  (%s)"
              % (str(y), r, formula(y[0]), r - formula(y[0]), tag))

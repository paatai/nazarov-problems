# Curated by Paata Ivanisvili
# Remark 9.3: growth of Omega(iy) = iy prod (1 + y^2/x_k^2) for the extremal function (p = 1) and for F_L, L = 1.  Evidence only.
import sys
sys.dont_write_bytecode = True
import numpy as np
from solve_eq import Solver

p, h, q = 1.0, 0.06, 0.5
K = 20000


def points(S, g, vinf):
    c = 2 / np.pi * S.h * np.sum((S.D @ g) * S.x)          # (1/pi) int (v(oo) - v) dt
    pts = np.zeros(K + 1)
    for k in range(1, K + 1):
        if k <= 60:
            a, b = max((k - 1) * np.pi, 1e-9), k * np.pi
            for _ in range(60):
                m = 0.5 * (a + b)
                if m + S.upper(g, m)[0] > k * np.pi:
                    b = m
                else:
                    a = m
            pts[k] = 0.5 * (a + b)
        else:                                               # y + vinf - c/y = k pi
            t = k * np.pi - vinf
            pts[k] = 0.5 * (t + np.sqrt(t * t + 4 * c))
    return pts[1:], c


def logOmega(y, pts):
    s = np.log(y) + np.sum(np.log1p((y / pts) ** 2))
    return s + y * y / (np.pi ** 2 * (len(pts) + 0.5))      # tail of the product


S = Solver(p, h, 1e-14, 22.0)
v0 = lambda t: 2 * np.arctan(t ** q * np.exp(np.minimum(t, 600.0)) / (2 * (1 + t) ** (p + q)))
g = (v0(np.exp(S.s + 1e-4)) - v0(np.exp(S.s - 1e-4))) / 2e-4
g *= np.pi / (S.h * g.sum())
g, l, nr = S.solve(g, np.log(0.4), -1)
P, c1 = points(S, g, np.pi)
print("extremal function: L0=%.10f c1=%.6f x_k: %s" % (np.exp(l), c1, np.round(P[:5], 5)))
print("   |Omega(iy)|/(y^2 e^y):", " ".join("y=%g: %.5f" % (y, np.exp(logOmega(y, P) - 2 * np.log(y) - y)) for y in (3, 10, 30, 100, 300)))
S = Solver(p, h, 1e-14, 17.0)
a = np.sqrt(2 / 6.0) * np.sin(np.pi / 4)
v0 = lambda t: 1 / (1 / (a * t ** q) + 6 * np.sinh(t) / t)
g = (v0(np.exp(S.s + 1e-4)) - v0(np.exp(S.s - 1e-4))) / 2e-4
for L in (6, 3, 1.5, 1.0):
    g, l, nr = S.solve(g, np.log(L), +1)
P, c = points(S, g, 0.0)
print("L=1: y_k/pi:", np.round(P[:4] / np.pi, 5), " y_k - k pi ->", P[59] - 60 * np.pi)
print("   |Omega(iy)|/e^y:", " ".join("y=%g: %.5f" % (y, np.exp(logOmega(y, P) - y)) for y in (3, 10, 30, 100, 300)))

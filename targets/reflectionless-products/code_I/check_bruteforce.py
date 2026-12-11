"""Evidence only (constructor_I, section 5.3): independent check of a solved level-2 configuration of multi.py
(beta = 0.5, g0 = 0.25, eps = 0.2, 0.14, d = 12): the field is recomputed with mpmath Hurwitz zeta and adaptive quadrature.
Usage (from targets/reflectionless-products): nice -n 10 python3 -B -W ignore code_I/check_bruteforce.py
"""
import sys
sys.path.insert(0, 'code_I')
import numpy as np
import mpmath as mp
import scipy.optimize as so
from numpy.polynomial import chebyshev as Ch
from scipy.integrate import quad
import multi

b = 0.5
cfg = multi.Config(b, 0.25, [0.2, 0.14], 12)
sol = so.least_squares(lambda pf: cfg.solve_linear(cfg.positions(pf))[1], np.array([cfg.hmid[j] for j in cfg.free]),
                       x_scale=cfg.hlen[cfg.free], xtol=1e-12, ftol=1e-14, gtol=1e-14)
p = cfg.positions(sol.x)
z, r = cfg.solve_linear(p)
m, d = cfg.m, cfg.d
c = z[:m * (d + 1)].reshape(m, d + 1)
w = z[m * (d + 1):]


def Phi(y):
    y = y - np.floor(y)
    return float(mp.zeta(b, y) - mp.zeta(b, 1 - y))


def Preg(y):
    return float(mp.zeta(b, 1 + y) - mp.zeta(b, 1 - y))


def field(x):
    tot = sum(w[j] * Phi(x - p[j]) for j in range(len(p)) if abs(((x - p[j]) + 0.5) % 1 - 0.5) > 1e-12)
    for i in range(m):
        a_, h_ = cfg.mid[i], cfg.h[i]
        xi = (x - a_) / h_
        T = lambda u: Ch.chebval(u, c[i])
        if -1 < xi < 1:
            s1, _ = quad(lambda u: (1 - u) ** (b / 2) * T(u), -1, xi, weight='alg', wvar=(b / 2, -b), limit=200, epsabs=1e-13)
            s2, _ = quad(lambda u: (1 + u) ** (b / 2) * T(u), xi, 1, weight='alg', wvar=(-b, b / 2), limit=200, epsabs=1e-13)
            rg, _ = quad(lambda u: Preg(x - a_ - h_ * u) * T(u), -1, 1, weight='alg', wvar=(b / 2, b / 2), limit=200,
                         epsabs=1e-13)
            tot += h_ ** (1 - b) * (s1 - s2) + h_ * rg
        else:
            v, _ = quad(lambda u: Phi(x - a_ - h_ * u) * T(u), -1, 1, weight='alg', wvar=(b / 2, b / 2), limit=200,
                        epsabs=1e-13)
            tot += h_ * v
    return tot


scale = max(abs(sum(w[j] * Phi(x - p[j]) for j in range(len(p)))) for x in np.linspace(-0.37, 0.37, 7) + 1e-3)
rng = np.random.default_rng(1)
pts = [cfg.mid[i] + cfg.h[i] * u for i, u in zip(rng.integers(0, m, 4), rng.uniform(-0.98, 0.98, 4))]
print("weights:", np.round(w, 6), " atom positions:", np.round(p, 6))
print("brute-force |W|/scale at 4 random support points:", [f"{abs(field(x)) / scale:.1e}" for x in pts])
print("brute-force |W|/scale at the atoms:", [f"{abs(field(pj)) / scale:.1e}" for pj in p])
hl = cfg.holes[2]
xh = hl[0] + 0.8 * (hl[1] - hl[0])
print(f"control: W/scale inside a level-2 hole at {xh:.4f}: {field(xh) / scale:.3f}")

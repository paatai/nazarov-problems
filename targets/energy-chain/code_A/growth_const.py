"""Explicit constant in the proven a-priori bound  sup_j u_j(t) <= Lambda(t),
Lambda(t) = inf_{kappa>0} kappa^{-1/2} tan( arctan(sqrt(1+kappa)) + sqrt(kappa) t ),
over kappa with arctan(sqrt(1+kappa)) + sqrt(kappa) t < pi/2  (theta = 1/(1+kappa))."""
import numpy as np
from mpmath import mp, mpf, atan, tan, sqrt, pi, findroot, cos
mp.dps = 30

def bound(kappa, t):
    a = atan(sqrt(1 + kappa)) + sqrt(kappa) * t
    if a >= pi / 2: return mp.inf
    return tan(a) / sqrt(kappa)

def Lam(t):
    best = mp.inf
    for lk in np.linspace(-12, 12, 2401):
        v = bound(mpf(10) ** lk, t)
        if v < best: best, bk = v, lk
    # refine
    lo, hi = bk - 0.01, bk + 0.01
    for _ in range(60):
        m1, m2 = lo + (hi - lo) / 3, hi - (hi - lo) / 3
        if bound(mpf(10) ** m1, t) < bound(mpf(10) ** m2, t): hi = m2
        else: lo = m1
    return bound(mpf(10) ** lo, t)

s = findroot(lambda s: 2 * s - cos(2 * s), 0.37)
print("asymptotic slope  min_s tan(s+pi/4)/s =", tan(s + pi / 4) / s, " at s =", s)
worst1 = 0; worst2 = 0
for t in [0, 1e-4, 1e-3, 0.01, 0.05, 0.1, 0.2, 0.5, 1, 2, 5, 10, 100, 1000]:
    L = Lam(mpf(t))
    maj = 1 + sqrt(2 * t) + mpf('6.12') * t
    print("t=%-8g Lambda=%.6f  1+sqrt(2t)+6.12t=%.6f  ratio=%.6f" % (t, float(L), float(maj), float(L / maj)))

# Curated by Paata Ivanisvili
"""Local problem in one variable (heuristic origin of the constant; not used in the proof).
Find the least c for which a function g on (0,1] exists with
 (A) -c g'' >= (1+|g'|)^2   (concavity for fixed m),   (B) g(y) >= g(y')-c log 2+|y-y'|  if 1 < 2y-y' <= 2   (dyadic step with growing m).
g solves (A) with equality; free parameter: the maximum point ym of g.  Compare with 4/(8-e).
Also: negative control for the test of Proposition 8 with c1 below 4/(8-e), and the simple strategy without the reflecting phase."""
from math import log, e, tanh
import numpy as np
c0 = 4/(8-e)


def g_of(c, ym, y):
    """solution of -c g'' = (1+|g'|)^2 with maximum at ym: 1/(1+|g'|) = 1-|y-ym|/c ; g(ym)=0"""
    d = np.abs(y-ym)
    with np.errstate(divide='ignore', invalid='ignore'):
        return np.where(d < c, c*np.log(1-d/c)+d, -np.inf)


def feasible(c, n=801):
    y = np.linspace(0, 1, n)[1:]
    Y, Yp = np.meshgrid(y, y, indexing='ij')
    mask = (2*Y-Yp > 1) & (2*Y-Yp <= 2)
    best = -9.
    for ym in np.linspace(max(1-c, 0)+1e-6, min(c, 1), 200):
        g = g_of(c, ym, y)
        if not np.isfinite(g[-1]):
            continue
        G = g[:, None]-g[None, :]+c*log(2)-np.abs(Y-Yp)
        best = max(best, np.nanmin(np.where(mask & np.isfinite(g[None, :]), G, np.inf)))
    return best


lo, hi = .5, 1.
while hi-lo > 1e-6:
    m = .5*(lo+hi)
    if feasible(m) >= 0:
        hi = m
    else:
        lo = m
print('least c for (A)+(B), numerically: %.6f ;  4/(8-e) = %.6f' % (hi, c0))
print('only (A): c = 1/2 (the interval (0,1) must have length < 2c)')
print('simple cycle without the reflecting phase: %.6f' % max(2*(1-x)/log(2/x) for x in np.linspace(.01, .99, 98001)))

from mpmath import mp, mpf
import check_upper as cu
for c1 in ('0.74', '0.75', '0.757', '0.7574', '0.76'):
    P = cu.Par.__new__(cu.Par)
    P.c1, P.dl, P.M, P.a, P.lnQ = mpf(c1), mpf(0), mpf(10), mpf('0.1'), mpf('1e20')
    P.rho, P.al, P.d1, P.K = 2*P.M+2, 1-1/P.M, mpf('1e-6'), mpf(2000)
    P.K1 = P.K+4+4*P.K*P.rho
    P.nu = P.a*cu.exp(-P.lnQ)/P.lnQ
    P.ka = P.al/(P.c1*cu.log(1+1/P.nu)+P.K1)
    f = mpf('1e-30')
    d = P.D(f, mpf(1), 2-P.c1/2, f)/(P.ka*f)
    print('control: c1 = %s, y = 1, mu = 2-c1/2, f_+ = 0: D/(kappa f) = %s' % (c1, mp.nstr(d, 6)))

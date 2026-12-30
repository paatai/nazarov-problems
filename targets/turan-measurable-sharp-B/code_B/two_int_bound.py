# Curated by Paata Ivanisvili
# Upper bound for |J1|+|J2| (one-sided, x=0, T=1, growth gamma) from the proven constraints:
#  (i)  a polynomial q (Theorem 2) with u_q(0)=0, u_q <= -sigma on [a1,1], u_q <= -gamma on [a2,1]  (weighted Green function)
#  (ii) interval theorem from the maximum point x1 of the gap: l1 <= (x1-a1) w(gamma-sigma), l2 <= (1-x1) w(gamma-sigma), b1<=x1<=a2
#  (iii) l1 <= b1 w(gamma)
# compared with the target w(gamma) = 1/cosh^2(gamma/2).
import sys
import numpy as np
from scipy.optimize import brentq, minimize

w = lambda g: 1 / np.cosh(g / 2) ** 2
GX, GW = np.polynomial.legendre.leggauss(60)

def quad_sing(f, a, b):
    """int_a^b f(x) dx, f with inverse square root singularities at the ends: x = mid + half*sin(pi s/2)"""
    s = np.pi / 2 * GX
    x = (a + b) / 2 + (b - a) / 2 * np.sin(s)
    return (f(x) * (b - a) / 2 * np.cos(s) * np.pi / 2 * GW).sum()

def drop(a1, ap, a2):  # V(a') - V(a2)
    return quad_sing(lambda x: np.sqrt(np.maximum(x - ap, 0) / ((x - a1) * (a2 - x) * (1 - x))), ap, a2)

def rise(a1, ap, a2):  # V(0) - V(a1)
    return quad_sing(lambda x: np.sqrt((ap - x) / ((a1 - x) * (a2 - x) * (1 - x))), 0.0, a1)

def V0(a1, a2, gam, sig):
    """sup of u_q(0) under (i)"""
    if a1 >= a2:
        return -1.0
    d = gam - sig
    top = np.arccosh(2 * (1 - a1) / (1 - a2) - 1)  # growth from J2 to a1 for polynomials
    if top <= d:  # constraint on [a1,a2] inactive
        return np.arccosh(2 / (1 - a2) - 1) - gam
    f = lambda ap: drop(a1, ap, a2) - d
    lo, hi = a1 + 1e-12, a2 - 1e-12
    if f(hi) > 0: return -1.0
    if f(lo) < 0: ap = lo
    else: ap = brentq(f, lo, hi, xtol=1e-12)
    return rise(a1, ap, a2) - sig

def best(gam, grid=26):
    """maximize l1+l2"""
    W = w(gam); res = (0,)
    # parametrize by sigma, l2, a1 ; l1 maximal allowed by (ii),(iii) with x1 = 1 - l2/w(d) (largest x1 allowed), b1 = a1+l1 <= x1
    def val(z, full=False):
        sig = gam * (0.5 + 0.5 * np.tanh(z[0])); d = gam - sig; wd = w(d)
        l2 = W * (0.5 + 0.5 * np.tanh(z[1])); a2 = 1 - l2
        x1 = min(1 - l2 / wd, a2)
        a1 = x1 * (0.5 + 0.5 * np.tanh(z[2]))
        if x1 <= 0: return -1.0 if not full else None
        l1 = (x1 - a1) * wd
        # (iii): l1 <= (a1+l1) W  -> l1 <= a1 W/(1-W)
        l1 = min(l1, a1 * W / (1 - W))
        v = V0(a1, a2, gam, sig)
        pen = 0 if v >= 0 else 50 * v
        if full: return dict(sig=sig, l1=l1, l2=l2, a1=a1, a2=a2, x1=x1, v=v, total=l1 + l2)
        return l1 + l2 + pen * W
    rng = np.random.default_rng(0)
    for t in range(14):
        z0 = rng.normal(size=3) * 1.3
        r = minimize(lambda z: -val(z), z0, method='Nelder-Mead', options=dict(maxiter=500, xatol=1e-7, fatol=1e-10))
        if -r.fun > res[0]: res = (-r.fun, val(r.x, True))
    return res

if __name__ == '__main__':
    for gam in (0.5, 1.0, 1.5, 2.0, 3.0, 4.0, 6.0, 8.0):
        b, info = best(gam)
        print('gamma %.2f target w = %.6f  bound %.6f  ratio %.4f ' % (gam, w(gam), b, b / w(gam)), {k: round(float(v), 5) for k, v in info.items()})
        sys.stdout.flush()

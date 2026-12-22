# Curated by Paata Ivanisvili
"""Exact degenerate point: tune theta so that T_+ - T_- (at the maximal planes of K1) has an exact double zero, and compare with first order formulas
   T_+ - T_- = -2(1-z) delta(z) + O(a^2),   log(k_+/k_-) = 4 nu R[(1-z) abar'(z)+delta(z)] + O(a^2)."""
import numpy as np, sys
from numpy.polynomial import polynomial as Po
from scipy.optimize import brentq, minimize_scalar
from bodies import Body, poly_a


def gap(K, z):
    J, p = K.maxJ(z); tp, tm = K.ends(z, p)
    return (tp + tm) / (1 - z), tp, -tm, p


def tune(d, z0, P, Q, amp):
    def low(th):
        K = Body(d, poly_a(d, z0, P, Q, amp, th)[0])
        f = lambda z: float(gap(K, np.array([z]))[0][0]) / abs(amp)
        r = minimize_scalar(f, bounds=(z0 - .12, z0 + .12), method="bounded", options=dict(xatol=1e-11))
        return r.fun, r.x
    ths = np.linspace(-.01, .01, 9); v = [low(t)[0] for t in ths]
    for a, b, va, vb in zip(ths, ths[1:], v, v[1:]):
        if va * vb < 0:
            th = brentq(lambda t: low(t)[0], a, b, xtol=1e-15); return th, low(th)[1]
    raise SystemExit("no double zero in range; minima %s" % v)


if __name__ == "__main__":
    for d, z0, P, Q, amp in ((3, .7, 1, -1.05, 1.0), (3, .7, 1, -1.05, 8.0), (5, .7, -1, 0, .3), (5, .7, -1.0, .02, 1.0)):
        a = poly_a(d, z0, P, Q, amp)[0]
        th, zs = tune(d, z0, P, Q, amp); a, al, ab, dl = poly_a(d, z0, P, Q, amp, th); K = Body(d, a)
        t = np.linspace(-1, 1, 401); w, dw, x, m = K.fun(t.copy())
        z = np.array([zs + .02, .85, .95, .999]); g, tp, tm, p = gap(K, z)
        print("d=%d amp=%g: theta=%.3e, double zero at z=%.6f, t0=%.6f; max|a|=%.3f, min w=%.3f, min m=%.3f" % (d, amp, th, zs, gap(K, np.array([zs]))[1][0], np.max(np.abs(Po.polyval(t, a))), w.min(), m.min()))
        print("    (T+-T-)/(1-z):", g, "\n    first order  :", -2 * Po.polyval(z, dl), flush=True)

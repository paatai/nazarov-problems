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


def tune(d, z0, P, Q, amp, n=28, width=.12):
    """secant iteration in theta for: min over z of (T_+-T_-)/(1-z) equals 0 (vectorised, one Chebyshev fit per theta)"""
    from numpy.polynomial import chebyshev as Ch
    x = np.cos(np.pi * (np.arange(n) + .5) / n); zz = z0 + width * x
    def low(th):
        K = Body(d, poly_a(d, z0, P, Q, amp, th)[0])
        c = Ch.chebfit(x, gap(K, zz)[0] / abs(amp), n - 1); dc = Ch.chebder(c)
        r = Ch.chebroots(dc); r = r[np.abs(r.imag) < 1e-9].real; r = r[np.abs(r) < .9]
        s = r[np.argmin(np.abs(r))]
        for _ in range(4):
            s = s - Ch.chebval(s, dc) / Ch.chebval(s, Ch.chebder(dc))
        return Ch.chebval(s, c), z0 + width * s
    t0, t1 = 0.0, 1e-3; f0, f1 = low(t0)[0], low(t1)[0]
    for _ in range(12):
        t2 = t1 - f1 * (t1 - t0) / (f1 - f0); t0, f0 = t1, f1; t1 = t2; f1 = low(t1)[0]
        if abs(f1) < 1e-15 or abs(t1 - t0) < 1e-15:
            break
    return t1, low(t1)[1]


if __name__ == "__main__":
    for d, z0, P, Q, amp in ((3, .7, 1, -1.05, 1.0), (3, .7, 1, -1.05, 8.0), (5, .7, -1, 0, .3), (5, .7, -1.0, .02, 1.0)):
        a = poly_a(d, z0, P, Q, amp)[0]
        th, zs = tune(d, z0, P, Q, amp); a, al, ab, dl = poly_a(d, z0, P, Q, amp, th); K = Body(d, a)
        t = np.linspace(-1, 1, 401); w, dw, x, m = K.fun(t.copy())
        z = np.array([zs + .02, .85, .95, .999]); g, tp, tm, p = gap(K, z)
        print("d=%d amp=%g: theta=%.3e, double zero at z=%.6f, t0=%.6f; max|a|=%.3f, min w=%.3f, min m=%.3f" % (d, amp, th, zs, gap(K, np.array([zs]))[1][0], np.max(np.abs(Po.polyval(t, a))), w.min(), m.min()))
        print("    (T+-T-)/(1-z):", g, "\n    first order  :", -2 * Po.polyval(z, dl), flush=True)

"""Convergence of r2_extremal's quadrature at the points with q < 2 and |x| >= 1 that it prints.

r2's own functions f_negative_x and f1_negative_x are called unchanged (from temporary copies of code/r2_extremal.py and
code/a1b_threshold_steepest_descent.py). During each call the quadrature routine is wrapped so that every subinterval of
r2's break-point list is integrated separately, as the routine does internally, and its error estimate is recorded. The
values are compared with the steepest-descent integration of a1b.
"""
import os
import shutil
import sys
import tempfile

import mpmath as mp

sys.dont_write_bytecode = True
HERE = os.path.dirname(os.path.abspath(__file__))
TMP = tempfile.mkdtemp()
for name in ("r2_extremal.py", "a1b_threshold_steepest_descent.py"):
    shutil.copy2(os.path.join(HERE, "..", "code", name), TMP)
sys.path.insert(0, TMP)
import a1b_threshold_steepest_descent as a1b  # noqa: E402
import r2_extremal as r2  # noqa: E402

_quad = mp.quad


def r2_with_error(fun, *args):
    """Calls an r2 function; returns its result and the largest subinterval error estimate divided by |integral|."""
    worst = []

    def quad_per_interval(f, pts, **kw):
        tot, errs = mp.mpf(0), []
        for a, b in zip(pts[:-1], pts[1:]):
            v, e = _quad(f, [a, b], error=True, **kw)
            tot += v
            errs.append(e)
        worst.append(max(errs) / abs(tot))
        return tot

    mp.quad = quad_per_interval
    try:
        res = fun(*args)
    finally:
        mp.quad = _quad
    return res, worst[-1]


print("q     x     function  r2 log|.|            a1b log|.|           r2 - a1b     largest subinterval error / value")
for q in [1.25, 1.5]:
    for x in [-1.0, -1.5, -2.0, -3.0]:
        (val, _), rel = r2_with_error(r2.f_negative_x, x, q, 1.0)
        lr = mp.log(abs(val))
        mp.mp.dps = 30
        la, _, _ = a1b.contour_integral(x, q, 1, False)
        print(f"{q:<5} {x:<5} {'f':<9} {float(lr):<20.10f} {float(la):<20.10f} {float(lr - la):+.2e}    {float(rel):.1e}")
        if x != -1.5:
            lr1, rel1 = r2_with_error(r2.f1_negative_x, x, q, 1.0)
            mp.mp.dps = 30
            la1, _, _ = a1b.contour_integral(x, q, 1, True)
            print(f"{q:<5} {x:<5} {'f_1':<9} {lr1:<20.10f} {float(la1):<20.10f} {float(lr1 - la1):+.2e}    {float(rel1):.1e}")
shutil.rmtree(TMP)

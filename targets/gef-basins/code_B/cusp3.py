"""Pitchfork family g = (z^2 - c) exp(a z^2 + b z^4)  (exploration only).
On the imaginary axis U(iy) = log(c+y^2) - (1/2+a) y^2 + b y^4, so with
A = 1/2 + a - 1/c > 0 small and B = b - 1/(2c^2) > 0 the origin is a max and
+-i y_s (y_s^2 ~ A/(2B)) are saddles.  Bump height ~ A^2/(4B).
Usage: python3 cusp3.py  (scan)"""
import sys
import numpy as np
from fastms import QexpPField, crit_points, trace_all2


def field(c, a, b):
    return QexpPField([-c, 0, 1], [0, 0, a, 0, b])


def check(c, a, b, B=None, h=0.03, verbose=False):
    F = field(c, a, b)
    r = np.sqrt(c)
    if B is None:
        B = r + 1.2
    crit, Lp = crit_points(F, B, h=h)
    zer = np.array([r + 0j, -r + 0j])
    sad = np.abs(Lp) > 1
    U = lambda z: F.U(np.array([z]))[0]
    ax = [k for k in np.nonzero(sad)[0] if abs(crit[k].real) < 1e-6 and crit[k].imag > 0]
    mx = [k for k in np.nonzero(~sad)[0] if abs(crit[k]) < 1e-6]
    res = []
    for k in ax:
        s, w = crit[k], Lp[k]
        al = np.angle(w)
        desc = 1j * np.exp(-0.5j * al)
        st = np.array([s + 1e-7 * desc, s - 1e-7 * desc])
        end, fin = trace_all2(F, st, -1, zer, crit, ds=0.002, nmax=80000, rz=0.005, rc=0.002, box=B + 3)
        res.append((s, abs(w), U(s), end))
    if verbose:
        for k in range(len(crit)):
            print("   %s %-24s |w|=%8.4f U=%9.5f" % ("sad" if sad[k] else "max", np.round(crit[k], 5), abs(Lp[k]), U(crit[k])))
    bump = (U(0j) - res[0][2]) if (res and mx) else np.nan
    w0 = abs(Lp[mx[0]]) if mx else np.nan
    return res, bump, w0


if __name__ == "__main__":
    for c in [2.0, 2.5, 3.0, 4.0, 6.0]:
        for A in [0.01, 0.03, 0.06]:
            for Bq in [0.01, 0.03, 0.1]:
                a = A - 0.5 + 1.0 / c
                b = Bq + 1.0 / (2 * c * c)
                try:
                    res, bump, w0 = check(c, a, b)
                except Exception as e:
                    print("c=%.2f A=%.3f B=%.3f error %s" % (c, A, Bq, e), flush=True)
                    continue
                txt = "; ".join("s=%s |w|=%.3f -> %s" % (np.round(s, 4), w, e) for s, w, u, e in res)
                print("c=%.2f A=%.3f B=%.3f a=%.4f b=%.4f bump=%.2e |w0|=%.3f  %s" % (c, A, Bq, a, b, bump, w0, txt), flush=True)

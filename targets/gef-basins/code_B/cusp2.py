"""Pitchfork design g = (z^2 - c) exp(b z^4), c slightly > 2, b > 1/8 (exploration only).
Origin = weak max; saddles at +-i y_s on the imaginary axis; zeros +-sqrt(c)."""
import sys
import numpy as np
from fastms import QexpPField, crit_points, trace_all2


def field(c, b):
    return QexpPField([-c, 0, 1], [0, 0, 0, 0, b])


def check(c, b, B=2.6, h=0.03, verbose=False):
    F = field(c, b)
    crit, Lp = crit_points(F, B, h=h)
    r = np.sqrt(c)
    zer = np.array([r + 0j, -r + 0j])
    sad = np.abs(Lp) > 1
    U = lambda z: F.U(np.array([z]))[0]
    # axis saddles
    ax = [k for k in np.nonzero(sad)[0] if abs(crit[k].real) < 1e-6 and crit[k].imag > 0]
    res = []
    for k in ax:
        s, w = crit[k], Lp[k]
        al = np.angle(w)
        desc = 1j * np.exp(-0.5j * al)
        st = np.array([s + 1e-7 * desc, s - 1e-7 * desc])
        end, fin = trace_all2(F, st, -1, zer, crit, ds=0.002, nmax=60000, rz=0.005, rc=0.002, box=B + 3)
        res.append((s, abs(w), U(s), end))
    if verbose:
        for k in range(len(crit)):
            print("   %s %-24s |w|=%8.4f U=%9.5f" % ("sad" if sad[k] else "max", np.round(crit[k], 5), abs(Lp[k]), U(crit[k])))
    return res


if __name__ == "__main__":
    for c in [2.05, 2.1, 2.2, 2.4]:
        for b in [0.14, 0.18, 0.25, 0.35]:
            res = check(c, b)
            txt = "; ".join("s=%s |w|=%.3f U=%.4f -> %s" % (np.round(s, 4), w, u, e) for s, w, u, e in res)
            print("c=%.2f b=%.2f  %s" % (c, b, txt), flush=True)

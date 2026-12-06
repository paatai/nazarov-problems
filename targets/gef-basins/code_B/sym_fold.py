"""Symmetric fold design g = (z^2-1) exp(b1 z^2 + b2 z^4)  (exploration only).

Along the imaginary axis U(iy) = log(1+y^2) - y^2/2 - b1 y^2 + b2 y^4.  With t = y^2,
U'(y)/(2y) = phi(t)/2,  phi(t) = (1-t)/(1+t) - 2 b1 + 4 b2 t.
Fold at height t0: b2 = 1/(2(1+t0)^2), 2 b1 = (1+2t0-t0^2)/(1+t0)^2.
"""
import sys
import numpy as np
from fastms import QexpPField, crit_points, trace_all2


def fold_params(t0):
    b2 = 1.0 / (2 * (1 + t0) ** 2)
    b1 = 0.5 * (1 + 2 * t0 - t0 ** 2) / (1 + t0) ** 2
    return b1, b2


def field(b1, b2):
    return QexpPField([-1, 0, 1], [0, 0, b1, 0, b2])


def axis_crit(b1, b2):
    # roots of phi(t) for t>0
    ts = np.linspace(1e-6, 20, 200001)
    ph = (1 - ts) / (1 + ts) - 2 * b1 + 4 * b2 * ts
    idx = np.nonzero(np.sign(ph[:-1]) != np.sign(ph[1:]))[0]
    return [np.sqrt(ts[i]) for i in idx]


def describe(b1, b2, B=3.0, verbose=True):
    F = field(b1, b2)
    crit, Lp = crit_points(F, B, h=0.05)
    zer = np.array([-1.0 + 0j, 1.0 + 0j])
    sad = np.abs(Lp) > 1
    out = []
    for s, w in zip(crit[sad], Lp[sad]):
        al = np.angle(w)
        asc = np.exp(-0.5j * al)
        desc = 1j * asc
        st = np.array([s + 1e-7 * desc, s - 1e-7 * desc])
        end, fin = trace_all2(F, st, -1, zer, crit, ds=0.003, nmax=40000, rz=0.01, rc=0.003, box=B + 2)
        out.append((s, abs(w), end, fin))
        if verbose:
            print("  saddle %s |w|=%.4f U=%.4f -> %s %s" % (np.round(s, 4), abs(w), F.U(np.array([s]))[0], end, np.round(fin, 3)))
    if verbose:
        for s, w in zip(crit[~sad], Lp[~sad]):
            print("  max %s |w|=%.4f U=%.4f" % (np.round(s, 4), abs(w), F.U(np.array([s]))[0]))
    return out


if __name__ == "__main__":
    for t0 in [float(a) for a in sys.argv[1:]]:
        b1, b2 = fold_params(t0)
        for db1 in [0.0, -0.002, -0.01]:
            print("t0=%.3f b1=%.5f b2=%.5f ys=%s" % (t0, b1 + db1, b2, np.round(axis_crit(b1 + db1, b2), 4)))
            describe(b1 + db1, b2)

"""Cusp (pitchfork) design for a double edge (exploration only):
    g = (z^2-1) exp(b1 z^2 + b2 z^4),  b1 = 1/2 + eps/2  (origin = max, weak in y),  b2 > 1/2.
Saddles at +-i y_s on the imaginary axis with horizontal descending directions.
"""
import sys
import numpy as np
from fastms import QexpPField, crit_points, trace_all2


def describe(b1, b2, B=2.5, h=0.03, verbose=True):
    F = QexpPField([-1, 0, 1], [0, 0, b1, 0, b2])
    crit, Lp = crit_points(F, B, h=h)
    zer = np.array([1.0 + 0j, -1.0 + 0j])
    sad = np.abs(Lp) > 1
    U = lambda z: F.U(np.array([z]))[0]
    out = []
    for s, w in zip(crit[sad], Lp[sad]):
        al = np.angle(w)
        desc = 1j * np.exp(-0.5j * al)
        st = np.array([s + 1e-7 * desc, s - 1e-7 * desc])
        end, fin = trace_all2(F, st, -1, zer, crit, ds=0.002, nmax=60000, rz=0.005, rc=0.002, box=B + 3)
        out.append((s, abs(w), U(s), end))
        if verbose:
            print("  saddle %-24s |w|=%8.4f U=%9.5f -> %s" % (np.round(s, 5), abs(w), U(s),
                  [("z", zer[e[1]].real) if e[0] == "z" else e for e in end]))
    if verbose:
        for s, w in zip(crit[~sad], Lp[~sad]):
            print("  max    %-24s |w|=%8.4f U=%9.5f" % (np.round(s, 5), abs(w), U(s)))
    return F, crit, Lp, out


if __name__ == "__main__":
    for b1, b2 in [(float(sys.argv[i]), float(sys.argv[i + 1])) for i in range(1, len(sys.argv), 2)]:
        print("b1=%.4f b2=%.4f" % (b1, b2))
        describe(b1, b2)

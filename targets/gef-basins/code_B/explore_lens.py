"""Explore g(z) = Q(z) exp(P(z)) with explicit polynomial Q (zeros) and P (exploration only)."""
import sys
import numpy as np
from ms import Potential, find_critical_points, separatrices

p = np.polynomial.polynomial

def QexpP(qc, pc, zeros):
    qc = np.asarray(qc, dtype=complex); pc = np.asarray(pc, dtype=complex)
    q1, q2 = p.polyder(qc), p.polyder(qc, 2)
    p1, p2 = p.polyder(pc), p.polyder(pc, 2)
    E = lambda z: np.exp(p.polyval(z, pc))
    g = lambda z: p.polyval(z, qc) * E(z)
    dg = lambda z: (p.polyval(z, q1) + p.polyval(z, qc) * p.polyval(z, p1)) * E(z)
    d2g = lambda z: (p.polyval(z, q2) + 2 * p.polyval(z, q1) * p.polyval(z, p1)
                     + p.polyval(z, qc) * (p.polyval(z, p2) + p.polyval(z, p1) ** 2)) * E(z)
    P = Potential(g, dg, d2g)
    P.zeros = list(zeros)
    return P

def report(P, B, h=0.08, show=True):
    crit = find_critical_points(P, (-B, B), (-B, B), h=h)
    seps = separatrices(P, crit, P.zeros, (-B, B, -B, B))
    lines = []
    for c in crit:
        lines.append("%s %s U=%.4f |w|=%.3f" % (c["kind"], np.round(c["z"], 4), c["U"], abs(c["w"])))
    for it in seps:
        lines.append("saddle %s desc-> %s asc-> %s" % (np.round(it["z"], 4), [d[1] for d in it["desc"]], [a[1] for a in it["asc"]]))
    if show:
        print("\n".join(lines))
    return crit, seps

if __name__ == "__main__":
    p2, p4 = float(sys.argv[1]), float(sys.argv[2])
    B = float(sys.argv[3]) if len(sys.argv) > 3 else 3.0
    P = QexpP([-1, 0, 1], [0, 0, p2, 0, p4], [1 + 0j, -1 + 0j])
    report(P, B)

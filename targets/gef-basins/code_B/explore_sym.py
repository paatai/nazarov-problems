"""Explore real-symmetric candidates g(z) = z exp(P(z)) (exploration only)."""
import sys
import numpy as np
from ms import Potential, find_critical_points, separatrices

def zexpP(pc):
    """g = z exp(P), P = sum pc[k] z^k (real coefficients allowed complex)."""
    p = np.polynomial.polynomial
    pc = np.asarray(pc, dtype=complex)
    d1 = p.polyder(pc); d2 = p.polyder(d1)
    g = lambda z: z * np.exp(p.polyval(z, pc))
    # L = 1/z + P', L' = -1/z^2 + P''
    dg = lambda z: (1 + z * p.polyval(z, d1)) * np.exp(p.polyval(z, pc))
    d2g = lambda z: (2 * p.polyval(z, d1) + z * p.polyval(z, d2) + z * p.polyval(z, d1) ** 2) * np.exp(p.polyval(z, pc))
    return Potential(g, dg, d2g, name="z exp P")

def cubic_from_roots(m, s, mp):
    e1 = 1/m + 1/s + 1/mp
    e2 = 1/(m*s) + 1/(m*mp) + 1/(s*mp)
    e3 = 1/(m*s*mp)
    return [0.0, -e1, (e2 + 1)/2, -e3/3]

if __name__ == "__main__":
    m, s, mp = map(float, sys.argv[1:4])
    pc = cubic_from_roots(m, s, mp)
    P = zexpP(pc)
    B = float(sys.argv[4]) if len(sys.argv) > 4 else 6
    crit = find_critical_points(P, (-B, B), (-B, B), h=0.1)
    zeros = [0j]
    for c in crit:
        print(c["kind"], np.round(c["z"], 4), "U=%.4f" % c["U"], "|w|=%.3f" % abs(c["w"]))
    seps = separatrices(P, crit, zeros, (-B, B, -B, B))
    for it in seps:
        print("saddle", np.round(it["z"], 4), "desc ->", [d[1] for d in it["desc"]], "asc ->", [a[1] for a in it["asc"]])

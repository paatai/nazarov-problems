"""g = z exp(P),  r U'(r) on the positive axis = Q(r) = (1 - r/rm)(1 - r/rs)(1 + gam r)  (exploration only)."""
import sys
import numpy as np
from explore_sym import zexpP
from ms import find_critical_points, separatrices

def spur_P(rm, rs, gam):
    s1 = 1/rm + 1/rs; p = rm*rs
    b1 = gam - s1
    b2 = (1 + 1/p - gam*s1)/2
    b3 = gam/(3*p)
    return [0.0, b1, b2, b3]

if __name__ == "__main__":
    rm, rs, gam = map(float, sys.argv[1:4])
    B = float(sys.argv[4]) if len(sys.argv) > 4 else 3
    pc = spur_P(rm, rs, gam)
    print("P coeffs", np.round(pc, 4))
    P = zexpP(pc)
    crit = find_critical_points(P, (-B, B), (-B, B), h=0.05)
    for c in crit:
        print(c["kind"], np.round(c["z"], 4), "U=%.4f" % c["U"], "|w|=%.3f" % abs(c["w"]))
    seps = separatrices(P, crit, [0j], (-B, B, -B, B))
    for it in seps:
        print("saddle", np.round(it["z"], 4), "desc->", [d[1] for d in it["desc"]], "asc->", [a[1] for a in it["asc"]])

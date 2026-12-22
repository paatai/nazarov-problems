# Curated by Paata Ivanisvili
"""Doubling of the equilibrium measure mu for polygons, polygonal arcs and the letter T (a slit attached to a side).
For centres a on Gamma (graded towards the vertices, down to distance 1e-8) and r = 1e-7 ... diam: max of mu(D(a,2r))/mu(D(a,r)), and the same for r in decades.
Also: local exponent of dmu/ds at the vertices against 1/alpha_l - 1 (max of the two angles for arcs)."""
import numpy as np
from polymap import *
R0 = 10.0**np.arange(-7, 1.01, .25)
def run(name, P):
    z = np.concatenate([[v] for v in P.V]); C = list(P.V); d = max(abs(a-b) for a in P.V for b in P.V)
    for l in range(len(P.V)):
        L = P.S[l][0][-1]; x = np.concatenate([10.0**np.arange(-8, 0, .25)*L/2, [L/2]]); C += list(P.V[l]+P.D[l]*x)+list(P.V[l]+P.D[l]*(L-x))
    best = {}; tot = (0,)
    for a in C:
        m = {}
        for r in R0*d:
            q = P.mu(a, 2*r)/P.mu(a, r); k = int(np.floor(np.log10(r/d)+1e-9)); best[k] = max(best.get(k, 0), q)
            if q > tot[0]: tot = (q, a, r)
    print("%-34s max ratio %.4g at a = %.3g%+.3gi, r = %.1e; per decade of r/diam:" % (name, tot[0], tot[1].real, tot[1].imag, tot[2]), " ".join("%d:%.3g" % (k, best[k]) for k in sorted(best)), flush=True)
run("square", square(grade=10)); run("star, 4 tips, angle 18 deg", star(4, .9, grade=10)); run("star, 4 tips, angle 1.8 deg", star(4, .99, grade=10)); run("rhombus, tip angle 5.4 deg", star(2, .97, grade=10)); run("rhombus, tip angle 0.18 deg", star(2, .999, grade=10))
run("star, 12 tips, angle 0.2 pi", star(12, .8, grade=10)); run("bent segment, 90 deg", bent(.5, grade=10)); run("bent segment, 9 deg", bent(.05, grade=10)); run("letter T (not a Jordan polygon)", tee(.6, grade=10))

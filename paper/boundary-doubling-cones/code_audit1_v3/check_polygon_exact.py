"""Paper audit 1 (v3): exact re-check of the star-shapedness test for the polygons P_I of Corollary 10.23.

certify_gauge.py (boundary_polygon) checks "positive consecutive cross products of the outer nodes sorted by angle"
in double precision. This script rebuilds the same meshes (spiral_pencil_fem.spiral_mesh, n = 24, nodes times 1.02,
beta_I = midpoint of I, right end of the last interval = nextafter(1.15, 2)), and
  - recomputes the consecutive cross products in exact rational arithmetic on the floating-point nodes;
  - reports the smallest cross product and the smallest sine of the angular gap;
  - checks that the boundary polygon winds exactly once around 0 (sum of angular increments = 2 pi);
  - checks that the boundary nodes are exactly the nodes on unmatched edges (consistency with the tiling check).
Run: OMP_NUM_THREADS=1 nice -n 10 python3 -B check_polygon_exact.py > check_polygon_exact.txt
"""
import math
import os
import sys
from fractions import Fraction

sys.dont_write_bytecode = True
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "code"))
import numpy as np  # noqa: E402

import spiral_pencil_fem as spf  # noqa: E402

PSI = lambda x: 0.3 + 0.5 * np.cos(2 * x)

intervals = [(0.99, 1.04), (1.04, 1.08), (1.08, 1.12), (1.12, np.nextafter(1.15, 2.0))]
allok = True
for (b1, b2) in intervals:
    bmid = 0.5 * (b1 + b2)
    z0, tri, bmask = spf.spiral_mesh(PSI, bmid, 24)
    z = (1 + 0.02) * z0
    bidx = np.nonzero(bmask)[0]
    ang = np.arctan2(z[bidx, 1], z[bidx, 0]) % (2 * np.pi)
    bidx = bidx[np.argsort(ang)]
    nb = len(bidx)
    crosses = []
    sines = []
    wind = 0.0
    for s in range(nb):
        i, j = int(bidx[s]), int(bidx[(s + 1) % nb])
        x0, y0 = Fraction(float(z[i, 0])), Fraction(float(z[i, 1]))
        x1, y1 = Fraction(float(z[j, 0])), Fraction(float(z[j, 1]))
        cr = x0 * y1 - y0 * x1
        dt = x0 * x1 + y0 * y1
        crosses.append(cr)
        sines.append(float(cr) / (math.hypot(float(x0), float(y0)) * math.hypot(float(x1), float(y1))))
        wind += math.atan2(float(cr), float(dt))
    exact_pos = all(c > 0 for c in crosses)
    k = wind / (2 * math.pi)
    # nodes on unmatched (boundary) edges of the triangulation
    from collections import Counter
    c = Counter()
    for (a, b, d) in tri:
        for (u, v) in ((a, b), (b, d), (d, a)):
            if c[(v, u)] > 0:
                c[(v, u)] -= 1
            else:
                c[(u, v)] += 1
    bnodes = sorted({u for (u, v), m in c.items() if m > 0} | {v for (u, v), m in c.items() if m > 0})
    same_nodes = bnodes == sorted(int(x) for x in bidx)
    ok = exact_pos and abs(k - 1) < 1e-9 and same_nodes
    allok &= ok
    print(f"I = [{b1}, {b2!r}]: {len(z)} nodes, {len(tri)} triangles, {nb} outer nodes")
    print(f"  exact consecutive cross products all > 0: {exact_pos}; min cross = {float(min(crosses)):.4e}; "
          f"min sin(gap) = {min(sines):.4e}; winding number = {k:.12f}; outer nodes = nodes of unmatched edges: {same_nodes}")
    print(f"  OK: {ok}")
print("ALL OK:", allok)

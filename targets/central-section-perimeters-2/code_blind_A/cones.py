# Curated by Paata Ivanisvili
"""m=4: smoothed double cones, gauge = sqrt(s^2+d1^2 z^2)+sqrt(z^2+d2^2 s^2) (sum of two ellipsoidal norms, hence a smooth norm), stretched by h.
Sign of the basis-independent determinant (ball: +).  Exploration only.
The determinant is read off at two latitudes near the pole; fewer than about 300 nodes do not resolve it (wrong signs)."""
import numpy as np, sys
from nullspace import detA, body
for m in (4,):
    for d2 in (.3, .2, .1):
        for d1 in (.5, .2):
            bd = body([1., d2], [d1, 1.], 1); out = []
            for h in (1, 3, 5, 12):
                out.append("%g:%s" % (h, " ".join("%+.1e" % detA(bd, h, m, n, 8) for n in (300, 450, 600))))
            print("m=%d d2(equator)=%.1f d1(tip)=%.1f  " % (m, d2, d1) + "  ".join(out), flush=True)

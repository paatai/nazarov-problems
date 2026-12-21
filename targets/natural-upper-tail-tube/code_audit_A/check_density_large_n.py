"""Curated by Paata Ivanisvili.
Evidence only: uniformity in n of Lemma 3.1 (constant C_D^n).  Same field and same test as check_density.py, with many points."""
import random

import mpmath as mp

import check_density as cd

mp.mp.dps = 450
random.seed(11)
print("%2s %-28s %3s %12s %12s %6s" % ("m", "configuration", "n", "logdens/n", "slack/n", "b"))
for m in (1, 2, 3):
    for name, side in (("random in unit cube", 1.0), ("random, density 1", None), ("lattice Z^m", 0)):
        for n in (8, 16, 32):
            if side is None:
                L = n ** (1.0 / m)
                pts = [[mp.mpf(L * random.random()) for _ in range(m)] for _ in range(n)]
            elif side == 0:
                r = 1
                while r**m < n:
                    r += 1
                pts = [[mp.mpf((i // r**t) % r) for t in range(m)] for i in range(n)]
            else:
                pts = [[mp.mpf(side * random.random()) for _ in range(m)] for _ in range(n)]
            a, s, b = cd.slack(pts, [tuple(range(m))] * n, m)
            print("%2d %-28s %3d %12.3f %12.3f %6.1f" % (m, name, n, a, s, b), flush=True)

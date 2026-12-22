# Curated by Paata Ivanisvili
"""Trend in k of the ratio (5/2-e)/(tau*K) of test_onestep.py (d=2, tau*K = 0.1, one Fourier mode m, phase phi; about 2 minutes); floating point, not part of the proof."""
import numpy as np
from test_onestep import plane
for k in (1, 4, 12, 30, 60):
    K = 2 * k + 3; eps = 0.1 / K; best = max(((2.5 - plane([(eps, m, p)], k, k + 16)) / 0.1, m, p) for m in (1, 2, 3, 4, 6, 8, 12) for p in (1.0, 1.5708, 2.5, 4.2, 4.7124))
    print("k=%2d: largest ratio %.4f at m=%g, phase %.2f" % (k, *best), flush=True)

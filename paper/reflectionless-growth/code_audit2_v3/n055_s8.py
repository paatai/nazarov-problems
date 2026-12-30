# Curated by Paata Ivanisvili
# s = 8: the condition (14.2) at kappa = 4 = s/2 holds with a positive margin, so it holds for some kappa > s/2 in every dimension.
import os, sys; sys.path.insert(0, os.path.dirname(__file__))
import numpy as np, n055_ranges as R
R.L = np.arange(0, 6)
for d in (10, 16, 20, 22, 30, 50, 100, 300, 1000):
    R.eta = np.concatenate([np.linspace(0.05, 30, 600), np.geomspace(30, 40*d, 1500)])
    m4 = R.margin(d, 8.0, 4.0)[0]
    lo, hi = 4.0, 7.0
    if R.margin(d, 8.0, 6.999)[0] > 0: lo = 6.999
    else:
        for _ in range(40):
            mid = (lo+hi)/2
            if R.margin(d, 8.0, mid)[0] > 0: lo = mid
            else: hi = mid
    print('d=%4d s=8: margin at kappa=4: %.4f;  largest admissible kappa %.4f > 4 = s/2' % (d, m4, lo))

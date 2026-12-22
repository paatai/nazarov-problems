"""Curated by Paata Ivanisvili
Control for window_dual.py: for a periodic sequence of shifts theta_i the window of every scale looks the same after one period.
So the norms ||F_j||_inf must repeat with this period and must not grow with j."""
import numpy as np
import window_dual as wd
wd.G = 2 ** 20; wd.t = -.5 + np.arange(wd.G) / wd.G
for pat in ((0, .5), (0, .37), (0, .37, .81), (0, .9, .2, .55)):
    for mb in (9, 12):
        lam, u, st, F, C1, n2, j0 = wd.build(np.array([pat[i % len(pat)] for i in range(mb)]), 'alt')
        print(f'shifts {pat} repeated, blocks {mb:2d}: ||F_j||_inf for j = {j0}, {j0+1}, ...:', ' '.join('%8.1f' % abs(f).max() for f in F), flush=True)

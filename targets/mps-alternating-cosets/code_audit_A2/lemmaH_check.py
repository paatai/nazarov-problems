"""Curated by Paata Ivanisvili
Audit A2, check 6: the lemma on Hilbert sums (Section 5 of audit_hostile_A2.md).  For delta-separated W and the weights p_w built from
rho = Re tan(pi w/6):  max_y |sum p_w/(y-w)| * #W / (1 + 1/dist(y,W)),  the same with equal weights p_w = 1/#W, and max p_w * #W (bound 6/pi)."""
import os; os.environ['OMP_NUM_THREADS'] = '1'
import numpy as np
from extension_check import weights
rnd = np.random.default_rng(5)
for name in ("progression", "random gaps 1/2..3", "two far clusters"):
    for n in (10, 100, 1000, 6000):
        if name[0] == 'p': W = np.arange(n) * 1.
        elif name[0] == 'r': W = np.cumsum(.5 + 2.5 * rnd.random(n))
        else: W = np.r_[np.arange(n // 2) * .5, 50 * n + np.arange(n - n // 2) * .5]
        p, mass = weights(W); y = np.r_[W[0] - np.geomspace(.01, 3 * n, 400), W[-1] + np.geomspace(.01, 3 * n, 400), rnd.uniform(W[0] - n, W[-1] + n, 1500), W[n // 2 - 1] + np.geomspace(.01, 3 * n, 400)]; best = [0, 0]
        for i in range(0, len(y), 200):
            D = y[i:i + 200, None] - W; d = 1 + 1 / np.abs(D).min(1); best[0] = max(best[0], (np.abs((p / D).sum(1)) / d).max() * n); best[1] = max(best[1], (np.abs((1 / n / D).sum(1)) / d).max() * n)
        print("%-20s n = %5d: weights of the lemma %.2f;  equal weights %.2f;  n max p = %.2f;  mass %.4f" % (name, n, best[0], best[1], p.max() * n, mass), flush=True)

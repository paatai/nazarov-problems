# Audit 2 (paper v9): replicate check_K7 of code_hostile_K/test1.py (same seed, same draws) and
# print the trials in which the global minimum ratio is at an m-m gap.
import sys
sys.path.insert(0, '/workspace/targets/reflectionless-products/code_hostile_K')
import numpy as np
from eq import solve, ratios
rng = np.random.default_rng(12345)
trials = 60; cnt = 0; worst = np.inf
for t in range(trials):
    beta = rng.choice([0.1, 0.3, 0.5, 0.8, 0.95])
    n = int(rng.integers(3, 40)); mode = t % 4
    if mode == 0: k = rng.integers(1, 4, n)
    elif mode == 1: k = np.where(rng.random(n) < 0.8, 1, rng.integers(2, 60, n))
    elif mode == 2:
        k = np.ones(n, int); k[::3] = rng.integers(5, 40)
    else:
        k = np.ones(n, int); k[0] = rng.integers(2, 500); k[n // 2] = rng.integers(2, 500)
    c = k / k.sum(); m = 1 / k.sum()
    q, res = solve(c, beta); r = ratios(q, c)
    nxt = np.roll(k, -1); mm = (k == 1) & (nxt == 1); heavy = ~mm
    lam_star = r[heavy].min() if heavy.any() else np.inf
    bound = min(1 / (1 + m), lam_star); worst = min(worst, r.min() - bound)
    if mm.any() and np.argmin(r) in np.where(mm)[0]:
        cnt += 1
        print(f"t={t} mode={mode} beta={beta} n={n} res={res:.1e} k={list(k)} min={r.min():.12f} max={r.max():.12f} "
              f"mm-min={r[mm].min():.12f} heavy-min={lam_star if np.isfinite(lam_star) else 'none'}")
print(f"{trials} trials: worst (min ratio - bound) = {worst:.3e}; global min at an m-m gap in {cnt} trials")

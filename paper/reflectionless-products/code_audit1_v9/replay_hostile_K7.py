"""Paper audit 1 (v9), scratch check (evidence only).

Replays check_K7 of targets/reflectionless-products/code_hostile_K/test1.py (same seed, same order of random draws,
as in the run that produced test1_K7_K9p_K8.txt) and prints the trials in which the global minimum ratio is attained
at a gap between two particles of the smallest weight m, with the weight pattern and the spread of the ratios.
Run with the working directory code_hostile_K (it imports test1 and eq from there).
"""
import numpy as np

import test1
from eq import solve, ratios

rng = test1.rng
cnt = 0
for t in range(60):
    beta = rng.choice([0.1, 0.3, 0.5, 0.8, 0.95])
    n = int(rng.integers(3, 40))
    mode = t % 4
    if mode == 0:
        k = rng.integers(1, 4, n)
    elif mode == 1:
        k = np.where(rng.random(n) < 0.8, 1, rng.integers(2, 60, n))
    elif mode == 2:
        k = np.ones(n, int)
        k[::3] = rng.integers(5, 40)
    else:
        k = np.ones(n, int)
        k[0] = rng.integers(2, 500)
        k[n // 2] = rng.integers(2, 500)
    c = k / k.sum()
    m = 1 / k.sum()
    q, res = solve(c, beta)
    r = ratios(q, c)
    nxt = np.roll(k, -1)
    mm = (k == 1) & (nxt == 1)
    if mm.any() and np.argmin(r) in np.where(mm)[0]:
        cnt += 1
        print(f"trial {t} mode {mode} beta={beta} n={n} distinct k={sorted(set(k.tolist()))} "
              f"min ratio={r.min():.15f} max ratio={r.max():.15f} res={res:.1e}")
print(f"trials with the global minimum at an m-m gap: {cnt}")

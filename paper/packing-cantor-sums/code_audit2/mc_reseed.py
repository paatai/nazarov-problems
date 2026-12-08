"""Audit 2: Monte Carlo re-run with a different seed and 4e7 samples (same method as mc_baverage.py mc)."""
import math
from mc_baverage import mc, d
from enum2 import E_bracket
N = 40_000_000
for (a, b, radii) in [(0.1, 0.13, [1e-2, 1e-3]), (1 / 9, 1 / 3, [3.0 ** -4, 3.0 ** -6])]:
    s = d(a) + d(b)
    p = mc(a, b, radii, N=N, seed=20261208)
    for r, pr in zip(radii, p):
        lo, hi, _, _ = E_bracket(a, b, r)
        se = math.sqrt(pr * (1 - pr) / N) / r ** s
        print(f"MC2 ({a:.4g},{b:.4g}) r={r:.3e}: E_MC={pr / r ** s:.4f} +- {se:.4f}   enumeration [{lo:.4f},{hi:.4f}]", flush=True)

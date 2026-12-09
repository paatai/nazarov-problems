"""Paper auditor 2: quantiles (5,25,50,75,95%) in Hamming weight j of the L^6 mass binom(n,j) F0(j)^6 of the
candidate F0 (regenerated with code/exact_p6_check.regenerate, seed 11), to check the last column of Table 1.
Usage: python3 mass_quantiles_check.py"""
import sys, os, math
sys.dont_write_bytecode = True
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "code"))
import numpy as np
import mpmath as mp
from exact_p6_check import regenerate
for (n, d, mode) in [(100, 32, "W"), (200, 64, "W"), (400, 128, "W"), (400, 96, "P"), (800, 256, "W"), (800, 128, "P")]:
    fl, F0 = regenerate(n, d, 6.0, np.random.default_rng(11), mode)
    w = [mp.binomial(n, j) * mp.mpf(F0[j]) ** 6 for j in range(n + 1)]
    tot = sum(w); cum = mp.mpf(0); qs = {}
    for j in range(n + 1):
        cum += w[j]
        for lev in (0.05, 0.25, 0.5, 0.75, 0.95):
            if lev not in qs and cum >= lev * tot: qs[lev] = j
    near = sum(w[: n // 2 + 1]) / tot
    print(f"(n,d)=({n},{d}) {mode}: quantiles 5/25/50/75/95% = {[qs[l] for l in (0.05, 0.25, 0.5, 0.75, 0.95)]}, "
          f"mass fraction at j<=n/2 = {mp.nstr(near, 4)}", flush=True)

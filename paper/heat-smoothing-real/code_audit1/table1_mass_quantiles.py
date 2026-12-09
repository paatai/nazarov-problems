"""Paper audit 1: the last column of Table 1 (Hamming weights carrying the L^6 mass of F_0).

Regenerates F_0 exactly as exact_p6_check.exact_check does (fresh default_rng(11) per cell) and prints,
for the mass m_j = C(n,j) |F_0(j)|^6:
  - the 5/25/45/50/55/75/95 % quantiles of the total mass,
  - the fraction of the mass on weights j < n/2,
  - the 5/50/95 % quantiles of the mass restricted to j < n/2.
Run single-threaded:  OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 nice -n 10 python3 table1_mass_quantiles.py CODE_DIR
"""
import sys, json
from math import comb

CODE = sys.argv[1] if len(sys.argv) > 1 else "/tmp/audit1-work/code"
sys.path.insert(0, CODE)
import numpy as np
import mpmath as mp
from exact_p6_check import regenerate

CELLS = [(100, 32, "W", "5--12"), (200, 64, "W", "14--17"), (400, 128, "W", "33--37"), (800, 256, "W", "73--93"),
         (1600, 512, "W", "154--162"), (400, 96, "P", "53--69"), (800, 128, "P", "156--162")]


def quantiles(mass, levels):
    tot = mp.fsum(mass)
    out, cum, k = [], mp.mpf(0), 0
    for j, x in enumerate(mass):
        cum += x
        while k < len(levels) and cum >= levels[k] * tot:
            out.append(j)
            k += 1
    return out


for n, d, mode, printed in CELLS:
    _, F0 = regenerate(n, d, 6.0, np.random.default_rng(11), mode)
    mass = [comb(n, j) * mp.mpf(F0[j]) ** 6 for j in range(n + 1)]
    tot = mp.fsum(mass)
    low = [mass[j] for j in range(n + 1) if 2 * j < n]
    lev = [mp.mpf(x) / 100 for x in (5, 25, 45, 50, 55, 75, 95)]
    q = quantiles(mass, lev)
    print(json.dumps(dict(n=n, d=d, mode=mode, table1_printed=printed,
                          quantiles_total_5_25_45_50_55_75_95=q,
                          mass_fraction_below_n_over_2=mp.nstr(mp.fsum(low) / tot, 6),
                          quantiles_lower_half_5_50_95=quantiles(low, [mp.mpf(5) / 100, mp.mpf(1) / 2, mp.mpf(95) / 100]))),
          flush=True)

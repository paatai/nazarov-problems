"""Table 1, last column: quantiles of the L^6 mass C(n,j) F0(j)^6 of the certificate candidates.

F0 is regenerated exactly as exact_p6_check.py does (fresh default_rng(11) per cell).  For each cell print the share of the
mass on j < n/2, the 5%, 50%, 95% quantiles of the mass restricted to j < n/2 (smallest j whose cumulative share reaches
the level), and, for comparison, the 5%, 25%, 50% quantiles of the total mass.
"""
import sys, json, time
import numpy as np
import mpmath as mp
from exact_p6_check import regenerate

CELLS = [(100, 32, "W"), (200, 64, "W"), (400, 128, "W"), (800, 256, "W"), (1600, 512, "W"), (400, 96, "P"), (800, 128, "P")]


def quantiles(mass, levels):
    tot = mp.fsum(mass)
    out, cum, i = [], mp.mpf(0), 0
    for j, x in enumerate(mass):
        cum += x
        while i < len(levels) and cum >= levels[i] * tot:
            out.append(j)
            i += 1
    return out


for n, d, mode in CELLS:
    t0 = time.time()
    fl, F0 = regenerate(n, d, 6.0, np.random.default_rng(11), mode)
    mp.mp.dps = int(0.31 * n) + 40
    mass = [mp.binomial(n, j) * mp.mpf(F0[j]) ** 6 for j in range(n + 1)]
    low = [mass[j] for j in range(n + 1) if 2 * j < n]
    share = mp.fsum(low) / mp.fsum(mass)
    ql = quantiles(low, [0.05, 0.5, 0.95])
    qt = quantiles(mass, [0.05, 0.25, 0.5])
    print(json.dumps(dict(n=n, d=d, mode=mode, ratio_float=fl, low_share=round(float(share), 4),
                          low_q05_q50_q95=ql, low_median_over_n=round(ql[1] / n, 3), total_q05_q25_q50=qt,
                          secs=round(time.time() - t0, 1))), flush=True)

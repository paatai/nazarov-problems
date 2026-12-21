"""Hostile audit B: numerical check of hypothesis (H) of the paper (eq:H), P_N(alpha) >= rho^{z(N)}, N >= 1.

Exact fractional parts {d alpha} (256-bit integer alpha), float64 logs.  Prints min_{N<=Nmax} log P_N / z(N),
where it is attained, and the smallest values for N >= 2 (the margin above log P_1).  Evidence only.
Usage: python3 H_check.py [Nmax]   (default 10^6)
"""
import sys
import math
import numpy as np
from common import frac_alpha

if __name__ == "__main__":
    Nmax = int(sys.argv[1]) if len(sys.argv) > 1 else 10 ** 6
    fr = np.array([frac_alpha(d) for d in range(1, Nmax + 1)])
    logP = np.cumsum(np.log(np.abs(2.0 * np.sin(np.pi * fr))))      # logP[N-1] = log P_N
    fs = [1, 2]
    while fs[-1] <= Nmax:
        fs.append(fs[-1] + fs[-2])
    z = np.zeros(Nmax + 1, dtype=np.int64)                          # Zeckendorf length by z(n) = 1 + z(n - F)
    j = 0
    for n in range(1, Nmax + 1):
        while j + 1 < len(fs) and fs[j + 1] <= n:
            j += 1
        z[n] = 1 + z[n - fs[j]]
    ratio = logP / z[1:]
    k = int(np.argmin(ratio))
    print("Nmax = %d: min_N log P_N / z(N) = %.12f at N = %d; log P_1 = %.12f (P_1 = %.10f)"
          % (Nmax, ratio[k], k + 1, logP[0], math.exp(logP[0])))
    order = np.argsort(ratio[1:])[:5] + 2
    print("smallest values for N >= 2:", ", ".join("N=%d: %.6f (z=%d)" % (n, ratio[n - 1], z[n]) for n in order))
    print("min_N log P_N = %.6f at N = %d (Hauke Thm 2(ii): min is P_1)" % (logP.min(), int(np.argmin(logP)) + 1))

"""Confirmation round, version 3 revision 1: recompute, with more digits than code/equal_l1.txt
prints, the l1 norms and the mean of |Q[n+j,j]|^2 quoted in Section 8 ("between 0.0067 and
0.153"; factors "between 1.292 and 1.391"). Uses the functions of ../code/equal_kernel.py and
writes nothing there. Run: python3 confirm_v3r1_meanq.py > confirm_v3r1_meanq.txt
"""
import os
import sys

for _v in ("OMP_NUM_THREADS", "OPENBLAS_NUM_THREADS", "MKL_NUM_THREADS"):
    os.environ[_v] = "1"
sys.dont_write_bytecode = True
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "code"))
import numpy as np
import mpmath as mp
from equal_kernel import coeffs, tonp

l1max, means = {}, []
for L, dps, rs in [(1.24, 300, [0.6, 1.17, 1.5]), (3.0, 200, [1.5, 2.0])]:
    mp.mp.dps = dps
    for n in [32, 64]:
        for r in rs:
            Y = coeffs(n, n, r * n, L, fast=True)
            R = mp.cholesky(Y.H * Y).H
            Q = tonp(Y * R ** -1)
            l1 = np.abs(Q).sum(axis=0)
            diag = np.abs(np.array([Q[j, j] for j in range(n)]))
            l1max[(L, r, n)] = l1.max()
            means.append(np.mean(diag ** 2))
            print(f"L={L} n=m={n} D/n={r}  max l1={l1.max():.5f}  mean|Q[n+j,j]|^2={np.mean(diag ** 2):.6f}", flush=True)
fac = [l1max[(L, r, 64)] / l1max[(L, r, 32)] for (L, r, n) in l1max if n == 32]
print(f"factors n=32 -> 64: {', '.join(f'{x:.5f}' for x in fac)}; range [{min(fac):.5f}, {max(fac):.5f}]")
print(f"mean|Q[n+j,j]|^2 range [{min(means):.6f}, {max(means):.6f}]")

"""Curated by Paata Ivanisvili
Audit A2, check 7 (remark R1, Section 7): smallest eigenvalue of the Gram matrix (int_I e((l-m)t)dt) for n runs of L consecutive elements, same gap g between
consecutive runs.  g = 4/3: cosets 0,1/3,2/3,0,...;  g = 5/3: cosets 0,2/3,1/3,0,...;  g = 3/2: cosets 0,1/2,0,...;  '4/3,5/3': two cosets 0,1/3,0,1/3,...
The constant A of (7.1) is (smallest eigenvalue)^(-1/2)."""
import os; os.environ['OMP_NUM_THREADS'] = '1'
import numpy as np
from scipy.linalg import eigh
def mineig(gaps, n, L):
    s = 0.; lam = []
    for i in range(n): lam.append(s + np.arange(L)); s = lam[-1][-1] + gaps[i % len(gaps)]
    lam = np.concatenate(lam); return eigh(np.sinc(lam[:, None] - lam[None, :]), eigvals_only=True, subset_by_index=[0, 0])[0]
for name, gaps in (("4/3", [4 / 3]), ("4/3,5/3", [4 / 3, 5 / 3]), ("5/3", [5 / 3]), ("3/2", [3 / 2]), ("1.8", [1.8])):
    for n in (2, 4, 8, 16):
        print("gaps %-8s n=%2d runs:  " % (name, n) + "  ".join("L=%d: %.4f" % (L, mineig(gaps, n, L)) for L in (8, 16, 32, 64, 128) if n * L <= 1100), flush=True)

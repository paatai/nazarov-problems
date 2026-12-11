"""Paper audit 1 (v9), scratch check (evidence only).

For the configurations nu_n of Theorem 16.12(b) as built by code/k8_test.py, report the smallest ratio over
all gaps between two particles of weight 2^{-n} (kinds 0 and n), and separately over the gaps adjacent to the
atom r_n (kind n), which k8_test.py's "medium-min" (kinds 0,0 only) does not include.
Run from a directory containing copies of qmin.py, dg_test.py, dg_refine.py and k8_test.py from code/.
"""
import sys

import numpy as np

from dg_test import solve, ratios
from k8_test import config

if __name__ == "__main__":
    b = float(sys.argv[1])
    nmax = int(sys.argv[2])
    for n in range(2, nmax + 1):
        c, kind = config(n)
        q, cc, gn = solve(c, b)
        r = ratios(q, cc)
        nxt = np.roll(kind, -1)
        light = ((kind == 0) | (kind == n)) & ((nxt == 0) | (nxt == n))
        med = (kind == 0) & (nxt == 0)
        rn = light & ((kind == n) | (nxt == n))
        print(f"beta={b} n={n:2d} light-light-min={r[light].min():.4f} medium-min={r[med].min():.4f} "
              f"rn-adjacent={np.sort(r[rn]).round(4).tolist()} all-min={r.min():.4f}", flush=True)

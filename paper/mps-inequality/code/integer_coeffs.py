"""Coefficients minimising rho for the consecutive integers Lambda = {0, 1, ..., N-1}
(alternating SOCP of core.best_coeffs, started from a = 1 as in search.py and continuation.py).

usage: OMP_NUM_THREADS=1 python3 integer_coeffs.py 8 16 24 32 48 64 96 128
writes configs/int_N{N}.txt with columns lambda_j, Re a_j, Im a_j.
"""
import os
import sys

import numpy as np

from core import best_coeffs

if __name__ == "__main__":
    out = os.path.join(os.path.dirname(os.path.abspath(__file__)), "configs")
    for N in map(int, sys.argv[1:]):
        lam = np.arange(N, dtype=float)
        r, a = best_coeffs(lam, b0=np.ones(N))
        np.savetxt(os.path.join(out, f"int_N{N}.txt"), np.column_stack([lam, a.real, a.imag]), fmt="%.12f",
                   header=f"N={N} consecutive integers, SOCP ratio={r:.6f}\nlambda  Re(a)  Im(a)")
        print(f"N={N}: {r:.5f}", flush=True)

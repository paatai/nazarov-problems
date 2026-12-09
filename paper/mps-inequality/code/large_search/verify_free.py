"""Recompute Table 4: rho for the free optima N = 192, 256, 384, 512 (configs/free_N*.txt) and for the
consecutive integers {0,...,N-1} with optimised coefficients (configs/int_N*.txt, written by int_refs.py).

The decimal frequencies of the free optima are checked to be 1-separated exactly, and int_{-1/2}^{1/2}|f| is
recomputed by core.l1norm_graded (Gauss-Legendre on panels graded toward the local minima of |f|) with 10 and 20
nodes per panel. Each rho is attained by the stored configuration, so it is an upper bound for C_N(1) (resp. for the
minimum over a for {0,...,N-1}), and it is printed rounded UP in the fifth decimal. Ratios are rounded to nearest.

usage: OMP_NUM_THREADS=1 python3 -u verify_free.py > verify_free.txt
"""
import os
import sys
from decimal import ROUND_CEILING, Decimal

import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.dirname(HERE))
from core import breakpoints, l1norm_graded, mps_sum  # noqa: E402


def load(name):
    with open(name) as fh:
        lam_dec = [Decimal(s.split()[0]) for s in fh if s.strip() and not s.startswith("#")]
    d = np.loadtxt(name, ndmin=2)
    return lam_dec, d[:, 0], d[:, 1] + 1j * d[:, 2]


def rho_of(lam, a):
    bps = breakpoints(lam, a)
    v20 = l1norm_graded(lam, a, nodes=20, bps=bps)
    v10 = l1norm_graded(lam, a, nodes=10, bps=bps)
    W = mps_sum(a)
    rho, err = v20 / W, abs(v20 - v10) / W
    up = Decimal(repr(rho + max(err, 1e-12))).quantize(Decimal("0.00001"), rounding=ROUND_CEILING)
    return rho, err, up


if __name__ == "__main__":
    print("Table 4: free optima (all gaps in [1,4]) and integer references, recomputed from configs/")
    for N in (192, 256, 384, 512):
        lam_dec, lam, a = load(os.path.join(HERE, "configs", "free_N%d.txt" % N))
        gaps_dec = [y - x for x, y in zip(lam_dec, lam_dec[1:])]
        rho, err, up = rho_of(lam, a)
        g = np.diff(lam)
        ph = np.angle(a * np.exp(-1j * np.angle(a[np.argmax(np.abs(a))])))
        jmax = int(np.argmax(np.arange(1, N + 1) * np.abs(a))) + 1
        ilam, ilam_f, ia = load(os.path.join(HERE, "configs", "int_N%d.txt" % N))
        assert [int(x) for x in ilam] == list(range(N))
        irho, ierr, iup = rho_of(ilam_f, ia)
        print("N=%4d  free: min gap %s (>= 1: %s)  median gap %.4f  max gap %.4f  rho %.9f (err %.0e)  up %s  "
              "max |phase - phase of largest a| %.1e  argmax j|a_j| = %d (%.2f N)" %
              (N, min(gaps_dec), min(gaps_dec) >= 1, float(np.median(g)), g.max(), rho, err, up, np.abs(ph).max(),
               jmax, jmax / N), flush=True)
        print("        integers {0..N-1}: rho %.9f (err %.0e)  up %s   ratio free/int %.4f" %
              (irho, ierr, iup, rho / irho), flush=True)

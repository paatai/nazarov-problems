"""Paper auditor 2, confirmation round (revision 1): exact recomputation of Table 1's last column.
For each certified cell, F0 is regenerated with code/exact_p6_check.regenerate (fresh default_rng(11), as the certificate does),
converted exactly to integers A_j = F0(j) * 2^-e (dyadic, no rounding), and the L^6 mass binom(n,j) A_j^6 is summed in exact
integer arithmetic.  Printed: the share of the mass on j < n/2 (exact fraction, 5 digits), the 5%, 50%, 95% quantiles of the
mass restricted to j < n/2 (smallest j with 100*cum >= L*total_low, exact integer comparison), and median/n.
Usage: python3 table1_rev1_check.py"""
import sys, os, json, time
from math import comb
from fractions import Fraction
sys.dont_write_bytecode = True
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "code"))
import numpy as np
import mpmath as mp
from exact_p6_check import regenerate

CELLS = [(100, 32, "W"), (200, 64, "W"), (400, 128, "W"), (800, 256, "W"), (1600, 512, "W"), (400, 96, "P"), (800, 128, "P")]
for n, d, mode in CELLS:
    t0 = time.time()
    fl, F0 = regenerate(n, d, 6.0, np.random.default_rng(11), mode)
    me = []
    for x in F0:
        s, man, e, _ = x._mpf_
        me.append(((-1) ** s * int(man), int(e)))
    emin = min(e for m, e in me if m != 0)
    A = [m * 2 ** (e - emin) if m != 0 else 0 for m, e in me]
    with mp.workprec(max(abs(a).bit_length() for a in A) + 16):
        assert all(mp.ldexp(mp.mpf(A[j]), emin) == F0[j] for j in range(n + 1))
    mass = [comb(n, j) * A[j] ** 6 for j in range(n + 1)]
    low = [mass[j] for j in range(n + 1) if 2 * j < n]
    tot_low, tot = sum(low), sum(mass)
    q, cum, levels = [], 0, [5, 50, 95]
    for j, x in enumerate(low):
        cum += x
        while len(q) < 3 and 100 * cum >= levels[len(q)] * tot_low:
            q.append(j)
    share = Fraction(tot_low, tot)
    print(json.dumps(dict(n=n, d=d, mode=mode, low_share=f"{float(share):.5f}", low_q05_q50_q95=q,
                          median_over_n=round(q[1] / n, 4), secs=round(time.time() - t0, 1))), flush=True)

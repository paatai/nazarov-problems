"""Grid dependence of the table in Section 9(d).

D(b) = log|H_z(1)| - log|H_z(0)| for the principal solution of h_zbar = b nu_N chi h_z, computed with the
solver of beltrami_fft.py on the box [-8, 8)^2 with n^2 points, n in {1024, 2048, 4096}, for b in
{0.3, -0.3, 0.6, -0.6}.  The table in Section 9(d) uses n = 2048; this script reports how much each entry
changes on the coarser and on the finer grid.  Each line also gives the n = 2048 and n = 4096 values rounded as
in the table: to three decimals for N <= 16 and to two decimals for N = 32.
Evidence only; at most two threads.  The values of N are given on the command line (default 4 8 16 32);
the stored output comes from two runs, so that each stays below ten minutes:
    python3 beltrami_fft_grid.py 4 8   >  beltrami_fft_grid_output.txt
    python3 beltrami_fft_grid.py 16 32 >> beltrami_fft_grid_output.txt
"""
import sys
import time

import numpy as np

from beltrami_fft import Solver

GRIDS = (1024, 2048, 4096)
BS = (0.3, -0.3, 0.6, -0.6)


def main():
    t0 = time.time()
    Ns = [int(a) for a in sys.argv[1:]] or [4, 8, 16, 32]
    D = {}
    for N in Ns:
        for n in GRIDS:
            sol = Solver(N, 8.0, n)
            for b in BS:
                h1, h0, its = sol.hz(b)
                D[N, n, b] = (np.log(abs(h1)) - np.log(abs(h0)), its)
            del sol
    print(f"D(b) on [-8,8)^2 with n^2 points, N in {Ns}")
    worst_coarse = worst_fine = 0.0
    for N in Ns:
        for b in BS:
            d1, d2, d4 = (D[N, n, b][0] for n in GRIDS)
            worst_coarse = max(worst_coarse, abs(d1 - d2))
            worst_fine = max(worst_fine, abs(d4 - d2))
            dec = 3 if N <= 16 else 2
            print(f"N={N:2d} b={b:+.1f}: n=1024 {d1:+.5f}  n=2048 {d2:+.5f}  n=4096 {d4:+.5f}"
                  f"   |D_1024-D_2048| = {abs(d1 - d2):.1e}   |D_4096-D_2048| = {abs(d4 - d2):.1e}"
                  f"   {dec} decimals {d2:+.{dec}f} / {d4:+.{dec}f}   ({D[N, 4096, b][1]} iterations at n=4096)")
    print(f"max |D_1024-D_2048| = {worst_coarse:.1e},  max |D_4096-D_2048| = {worst_fine:.1e}")
    print(f"runtime {time.time() - t0:.1f} s")
    print()


if __name__ == "__main__":
    main()

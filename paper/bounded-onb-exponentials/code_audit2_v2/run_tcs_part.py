"""Paper audit 2 (version 2): rerun of code/two_cluster_semicircle.py within 2 cores and a 600 s timeout.
The worker gs_grid_max is imported unchanged from rerun/two_cluster_semicircle.py (a byte-identical copy of the
script in code/); only the job list is split into two parts.  Prints the line format of the original script and,
in addition, the full float midpoint, so that the third decimal of the paper's values can be checked.
Usage: python3 run_tcs_part.py A|B   (writes tcs_part_A.txt or tcs_part_B.txt next to this file)."""
import os, sys, time
from multiprocessing import Pool
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "rerun"))
import two_cluster_semicircle as tcs

PARTS = {"A": [(256, 3.0), (32, 3.0), (32, 4.0), (32, 6.0), (64, 3.0), (64, 4.0), (64, 6.0),
               (128, 3.0), (128, 4.0), (128, 6.0)],
         "B": [(256, 4.0), (256, 6.0)]}

if __name__ == "__main__":
    part = sys.argv[1]
    T0 = time.time()
    with Pool(2) as pool:
        res = pool.map(tcs.gs_grid_max, PARTS[part], chunksize=1)
    res.sort(key=lambda r: (r[0], r[1]))
    with open(os.path.join(HERE, f"tcs_part_{part}.txt"), "w") as out:
        def say(s=""):
            print(s, flush=True); out.write(s + "\n")
        say(f"part {part}: {tcs.PREC} bits, {tcs.NGRID} grid points of I (worker gs_grid_max of two_cluster_semicircle.py)")
        for n, q, (f, m, i), rad, dt in res:
            say(f"n = {n:4d}  D/n = {q:4.2f}:  max = {f:.4f}  (function {m:4d}, x = {i / (tcs.NGRID - 1):.5f})  "
                f"largest ball radius {rad:.1e}  {dt:7.1f} s   [midpoint {f!r}]")
        say(f"wall time {time.time() - T0:.1f} s with 2 worker processes")

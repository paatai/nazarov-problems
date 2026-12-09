"""Paper audit 1 (version 2): rerun a subset of the jobs of two_cluster_semicircle.py (copy in this directory),
unchanged numerics (1500 bits, 4801 grid points), printing the grid maximum with 7 decimals.
Usage: python3 run_two_cluster_subset.py NPROC n:q [n:q ...]   e.g. 1 32:3 32:4 64:3
Appends to two_cluster_subset_output.txt in this directory."""
import os, sys, time
from multiprocessing import Pool
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import two_cluster_semicircle as tc

if __name__ == "__main__":
    nproc = int(sys.argv[1])
    jobs = [(int(a.split(":")[0]), float(a.split(":")[1])) for a in sys.argv[2:]]
    T0 = time.time()
    with Pool(nproc) as pool:
        res = pool.map(tc.gs_grid_max, jobs, chunksize=1)
    here = os.path.dirname(os.path.abspath(__file__))
    with open(os.path.join(here, "two_cluster_subset_output.txt"), "a") as out:
        for n, q, (f, m, i), rad, dt in res:
            s = (f"n = {n:4d}  D/n = {q:4.2f}:  max = {f:.7f}  (function {m:4d}, x = {i / (tc.NGRID - 1):.5f})  "
                 f"largest ball radius {rad:.1e}  {dt:7.1f} s")
            print(s, flush=True); out.write(s + "\n")
        s = f"[jobs {sys.argv[2:]}: wall {time.time() - T0:.1f} s, {nproc} worker(s)]"
        print(s, flush=True); out.write(s + "\n")

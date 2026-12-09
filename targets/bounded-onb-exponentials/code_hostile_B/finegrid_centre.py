"""Hostile audit B: grid-resolution check of the central-sup diagnostic of constructor_B.md §4.2a (L = 1.1, D <= n),
which was taken on 241 points of I (121 in the central half).  Re-evaluates code_B/two_cluster_centre.diag on finer grids.
Usage: python3 finegrid_centre.py L prec n r1,r2,.. ngrid1,ngrid2,..   Appends to finegrid_centre.txt.  Evidence only."""
import os, sys, time
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "code_B"))
from two_cluster_centre import diag

L = float(sys.argv[1]); prec = int(sys.argv[2]); n = int(sys.argv[3])
rs = [float(s) for s in sys.argv[4].split(",")]
grids = [int(s) for s in sys.argv[5].split(",")]
out = open(os.path.join(HERE, "finegrid_centre.txt"), "a")
def say(s=""):
    print(s, flush=True); out.write(s + "\n"); out.flush()
for r in rs:
    for ng in grids:
        t0 = time.time()
        c_all, c_2, rho, rad = diag(n, r*n, L, prec, ng)
        say(f"L={L:g} prec={prec} n={n:4d} D/n={r:4.2f} ngrid={ng:5d}: centre = {c_all:.4f}  centre2 = {c_2:.4f}  "
            f"rho = {rho:.4f}  rad={rad:.1e}  {time.time()-t0:6.1f}s")
out.close()

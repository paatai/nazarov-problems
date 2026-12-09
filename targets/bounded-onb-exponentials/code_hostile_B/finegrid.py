"""Hostile audit B: grid-resolution check of the two-cluster Gram-Schmidt suprema of constructor_B.md §4.2 (Table A),
which were taken over 161 (mpmath) or 241 (flint) points of I although the functions contain e^{iDx} with D up to 6n
(period 2*pi/D ~ 0.004 at n = 256, D = 6n, i.e. about one grid step).  Re-evaluates the same GS bases
(code_B/two_cluster_flint.gs_values, ball arithmetic) on finer grids.
Usage: python3 finegrid.py L prec n r1,r2,.. ngrid1,ngrid2,..   Appends to finegrid.txt.  Evidence only."""
import os, sys, time
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "code_B"))
from two_cluster_flint import gs_values

L = float(sys.argv[1]); prec = int(sys.argv[2]); n = int(sys.argv[3])
rs = [float(s) for s in sys.argv[4].split(",")]
grids = [int(s) for s in sys.argv[5].split(",")]
out = open(os.path.join(HERE, "finegrid.txt"), "a")
def say(s=""):
    print(s, flush=True); out.write(s + "\n"); out.flush()
for r in rs:
    for ng in grids:
        t0 = time.time()
        fl, rad = gs_values(n, r*n, L, prec, ng)
        N = 2*n
        sup = max(max(row) for row in fl)
        m_arg = max(range(N), key=lambda m: max(fl[m]))
        i_arg = max(range(ng), key=lambda i: fl[m_arg][i])
        say(f"L={L:g} prec={prec} n={n:4d} D/n={r:4.2f} ngrid={ng:5d}: sup GS = {sup:.4f} (function {m_arg}, x = {i_arg/(ng-1):.5f})"
            f"  rad={rad:.1e}  {time.time()-t0:6.1f}s")
out.close()

"""Run tau (exact fractional partition LP, lattice squares inside V touching dV) on two-hole sets.
Usage: python3 run_twohole.py L g h [crossover:0/1] [threads]
Output: one JSON line on stdout (appended by the caller to twohole_runs.jsonl)."""
import sys, json, time
import numpy as np
import fpl_diff_lp as F

L, g, h = int(sys.argv[1]), int(sys.argv[2]), int(sys.argv[3])
cross = bool(int(sys.argv[4])) if len(sys.argv) > 4 else False
thr = int(sys.argv[5]) if len(sys.argv) > 5 else 1
V = F.two_holes(L, g, h)
t0 = time.time()
a, b, s = F.inside_touching_squares(V)
A, cost, lo, hi = F.build_lp(V, a, b, s)
m = A.shape[0]
res = F.solve_highs(A, cost, lo, hi, np.zeros(m), np.zeros(m), solver="ipm", threads=thr, crossover=cross,
                    time_limit=5400)
area = int(V.sum())
out = dict(L=L, g=g, h=h, area=area, n_squares=int(len(a)), status=res["status"], tau=res["obj"] / area,
           excess=res["obj"] / area - 1, excess_cells=res["obj"] - area, crossover=cross,
           sec=round(time.time() - t0, 1))
if cross:
    out["verify"] = F.verify_partition(V, a, b, s, res["x"][:len(a)])
np.save(f"/tmp/consB_dual_L{L}_g{g}_h{h}.npy", res["col_dual"][len(a):].reshape(V.shape))
print(json.dumps(out), flush=True)

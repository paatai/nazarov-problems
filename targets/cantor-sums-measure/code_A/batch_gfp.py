"""Run the uniform-cell search (gfp2.run) on a list of pairs and record how the family evolves.

Parameters as for the certificate: rho in [3/4, 3/2], N = 2000 cells, eta = 1e-6, margin 1e-12, delta0 = 0.01,
moves (1,1),(2,2),(2,3),(3,4),(4,5).  One JSON line per pair: sweeps until convergence or until the family is empty,
number of non-empty cells at the end, and the mean total length after each sweep.
usage: python batch_gfp.py > gfp_runs.txt
"""
import json
import math
from fractions import Fraction
import gfp2

PAIRS = ["1413/5000 751/2000", "283/1000 3/8", "1/4 1/3", "3/10 9/25", "7/25 37/100", "27/100 19/50",
         "13/50 19/50", "1/4 19/50", "1/4 9/25", "7/20 2/5"]
MOVES = [(1, 1), (2, 2), (2, 3), (3, 4), (4, 5)]
for p in PAIRS:
    a_s, b_s = p.split()
    a, b = float(Fraction(a_s)), float(Fraction(b_s))
    edges, F, hist = gfp2.run(a, b, 0.75, 1.5, 2000, 1e-6, 300, MOVES, margin=1e-12, verbose=False, delta0=0.01)
    nonempty = sum(1 for s, e in F if len(s))
    rec = {"a": a_s, "b": b_s, "tau_prod": round(a / (1 - 2 * a) * b / (1 - 2 * b), 5),
           "dim_sum": round(math.log(2) / math.log(1 / a) + math.log(2) / math.log(1 / b), 5),
           "log_ratio": round(math.log(b) / math.log(a), 6), "sweeps": len(hist),
           "converged": bool(hist and hist[-1]["changed"] == 0), "nonempty_cells": nonempty,
           "mean_total_by_sweep": [round(h["mean_total"], 4) for h in hist]}
    print(json.dumps(rec), flush=True)

"""Run the uniform-cell search (gfp2.run) and export the family as a JSON certificate.

usage: python make_cert.py a_exact b_exact lo hi N eta iters moves margin delta0 out.json
  e.g. python make_cert.py 1413/5000 751/2000 3/4 3/2 2000 1e-6 300 "1,1;2,2;2,3;3,4;4,5" 1e-12 0.01 cert.json
"""
import sys
import json
from fractions import Fraction
import numpy as np
import gfp2

a_s, b_s, lo_s, hi_s = sys.argv[1:5]
N = int(sys.argv[5]); eta = float(sys.argv[6]); iters = int(sys.argv[7])
moves = [tuple(int(z) for z in p.split(",")) for p in sys.argv[8].split(";")]
margin = float(sys.argv[9]); delta0 = float(sys.argv[10]); out = sys.argv[11]
a, b = float(Fraction(a_s)), float(Fraction(b_s))
lo, hi = float(Fraction(lo_s)), float(Fraction(hi_s))
edges, F, hist = gfp2.run(a, b, lo, hi, N, eta, iters, moves, margin=margin, verbose=False, delta0=delta0)
bad = gfp2.check(a, b, lo, hi, N, moves, F, 1e-13)
cert = {"a": a_s, "b": b_s, "rho_range": [lo_s, hi_s], "moves": moves,
        "search": {"eta": eta, "margin": margin, "delta0": delta0, "iterations": len(hist),
                   "converged": bool(hist and hist[-1]["changed"] == 0), "float_check_failures": bad},
        "edges": [float(x) for x in edges],
        "cells": [[[float(s), float(e)] for s, e in zip(*Fi)] for Fi in F]}
json.dump(cert, open(out, "w"))
tot = [float((e - s).sum()) for s, e in F]
print(json.dumps({"cells": N, "nonempty": sum(1 for s, e in F if len(s)), "iterations": len(hist),
                  "converged": cert["search"]["converged"], "float_check_failures": bad,
                  "min_total": min(tot), "max_ncomp": max(len(s) for s, e in F)}))

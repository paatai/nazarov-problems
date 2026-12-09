"""Summarize make_cert.py + verify_cert.py batch logs (lines "a b {make_cert json} | "cells_failing_V": k,").

usage: python summarize_batch.py log1 [log2 ...] > batch_certs.txt
"""
import sys
import json
import math
from fractions import Fraction

print("# make_cert.py (search) + verify_cert.py (exact check); rho in [3/4,3/2], 2000 cells, moves (1,1),(2,2),(2,3),(3,4),(4,5),")
print("# eta 1e-6, margin 1e-12, delta0 0.01.  certified = every cell non-empty, search converged, 0 exact failures.")
print("# %-12s %-12s %9s %9s %10s %7s %9s  %s" % ("a", "b", "tau*tau'", "d_a+d_b", "logb/loga", "sweeps", "nonempty", "result"))
for path in sys.argv[1:]:
    for line in open(path):
        line = line.strip()
        if not line:
            continue
        head, rest = line.split(" {", 1)
        a_s, b_s = head.split()
        mk = json.loads("{" + rest.split(" | ")[0])
        fails = int(rest.split('"cells_failing_V":')[1].strip().rstrip(","))
        a, b = float(Fraction(a_s)), float(Fraction(b_s))
        ok = mk["nonempty"] == mk["cells"] and mk["converged"] and fails == 0
        print("  %-12s %-12s %9.5f %9.5f %10.6f %7d %9d  %s" % (
            a_s, b_s, a / (1 - 2 * a) * b / (1 - 2 * b), math.log(2) / math.log(1 / a) + math.log(2) / math.log(1 / b),
            math.log(b) / math.log(a), mk["iterations"], mk["nonempty"],
            "CERTIFIED (exact check: 0 failures)" if ok else "failed (family collapsed)"))

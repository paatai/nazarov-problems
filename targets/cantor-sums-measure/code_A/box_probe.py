"""Robustness probe (floating point, evidence only): does a certified family F still satisfy (V) when (a, b) is perturbed?

Loads a JSON certificate, perturbs (a, b) to the corners of boxes [a - d, a + d] x [b - d, b + d], and runs gfp2.check
(float version of (V), slack 1e-13) with the same cells and the same F.
usage: python box_probe.py cert.json [d1,d2,...] > box_probe.txt
"""
import sys
import json
from fractions import Fraction
import numpy as np
import gfp2

C = json.load(open(sys.argv[1]))
a0, b0 = float(Fraction(C["a"])), float(Fraction(C["b"]))
lo, hi = float(Fraction(C["rho_range"][0])), float(Fraction(C["rho_range"][1]))
N = len(C["edges"]) - 1
moves = [tuple(m) for m in C["moves"]]
F = [(np.array([s for s, e in cell]), np.array([e for s, e in cell])) for cell in C["cells"]]
print("# certificate %s, a=%s b=%s; cells failing (V) in floats (slack 1e-13) when (a,b) is moved by (da,db)" % (sys.argv[1], C["a"], C["b"]))
for d in [float(x) for x in (sys.argv[2].split(",") if len(sys.argv) > 2 else ["0", "1e-6", "1e-5", "1e-4"])]:
    for sa, sb in ([(0, 0)] if d == 0 else [(1, 1), (1, -1), (-1, 1), (-1, -1)]):
        bad = gfp2.check(a0 + sa * d, b0 + sb * d, lo, hi, N, moves, F, 1e-13)
        print("da=%+.0e db=%+.0e  failing cells: %d of %d" % (sa * d, sb * d, bad, N), flush=True)

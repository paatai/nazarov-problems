"""Paper audit 1: compare every entry of Table 1 in ../main.tex with the unrounded values of ../code/example_o.py.

Single-threaded (numpy FFT), about 10 s.  Usage: python3 table_check.py
"""
import os
import sys
import math
import re

os.environ.setdefault("OMP_NUM_THREADS", "1")
os.environ.setdefault("OPENBLAS_NUM_THREADS", "1")
sys.dont_write_bytecode = True  # do not create __pycache__ in ../code
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "code"))
import example_o as e  # noqa: E402

tex = open(os.path.join(HERE, "..", "main.tex")).read()
rows = {}
for line in tex.splitlines():
    m = re.match(r"^(16|32|64|128|256|384) & (.*)\\\\$", line.strip())
    if m:
        rows[int(m.group(1))] = [float(x) for x in m.group(2).split("&")]

names = ["L(sq)", "L(W_O)", "L(lin)", "H(sq)", "H(W_O)", "H(lin)", "ln^2N", "ratio"]
bad = []
for N in [16, 32, 64, 128, 256, 384]:
    f = 8 if N <= 128 else 4
    sq, fl, li = e.lattice_mask(N, None), e.lattice_mask(N, e.g_flat), e.lattice_mask(N, e.g_lin)
    vals = [e.norm2d(sq, f), e.norm2d(fl, f), e.norm2d(li, f),
            e.fibre_sum(sq), e.fibre_sum(fl), e.fibre_sum(li), math.log(N) ** 2]
    vals.append(vals[1] / vals[6])
    for nm, v, t in zip(names, vals, rows[N]):
        ok = abs(round(v, 2) - t) < 1e-9
        print(f"N={N:4d} {nm:7s} exact={v:.6f} rounded={round(v, 2):.2f} table={t:.2f} {'OK' if ok else 'MISMATCH'}")
        if not ok:
            bad.append((N, nm, round(v, 6), t))
print("mismatches:", bad)

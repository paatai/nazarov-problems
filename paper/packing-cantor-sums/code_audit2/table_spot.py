"""Audit 2: spot checks of Table 1 (brackets for E(r) = r^{-s} P(|A+B| <= r)) with enum2.py."""
import math
import sys
import time
from enum2 import E_bracket

cases = [
    ((0.1, 0.13), [10.0 ** -n for n in (1, 2, 5, 9, 10)]),
    ((0.05, 0.07), [0.05 ** n for n in (1, 4, 8)]),
    ((0.1, 0.2), [10.0 ** -n for n in (1, 4, 8)]),
    ((0.15, 0.2), [0.15 ** n for n in (1, 6, 10)]),
    ((0.15, 0.27), [0.15 ** n for n in (1, 8)]),
    ((0.01, 0.1), [10.0 ** -n for n in (1, 4, 9)]),
    ((1 / 9, 1 / 3), [3.0 ** -n for n in (1, 6, 12)]),
    ((0.2, 2 ** (-1 / (1 - math.log(2) / math.log(5)))), [5.0 ** -n for n in (1, 5, 9)]),
]
only = sys.argv[1:] and float(sys.argv[1])
for (a, b), rs in cases:
    if only and abs(a - only) > 1e-12:
        continue
    for r in rs:
        t = time.time()
        lo, hi, tau, n = E_bracket(a, b, r)
        print(f"(a,b)=({a:.6g},{b:.10g}) r={r:.4e}: E in [{lo:.4f},{hi:.4f}]  tau/r={tau/r:.1e} states={n} ({time.time()-t:.1f}s)", flush=True)

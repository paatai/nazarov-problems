"""Killer attempt from the literature (evidence only): the second counterexample of a 2019 note on the sharpness
of a two-weight square function estimate (arXiv 1711.07114, Section 5.2).  For p > 2, r in (1/p, 1/2), alpha = 2r - 1:
  domain weight (our w)  = x^{1/(p-1)},   target weight (our v) = 1 / (x (1 - log2 x)^{1-alpha})   on [0,1).
There the joint A_p holds and the two-weight square function is unbounded, so the uniform Haar multiplier estimate fails.
We discretize at depth n with exact leaf averages and watch which (b_p) constants grow with n.
Usage: python3 kak_check.py p r
"""
import sys
import numpy as np
from ev import evaluate

p = float(sys.argv[1]) if len(sys.argv) > 1 else 3.0
r = float(sys.argv[2]) if len(sys.argv) > 2 else 0.4
alpha = 2 * r - 1
s = 1 / (p - 1)
for n in (8, 10, 12, 14, 16, 18):
    x = np.arange(2 ** n + 1) * 2.0 ** (-n)
    h = 2.0 ** (-n)
    w = (x[1:] ** (s + 1) - x[:-1] ** (s + 1)) / ((s + 1) * h)
    u = np.empty_like(x)
    u[0] = np.inf
    u[1:] = 1 - np.log2(x[1:])
    ua = np.where(np.isinf(u), 0.0, u ** alpha)
    v = (np.log(2) / alpha) * (ua[:-1] - ua[1:]) / h
    res = evaluate(v, w, p)
    print(f"p={p} r={r} n={n:2d}  B1={res['B1']:.4g} B2={res['B2']:.4g} B3={res['B3']:.4g} B4={res['B4']:.4g} "
          f"B5={res['B5']:.4g} MS={res['MS']:.4g} LT={res['LT']:.4g} MT={res['MT']:.4g}", flush=True)

"""Auditor 2: locate the RuntimeWarning of a2_fold_general_a.py (np.sqrt of a negative number).
Main solves (slope_scale=1) are run with invalid operations raising; the control
(slope_scale=1.5) is checked for NaNs in the profile and in P(s).
Usage: python3 a2_fold_nan_check.py > a2_fold_nan_check.txt"""
import math
import os
import numpy as np

_src = open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "a2_fold_general_a.py")).read()
_ns = {}
exec(_src.split("\nfor a, eta in cases:")[0], _ns)
solve, perimeter_1d = _ns["solve"], _ns["perimeter_1d"]

CASES = [(0.25, 0.01), (0.5, 0.01), (0.75, 0.01), (0.9, 0.005), (0.5, 0.05)]
ss = np.linspace(0.0025, 1.0, 400)

for a, eta in CASES:
    with np.errstate(invalid="raise"):
        edges, X, Redge, diff, it = solve(a, eta, 40, 400)
    print(f"a={a}, eta={eta}: main solve without invalid operations, diff={diff:.1e}, "
          f"NaN in profile: {int(np.isnan(X).sum())}")
    with np.errstate(invalid="ignore"):
        e3, X3, R3, d3, it3 = solve(a, eta, 40, 400, slope_scale=1.5)
        P3 = np.array([perimeter_1d(s, e3, X3, R3, a) for s in ss])
    print(f"   control: NaN cells in profile {int(np.isnan(X3).sum())}/{X3.size}, "
          f"NaN values of P(s) {int(np.isnan(P3).sum())}/{ss.size}, "
          f"nanmax |P(s)-2pi| = {np.nanmax(np.abs(P3 - 2 * math.pi)):.3e}")

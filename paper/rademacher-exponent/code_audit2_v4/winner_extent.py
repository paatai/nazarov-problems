"""Auditor 2 (v4): same replay as winner_structure.py; for mu = 2^-9 and 2^-10 print every run of the sections on
X_+ and X_- and their circular distance from 1/2 and 0 (cells of 1/512).
Run:  OMP_NUM_THREADS=1 nice -n 10 python3 winner_extent.py > winner_extent.txt
"""
import numpy as np
import winner_structure as ws
from winner_structure2 import runs

state = {"e": 1}


def describe3(E, a, xi):
    state["e"] += 1
    R = E.shape[1]
    rows = {}
    for w in range(E.shape[0]):
        rows.setdefault(tuple(np.nonzero(E[w])[0]), []).append(w)
    for key, wl in sorted(rows.items(), key=lambda t: -len(t[0])):
        if not key:
            continue
        X = xi[wl]
        sgn = int((X[:, 1] * X[:, 0])[0])
        centre = 256 if sgn == 1 else 0
        dist = [min((c - centre) % R, (centre - c) % R) for c in key]
        print(f"   e={state['e']}: {len(wl)} patterns with xi_1 = {sgn:+d} xi_0: {len(key)} cells, runs {runs(list(key), R)}, "
              f"max distance from {centre} = {max(dist)} cells")


ws.describe = describe3
ws.EMAX = 10
ws.main()

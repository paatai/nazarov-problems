"""Supplement to clifford_s3.py (evidence only): the same perturbation test for
g_* = Q_{1/2} Q_2 |x|^(n-4), whose middle nodal domain on S^3 is deeper than that of
f_* = Q_1 Q_4 |x|^(n-4) (normalised extremum -0.125 against -0.056), plus smaller
perturbations of f_*.
Usage: python3 clifford_s3_deeper.py OUTFILE
"""
import json
import sys
import numpy as np
from clifford_s3 import fstar, perturbation_run


def gstar(n, X):
    Q = lambda c: X[:, 0] ** 2 + X[:, 1] ** 2 - c * (X[:, 2] ** 2 + X[:, 3] ** 2)
    return Q(0.5) * Q(2.0) * (X ** 2).sum(1) ** ((n - 4) // 2)


def middle_extremum(c1, c2):
    s = np.linspace(0, 1, 200001)
    f = ((1 + c1) * s - c1) * ((1 + c2) * s - c2)
    mid = (s > c1 / (1 + c1)) & (s < c2 / (1 + c2))
    return float(f[mid].min() / np.abs(f).max())


rng = np.random.default_rng(37)
out = {'normalised_middle_extremum': {'Q1Q4': middle_extremum(1.0, 4.0), 'Q(1/2)Q2': middle_extremum(0.5, 2.0)}}
print(json.dumps(out), flush=True)
res = []
for name, base, epss in (('Q(1/2)Q2', gstar, (0.0, 0.02, 0.05, 0.1, 0.2)), ('Q1Q4', fstar, (0.005, 0.01))):
    for n in (4, 6):
        for eps in epss:
            r = perturbation_run(rng, n, eps, 20 if eps > 0 else 3, base)
            r['example'] = name
            res.append(r)
            print(json.dumps(r), flush=True)
out['perturbations'] = res
with open(sys.argv[1], 'w') as fh:
    json.dump(out, fh, indent=1)

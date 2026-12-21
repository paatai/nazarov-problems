"""Finite-box extrapolation of the BF Monte Carlo (evidence only).

Fits Var/area = a - b/L (weights 1/s.e.^2) to the step-0.1 runs, reports 8*pi*a, and
the step-0.05/step-0.1 ratios at equal sides as a measure of the grid bias.
Usage: python3 fit_bf.py OUTFILE
"""
import json
import sys
import numpy as np


def load(*names):
    rows = []
    for f in names:
        try:
            rows += json.load(open(f))
        except FileNotFoundError:
            pass
    return sorted(rows, key=lambda r: r['side'])


def fit(rows, minside):
    rr = [r for r in rows if r['side'] >= minside]
    L = np.array([r['side'] for r in rr])
    v = np.array([r['var_per_area'] for r in rr])
    w = 1 / np.array([r['se_var_per_area'] for r in rr]) ** 2
    A = np.stack([np.ones_like(L), -1 / L], 1)
    M = A.T @ (A * w[:, None])
    coef = np.linalg.solve(M, A.T @ (w * v))
    cov = np.linalg.inv(M)
    chi2 = float((w * (v - A @ coef) ** 2).sum())
    return {'min_side': minside, 'sides': L.tolist(), 'a': coef[0], 'se_a': float(np.sqrt(cov[0, 0])), 'b': coef[1],
            'chi2': chi2, 'dof': len(L) - 2, 'eight_pi_a': 8 * np.pi * coef[0], 'se_eight_pi_a': 8 * np.pi * float(np.sqrt(cov[0, 0]))}


coarse = load('bf_variance_step0.1_a.json', 'bf_variance_step0.1_b.json')
fine = load('bf_variance_step0.05.json', 'bf_variance_step0.05_b.json')
out = {'fits_step0.1': [fit(coarse, s) for s in (16, 32, 48)], 'grid_ratios': []}
for rf in fine:
    rc = [r for r in coarse if r['side'] == rf['side']]
    if rc:
        rc = rc[0]
        ratio = rf['var_per_area'] / rc['var_per_area']
        se = ratio * np.hypot(rf['se_var_per_area'] / rf['var_per_area'], rc['se_var_per_area'] / rc['var_per_area'])
        out['grid_ratios'].append({'side': rf['side'], 'var_step0.05': rf['var_per_area'], 'var_step0.1': rc['var_per_area'],
                                   'ratio': ratio, 'se_ratio': se,
                                   'mean_ratio': rf['mean_per_area'] / rc['mean_per_area']})
for k, v in out.items():
    for e in v:
        print(k, json.dumps(e))
with open(sys.argv[1], 'w') as fh:
    json.dump(out, fh, indent=1, default=float)

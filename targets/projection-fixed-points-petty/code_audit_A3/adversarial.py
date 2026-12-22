# Curated by Paata Ivanisvili
"""Hostile audit A3. Search for perturbations of L = C1+C2 (R^4) with r = F(Pi^2 K)/(c F(K)) as small as possible (a solution has r = 1).
Parameters: tilts of all generators (each generator split into two) and the position of one additional vector, at size eta = 1e-3."""
import sys
import numpy as np
from scipy.optimize import minimize
from exact_r4 import Sum, polygon
from nonlinear import ratio

rng = np.random.default_rng(5); eta = 1e-3
CASES = (('regular 3 lines + parallelogram', 3, 2, 0, False), ('irregular 3 lines + parallelogram', 3, 2, 1, False), ('regular 3+3 lines', 3, 3, 0, False), ('irregular 3+3 lines', 3, 3, 1, False), ('two parallelograms', 2, 2, 0, False))
if len(sys.argv) > 1: CASES = [c for c in CASES if sys.argv[1] in c[0]]
for name, k1, k2, irr, dup in CASES:
    L = Sum([polygon(k1, irr), polygon(k2, irr)]); n = len(L.A); off = np.zeros((n, 4), bool); off[:k1, 2:] = True; off[k1:, :2] = True; nt = off.sum()
    for kind in ('tilts', 'extra vector', 'both'):
        if kind == 'tilts' and k1 == k2 == 2: continue   # four independent generators: every tilt is a linear map, F(K) = 0
        def K(x):
            A = L.A.copy(); i = 0
            if kind != 'extra vector': A[off] += eta*x[:nt]; i = nt
            if kind != 'tilts': A = np.vstack([A, eta*x[i:i+4]])
            return A
        dim = (nt if kind != 'extra vector' else 0)+(4 if kind != 'tilts' else 0); best = 9
        f = lambda x: ratio(L, K(x/np.abs(x).max()))[0]
        S = sorted((rng.normal(size=dim)*np.exp(rng.normal(0, 1, dim)) for _ in range(30)), key=f)[:2]
        for x0 in S:
            r = minimize(f, x0, method='Nelder-Mead', options=dict(maxfev=350, adaptive=True)); best = min(best, r.fun)
        print('%-36s %-13s smallest r found %.4f' % (name, kind, best)); sys.stdout.flush()

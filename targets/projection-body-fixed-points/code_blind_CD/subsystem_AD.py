"""Does the subsystem {A_i, D_i} (atoms + diffuse support, no line equations) have positive solutions?
Scale-invariant residuals: each equation P = sum_t c_t m_t(x) is divided by sum_t |c_t m_t(x)|.
Search in log-coordinates (positivity automatic), then report the point and the full 12-equation residuals.
"""
import sys
import numpy as np
from scipy.optimize import least_squares
import sympy as sp
from system import *

eqs = cleared_original()
gens = ALLVARS_ORIG
which = sys.argv[1].split(',') if len(sys.argv) > 1 else ['A1', 'A2', 'A3', 'D1', 'D2', 'D3']


def termwise(expr):
    P = sp.Poly(expr, *gens)
    mons = np.array(P.monoms(), dtype=float)
    cfs = np.array([float(cf) for cf in P.coeffs()])
    return mons, cfs


T = {n: termwise(eqs[n]) for n in eqs}


def rel(n, lx):
    mons, cfs = T[n]
    t = cfs * np.exp(mons @ lx)
    return t.sum() / np.abs(t).sum()


def resid(lx):
    return np.array([rel(n, lx) for n in which])


rng = np.random.default_rng(7)
best = None
for trial in range(300):
    lx0 = rng.normal(0, 1.0, size=len(gens))
    res = least_squares(resid, lx0, method='trf', max_nfev=3000, xtol=1e-14, ftol=1e-14, gtol=1e-14,
                        bounds=(-12 * np.ones(len(gens)), 12 * np.ones(len(gens))))
    r = np.abs(resid(res.x)).max()
    if best is None or r < best[0]:
        best = (r, res.x)
r, lx = best
print('subsystem', which, ': best max relative residual', r)
print('point:', {str(g): float(f'{v:.6g}') for g, v in zip(gens, np.exp(lx))})
print('relative residuals of all 12 equations:', {n: float(f'{rel(n, lx):.3g}') for n in eqs})

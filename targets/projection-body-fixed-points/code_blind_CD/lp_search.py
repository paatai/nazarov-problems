"""LP search for a certificate  sum_r lambda_r P_r = Q,  Q with nonnegative coefficients, Q != 0.

Usage: python3 lp_search.py FORM DEG [SYM]
  FORM = 'kappa' (15 equations in c,a,w,z,d,k) or 'orig' (12 cleared equations in c,a,w,z,d)
  DEG  = degree of the multipliers (same for all equations), or 'D1,D2,...' per equation.
Floating point LP (HiGHS); a solution is only a candidate, to be rationalized and verified exactly.
"""
import sys
import itertools
import time
import numpy as np
import scipy.sparse as sps
from scipy.optimize import linprog
import sympy as sp
from system import *


def monomials(nvars, deg):
    out = []
    for dtot in range(deg + 1):
        for comb in itertools.combinations_with_replacement(range(nvars), dtot):
            e = [0] * nvars
            for v in comb:
                e[v] += 1
            out.append(tuple(e))
    return out


def poly_dict(expr, gens):
    P = sp.Poly(expr, *gens)
    return {m: float(cf) for m, cf in zip(P.monoms(), P.coeffs())}, {m: sp.Rational(cf) for m, cf in zip(P.monoms(), P.coeffs())}


def build(form, degs):
    if form == 'kappa':
        eqs = kappa_form()
        gens = ALLVARS_K
    else:
        eqs = cleared_original()
        gens = ALLVARS_ORIG
    names = list(eqs)
    if isinstance(degs, int):
        degs = [degs] * len(names)
    nv = len(gens)
    pd = [poly_dict(eqs[n], gens)[0] for n in names]
    cols = []   # (eq index, multiplier monomial)
    for r, n in enumerate(names):
        for m in monomials(nv, degs[r]):
            cols.append((r, m))
    rowidx = {}
    I, J, V = [], [], []
    for col, (r, m) in enumerate(cols):
        for mon, cf in pd[r].items():
            prod = tuple(x + y for x, y in zip(m, mon))
            row = rowidx.setdefault(prod, len(rowidx))
            I.append(row)
            J.append(col)
            V.append(cf)
    M = sps.csr_matrix((V, (I, J)), shape=(len(rowidx), len(cols)))
    return names, gens, cols, rowidx, M, eqs


def solve(form, degs, l1=True):
    t0 = time.time()
    names, gens, cols, rowidx, M, eqs = build(form, degs)
    nr, nc = M.shape
    print(f'form={form} degs={degs}: {nc} multiplier coefficients, {nr} monomials in Q; build {time.time()-t0:.1f}s', flush=True)
    # variables: lambda = lp - lm (lp, lm >= 0) if l1 else free lambda
    # constraints: M lambda >= 0  ->  -M lambda <= 0 ; sum over rows of M lambda == 1
    ones = np.asarray(M.sum(axis=0)).ravel()
    if l1:
        A_ub = sps.hstack([-M, M]).tocsr()
        A_eq = np.concatenate([ones, -ones])[None, :]
        cost = np.ones(2 * nc)
        bounds = [(0, None)] * (2 * nc)
    else:
        A_ub = -M
        A_eq = ones[None, :]
        cost = np.zeros(nc)
        bounds = [(None, None)] * nc
    res = linprog(cost, A_ub=A_ub, b_ub=np.zeros(nr), A_eq=A_eq, b_eq=[1.0], bounds=bounds, method='highs',
                  options={'presolve': True, 'time_limit': 3000})
    print('status:', res.status, res.message, f'time {time.time()-t0:.1f}s', flush=True)
    if res.status != 0:
        return None
    x = res.x
    lam = x[:nc] - x[nc:] if l1 else x
    return names, gens, cols, rowidx, M, eqs, lam


if __name__ == '__main__':
    form = sys.argv[1]
    dg = sys.argv[2]
    degs = int(dg) if ',' not in dg else [int(t) for t in dg.split(',')]
    out = solve(form, degs)
    if out is not None:
        names, gens, cols, rowidx, M, eqs, lam = out
        nz = [(names[r], m, v) for (r, m), v in zip(cols, lam) if abs(v) > 1e-9]
        print('nonzero multiplier coefficients:', len(nz))
        for n_, m, v in nz[:200]:
            mon = '*'.join(f'{g}^{e}' if e > 1 else f'{g}' for g, e in zip(gens, m) if e) or '1'
            print(f'  {n_}: {v:+.6g} * {mon}')
        np.save('/tmp/lam_%s_%s.npy' % (form, dg.replace(',', '_')), lam)

"""Diagnostics for the slice LP (theta == 1, all masses 1): is the degree-(2,1) LP really feasible?"""
import sys
import itertools
import pickle
import numpy as np
import scipy.sparse as sps
import sympy as sp
import sysn
from polyE import from_sympy, monomials_upto
from lpsym import build_columns, build_matrix, highs_solve

DEGQ = int(sys.argv[1]) if len(sys.argv) > 1 else 2
DEGC = int(sys.argv[2]) if len(sys.argv) > 2 else 1
N = 3
one = sp.Integer(1)
R, I = sysn.build(N, sysn.theta_ones(N), masses=(one, (one, one, one)))
V = I['V']
VARS = sysn.body_vars(V)
names = list(R)
P = [from_sympy(R[n], VARS) for n in names]
nv = len(VARS)
vidx = {str(v): i for i, v in enumerate(VARS)}


def var_perm(pi):
    g = list(range(nv))
    for base in 'kxyawve':
        for l in range(N):
            g[vidx[f'{base}{l+1}']] = vidx[f'{base}{pi[l]+1}']
    return g


def res_perm(pi):
    h = list(range(len(names)))
    pos = {n: i for i, n in enumerate(names)}
    for n in names:
        if n[-1].isdigit() and n not in ('At0', 'D0'):
            h[pos[n]] = pos[n[:-1] + str(pi[int(n[-1]) - 1] + 1)]
    return h


perms = list(itertools.permutations(range(N)))
VP = [var_perm(p) for p in perms]
RP = [res_perm(p) for p in perms]
degs = [max(sum(m) for m in p) for p in P]
mult = [monomials_upto(nv, DEGQ if degs[r] <= 2 else DEGC) for r in range(len(P))]
cols = build_columns(P, mult, VP, RP)
M, Mex, rows, rsize = build_matrix(P, cols, VP)
nr, nc = M.shape
pickle.dump(dict(cols=cols, Mex=Mex, rows=rows, rsize=rsize, names=names, VARS=[str(v) for v in VARS], shape=M.shape),
            open(f'/tmp/slice_lp_{DEGQ}{DEGC}.pkl', 'wb'))
print('cols', nc, 'rows', nr)
norm = np.asarray(M.T @ rsize).ravel()
A1 = sps.vstack([M, sps.csr_matrix(norm[None, :])]).tocsc()
lo = np.concatenate([np.zeros(nr), [1.0]])
hi = np.concatenate([np.full(nr, np.inf), [1.0]])
for solver, cross in (('ipm', 'off'), ('simplex', 'off')):
    h, st, x, rv, basis, tt = highs_solve(A1, lo, hi, np.full(nc, -np.inf), np.full(nc, np.inf), np.zeros(nc),
                                          solver=solver, crossover=cross)
    print(solver, h.modelStatusToString(st), f'{tt:.1f}s')
    if 'ptimal' in h.modelStatusToString(st):
        Q = rv[:nr] / rv[:nr].max()
        for lo_, hi_ in ((-1, -1e-12), (-1e-12, 1e-12), (1e-12, 1e-10), (1e-10, 1e-8), (1e-8, 1e-6), (1e-6, 1e-4),
                         (1e-4, 1e-2), (1e-2, 1.1)):
            print(f'   Q/max in [{lo_:.0e},{hi_:.0e}): {int(((Q >= lo_) & (Q < hi_)).sum())}')
        print('   max |lambda|', np.abs(x).max(), ' primal infeasibility', h.getInfo().max_primal_infeasibility)
# margin LP: max t s.t. Q_r >= t for all r, sum coefficients = 1
A2 = sps.hstack([A1, sps.csr_matrix(np.concatenate([-np.ones(nr), [0.0]])[:, None])]).tocsc()
cost = np.zeros(nc + 1)
cost[-1] = -1.0
h, st, x, rv, basis, tt = highs_solve(A2, lo, hi, np.concatenate([np.full(nc, -np.inf), [-np.inf]]),
                                      np.concatenate([np.full(nc, np.inf), [np.inf]]), cost, solver='simplex')
print('margin LP (all rows):', h.modelStatusToString(st), 't* =', x[-1] if len(x) else None)

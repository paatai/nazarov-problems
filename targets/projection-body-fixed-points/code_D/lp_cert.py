"""LP search for a Polya-type infeasibility certificate of the kappa-form system (sysd.py):
    sum_r lambda_r(x) P_r(x) = Q(x),  Q with all coefficients >= 0,  Q(1,...,1) = 1,
lambda_r polynomials (free coefficients) of degree <= deg_r.  If found, Q > 0 on the open orthant: no positive solution.

Usage: python3 lp_cert.py DEG [eqset]   (eqset: 'all' (default) | 'noC')
"""
import sys
import time
import numpy as np
import scipy.sparse as sps
from scipy.optimize import linprog
from sysd import I3, ORDERED, K_VARS, Cres, Kres, Lres, Dres
from polyd import from_sympy, monomials_upto

DEG = int(sys.argv[1])
EQSET = sys.argv[2] if len(sys.argv) > 2 else 'all'
gens = K_VARS
nv = len(gens)
eqs = []
names = []
if EQSET != 'noC':
    eqs += [Cres(0, 1), Cres(0, 2)]
    names += ['C01', 'C02']
eqs += [Kres(i) for i in I3] + [Lres(i, j) for (i, j) in ORDERED] + [Dres(i) for i in I3]
names += [f'K{i}' for i in I3] + [f'L{i}{j}' for (i, j) in ORDERED] + [f'D{i}' for i in I3]
P = [from_sympy(e, gens) for e in eqs]
degs = [max(sum(m) for m in p) for p in P]
t0 = time.time()
cols = []
for r, p in enumerate(P):
    dm = DEG - (degs[r] - 2)  # balance total degree to DEG+2
    if dm < 0:
        continue
    for m in monomials_upto(nv, dm):
        cols.append((r, m))
row_index = {}
data, ri, ci = [], [], []
for col, (r, m) in enumerate(cols):
    for mp, cf in P[r].items():
        mm = tuple(x + y for x, y in zip(m, mp))
        if mm not in row_index:
            row_index[mm] = len(row_index)
        ri.append(row_index[mm])
        ci.append(col)
        data.append(float(cf))
M = sps.csr_matrix((data, (ri, ci)), shape=(len(row_index), len(cols)))
print('cols', len(cols), 'rows', len(row_index), 'nnz', M.nnz, 'build', round(time.time() - t0, 1), 's', flush=True)
norm = np.asarray(M.sum(axis=0)).ravel()
res = linprog(np.zeros(len(cols)), A_ub=-M, b_ub=np.zeros(M.shape[0]), A_eq=norm[None, :], b_eq=[1.0],
              bounds=[(None, None)] * len(cols), method='highs', options={'time_limit': 3000, 'presolve': True})
print('status', res.status, res.message, 'time', round(time.time() - t0, 1), flush=True)
if res.status == 0:
    lam = res.x
    Q = M @ lam
    print('min Q coeff', Q.min(), 'max', Q.max(), 'n positive', int((Q > 1e-9).sum()))
    np.save(f'/tmp/lp_cert_deg{DEG}_{EQSET}.npy', lam)

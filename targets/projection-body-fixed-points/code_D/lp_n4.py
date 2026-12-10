"""LP probe for a Polya-type certificate of the n = 4 closed system (pn_system.py) on the slice
s_q = s_1 = s_2 = s_3 = 1, p_1 = e_1, p_2 = e_2, p_3 = (3/5, 4/5) (any three lines in E_3 are GL(2)-equivalent;
the slice fixes the zonogon).  Same formulation as lp_cert.py:
    sum_r lambda_r P_r = Q, all coefficients of Q >= 0, sum of coefficients of Q = 1,
multipliers of degree DEG (quadratic P_r) and DEG - 1 (cubic P_r).

Usage: python3 lp_n4.py DEG
"""
import sys
import time
import numpy as np
import scipy.sparse as sps
from scipy.optimize import linprog
import sympy as sp
from pn_system import build
from pn_check import theta4
from polyd import from_sympy, monomials_upto

DEG = int(sys.argv[1]) if len(sys.argv) > 1 else 2
R1 = sp.Integer(1)
R, VARS, I = build(3, theta4(), s_vals={'sq': R1, 's': (R1, R1, R1)})
names = list(R)
P = [from_sympy(R[n], VARS) for n in names]
degs = [max(sum(m) for m in p) for p in P]
print('variables', len(VARS), 'equations', len(P), 'degrees', dict(zip(names, degs)), flush=True)
nv = len(VARS)
t0 = time.time()
cols = []
for r, p in enumerate(P):
    dm = DEG - (degs[r] - 2)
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
              bounds=[(None, None)] * len(cols), method='highs', options={'time_limit': 1500, 'presolve': True})
print('status', res.status, res.message, 'time', round(time.time() - t0, 1), flush=True)
if res.status == 0:
    lam = res.x
    Q = M @ lam
    print('min Q coeff', Q.min(), 'max', Q.max(), 'n positive', int((Q > 1e-9).sum()))
    np.save(f'/tmp/lp_n4_deg{DEG}.npy', lam)
    import json
    json.dump({'names': names, 'cols': [[r, list(m)] for r, m in cols]}, open(f'/tmp/lp_n4_deg{DEG}_cols.json', 'w'))

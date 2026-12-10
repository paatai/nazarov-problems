"""Margin LP for the n = 4 slice (see lp_n4.py): maximize t subject to every coefficient of
Q = sum_r lambda_r P_r being >= t * (weight), sum of coefficients of Q = 1.  Rows listed in ZERO_OK may stay at 0.
If t* > 0 the floating solution can be rounded to an exact certificate (lp_n4_verify.py).
"""
import sys
import json
import time
import numpy as np
import scipy.sparse as sps
from scipy.optimize import linprog
import sympy as sp
from pn_system import build
from pn_check import theta4
from polyd import from_sympy, monomials_upto

DEG = 2
R1 = sp.Integer(1)
R, VARS, I = build(3, theta4(), s_vals={'sq': R1, 's': (R1, R1, R1)})
names = list(R)
P = [from_sympy(R[n], VARS) for n in names]
P = [{m: 125 * cf for m, cf in p.items()} for p in P]
degs = [max(sum(m) for m in p) for p in P]
nv = len(VARS)
cols = []
for r, p in enumerate(P):
    dm = DEG - (degs[r] - 2)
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
nr, nc = M.shape
norm = np.asarray(M.sum(axis=0)).ravel()
t0 = time.time()
# variables: lambda (nc, free), t (1, <= 1)
A_ub = sps.hstack([-M, sps.csr_matrix(np.ones((nr, 1)))]).tocsr()
b_ub = np.zeros(nr)
A_eq = sps.csr_matrix(np.concatenate([norm, [0.0]])[None, :])
cobj = np.zeros(nc + 1)
cobj[-1] = -1.0
res = linprog(cobj, A_ub=A_ub, b_ub=b_ub, A_eq=A_eq, b_eq=[1.0],
              bounds=[(None, None)] * nc + [(None, 1.0)], method='highs-ipm', options={'time_limit': 900})
print('status', res.status, res.message, 'time', round(time.time() - t0, 1), flush=True)
if res.status == 0:
    t = res.x[-1]
    print('optimal margin t* =', t)
    lam = res.x[:-1]
    Q = M @ lam
    print('min Q coeff', Q.min(), 'max', Q.max())
    np.save('/tmp/lp_n4m_deg2.npy', lam)
    json.dump({'names': names, 'cols': [[r, list(m)] for r, m in cols], 'scale': 125},
              open('/tmp/lp_n4m_deg2_cols.json', 'w'))

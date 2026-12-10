"""Exact recomputation of simplex vertices of the slice LP (pickled by explore_slice.py).

Usage: python3 exact_vertex.py DEGQ DEGC [ptol]
LP: Q = M lambda >= 0 (one row per monomial orbit), sum of all coefficients of Q = 1, lambda free.
Solve by simplex with tight tolerances, recompute the basic solution exactly, and report negative coefficients.
"""
import sys
import pickle
from fractions import Fraction
import numpy as np
import scipy.sparse as sps
import highspy
import flint
from lpsym import highs_solve

DEGQ, DEGC = int(sys.argv[1]), int(sys.argv[2])
PTOL = float(sys.argv[3]) if len(sys.argv) > 3 else 1e-9
d = pickle.load(open(f'/tmp/slice_lp_{DEGQ}{DEGC}.pkl', 'rb'))
ri, ci, data = d['Mex']
nr, nc = d['shape']
rsize = d['rsize']
M = sps.csc_matrix((np.array([float(v) for v in data]), (ri, ci)), shape=(nr, nc))
norm = np.asarray(M.T @ rsize).ravel()
A1 = sps.vstack([M, sps.csr_matrix(norm[None, :])]).tocsc()
lo = np.concatenate([np.zeros(nr), [1.0]])
hi = np.concatenate([np.full(nr, np.inf), [1.0]])

h = highspy.Highs()
h.setOptionValue('output_flag', False)
h.setOptionValue('solver', 'simplex')
h.setOptionValue('primal_feasibility_tolerance', PTOL)
h.setOptionValue('dual_feasibility_tolerance', PTOL)
h.setOptionValue('threads', 2)
lp = highspy.HighsLp()
lp.num_col_, lp.num_row_ = nc, nr + 1
lp.col_cost_ = np.zeros(nc)
lp.col_lower_ = np.full(nc, -np.inf)
lp.col_upper_ = np.full(nc, np.inf)
lp.row_lower_ = lo
lp.row_upper_ = hi
lp.a_matrix_.format_ = highspy.MatrixFormat.kColwise
lp.a_matrix_.start_ = A1.indptr
lp.a_matrix_.index_ = A1.indices
lp.a_matrix_.value_ = A1.data
h.passModel(lp)
h.run()
print('status', h.modelStatusToString(h.getModelStatus()), 'max primal infeas', h.getInfo().max_primal_infeasibility)
basis = h.getBasis()
B = highspy.HighsBasisStatus
basic_cols = [j for j in range(nc) if basis.col_status[j] == B.kBasic]
nb_rows = [i for i in range(nr + 1) if basis.row_status[i] != B.kBasic]
print('basic cols', len(basic_cols), 'nonbasic rows', len(nb_rows),
      'nonbasic cols not at zero:', sum(1 for j in range(nc) if basis.col_status[j] not in (B.kBasic, B.kZero)))
colpos = {j: k for k, j in enumerate(basic_cols)}
rowpos = {i: k for k, i in enumerate(nb_rows)}
n = len(basic_cols)
Aex = flint.fmpz_mat(n, n)
for r, c, v in zip(ri, ci, data):
    if r in rowpos and c in colpos:
        Aex[rowpos[r], colpos[c]] = int(v)
if nr in rowpos:
    for j, k in colpos.items():
        # normalization row: sum_r rsize_r M_rj
        pass
# normalization row exactly
normex = {}
for r, c, v in zip(ri, ci, data):
    normex[c] = normex.get(c, 0) + int(rsize[r]) * int(v)
if nr in rowpos:
    for j, k in colpos.items():
        Aex[rowpos[nr], k] = normex.get(j, 0)
rhs = flint.fmpz_mat(n, 1)
if nr in rowpos:
    rhs[rowpos[nr], 0] = 1
import time
t0 = time.time()
X, den = Aex.solve(rhs, integer=False) if False else (None, None)
Xq = flint.fmpq_mat(Aex).solve(flint.fmpq_mat(rhs))
print(f'exact solve {n}x{n}: {time.time()-t0:.1f}s')
lam = {j: Fraction(int(Xq[k, 0].p), int(Xq[k, 0].q)) for j, k in colpos.items()}
Q = [Fraction(0)] * nr
for r, c, v in zip(ri, ci, data):
    if c in lam:
        Q[r] += lam[c] * int(v)
neg = [(r, q) for r, q in enumerate(Q) if q < 0]
print('exact Q rows:', nr, 'zero', sum(1 for q in Q if q == 0), 'positive', sum(1 for q in Q if q > 0), 'negative', len(neg))
for r, q in neg[:10]:
    print('   negative row', r, d['rows'][r], float(q))
pickle.dump(dict(lam=lam, Q=Q), open(f'/tmp/slice_exact_{DEGQ}{DEGC}.pkl', 'wb'))

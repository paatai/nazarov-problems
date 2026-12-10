"""LP certificate search for the (P_4) system (normal form theta == 1) with the masses sq, s1, s2, s3 as variables.

Q is sought bihomogeneous of bidegree B = (BA, BT) for the grading of the scalings diag(alpha, alpha, t)
(bideg.py), S_3-invariant (indices 1, 2, 3, masses included).  Column (r, m, mu): body monomial m of degree
<= DQ (DC for the cubic residuals D0, D_l) with bideg(m) + bideg(P_r) <= B, and mass monomial
mu = sq^j * (monomial of degree i in s1, s2, s3) filling the gap (i, j) = B - bideg(m) - bideg(P_r).

Usage: python3 lp_general.py BA BT DQ DC MODE [tag]
  MODE = slice : masses set to 1 (necessary condition test; columns restricted by bidegree)
  MODE = full  : masses are variables
Writes /tmp/gen_lp_<tag>.pkl and, if feasible, the exact vertex /tmp/gen_exact_<tag>.pkl.
"""
import sys
import time
import pickle
import itertools
from fractions import Fraction
import numpy as np
import scipy.sparse as sps
import sympy as sp
import highspy
import flint
import sysn
from bideg import BIDEG, bideg_mono
from polyE import from_sympy, monomials_upto
from lpsym import build_columns, build_matrix, check_equivariance

BA, BT, DQ, DC = (int(t) for t in sys.argv[1:5])
MODE = sys.argv[5]
TAG = sys.argv[6] if len(sys.argv) > 6 else f'{MODE}_{BA}{BT}_{DQ}{DC}'
N = 3
R, I = sysn.build(N, sysn.theta_ones(N))
V = I['V']
BODY = sysn.body_vars(V)
MASS = [V['sq'], *V['s']]
names = list(R)
bnames = [str(v) for v in BODY]
mnames = [str(v) for v in MASS]
if MODE == 'full':
    VARS = BODY + MASS
    P = [from_sympy(R[n], VARS) for n in names]
else:
    sub = {m: 1 for m in MASS}
    VARS = BODY
    P = [from_sympy(R[n].subs(sub), VARS) for n in names]
vn = [str(v) for v in VARS]
nv = len(VARS)
nb = len(BODY)
vidx = {s: i for i, s in enumerate(vn)}
Pfull = [from_sympy(R[n], BODY + MASS) for n in names]
rb = []
for p in Pfull:
    bs = {bideg_mono(m, bnames + mnames) for m in p}
    assert len(bs) == 1
    rb.append(bs.pop())
degs = [max(sum(m[:nb]) for m in p) for p in Pfull]


def var_perm(pi):
    g = list(range(nv))
    for base in 'kxyawves':
        for l in range(N):
            nm, nm2 = f'{base}{l+1}', f'{base}{pi[l]+1}'
            if nm in vidx:
                g[vidx[nm]] = vidx[nm2]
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
assert check_equivariance(P, VP, RP)

mass_monos = {}


def mass_part(i, j):
    if (i, j) not in mass_monos:
        out = []
        for comb in itertools.combinations_with_replacement(range(3), i):
            e = [j, 0, 0, 0]
            for c in comb:
                e[1 + c] += 1
            out.append(tuple(e))
        mass_monos[(i, j)] = out
    return mass_monos[(i, j)]


t0 = time.time()
body_monos = {d: monomials_upto(nb, d) for d in set([DQ, DC])}
mult = []
for r in range(len(P)):
    lst = []
    for m in body_monos[DQ if degs[r] <= 2 else DC]:
        b = bideg_mono(m, bnames)
        gi, gj = BA - b[0] - rb[r][0], BT - b[1] - rb[r][1]
        if gi < 0 or gj < 0:
            continue
        if MODE == 'full':
            for mu in mass_part(gi, gj):
                lst.append(m + mu)
        else:
            lst.append(m)
    mult.append(lst)
cols = build_columns(P, mult, VP, RP)
M, Mex, rows, rsize = build_matrix(P, cols, VP)
nr, nc = M.shape
print(f'[{TAG}] columns {nc}, rows {nr}, nnz {M.nnz}, build {time.time()-t0:.1f}s', flush=True)
pickle.dump(dict(cols=cols, Mex=Mex, rows=rows, rsize=rsize, names=names, VARS=vn, shape=M.shape),
            open(f'/tmp/gen_lp_{TAG}.pkl', 'wb'))

ri, ci, data = Mex
normex = {}
for r_, c_, v_ in zip(ri, ci, data):
    normex[c_] = normex.get(c_, 0) + int(rsize[r_]) * int(v_)
norm = np.array([float(normex.get(j, 0)) for j in range(nc)])
A1 = sps.vstack([M, sps.csr_matrix(norm[None, :])]).tocsc()
lo = np.concatenate([np.zeros(nr), [1.0]])
hi = np.concatenate([np.full(nr, np.inf), [1.0]])
h = highspy.Highs()
h.setOptionValue('output_flag', False)
h.setOptionValue('solver', sys.argv[7] if len(sys.argv) > 7 else 'simplex')
h.setOptionValue('primal_feasibility_tolerance', 1e-9)
h.setOptionValue('dual_feasibility_tolerance', 1e-9)
h.setOptionValue('time_limit', 3000.0)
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
t0 = time.time()
h.run()
status = h.modelStatusToString(h.getModelStatus())
print(f'[{TAG}] LP: {status}, {time.time()-t0:.1f}s, max primal infeasibility {h.getInfo().max_primal_infeasibility:.2e}',
      flush=True)
if 'ptimal' not in status:
    sys.exit(0)
basis = h.getBasis()
B = highspy.HighsBasisStatus
basic_cols = [j for j in range(nc) if basis.col_status[j] == B.kBasic]
nb_rows = [i for i in range(nr + 1) if basis.row_status[i] != B.kBasic]
if len(basic_cols) != len(nb_rows) or any(basis.col_status[j] not in (B.kBasic, B.kZero) for j in range(nc)):
    print('unexpected basis structure')
    sys.exit(0)
colpos = {j: k for k, j in enumerate(basic_cols)}
rowpos = {i: k for k, i in enumerate(nb_rows)}
n = len(basic_cols)
Aex = flint.fmpz_mat(n, n)
for r_, c_, v_ in zip(ri, ci, data):
    if r_ in rowpos and c_ in colpos:
        Aex[rowpos[r_], colpos[c_]] = int(v_)
rhs = flint.fmpz_mat(n, 1)
if nr in rowpos:
    for j, k in colpos.items():
        Aex[rowpos[nr], k] = normex.get(j, 0)
    rhs[rowpos[nr], 0] = 1
t0 = time.time()
Xq = flint.fmpq_mat(Aex).solve(flint.fmpq_mat(rhs))
print(f'[{TAG}] exact solve {n}x{n}: {time.time()-t0:.1f}s', flush=True)
lam = {j: Fraction(int(Xq[k, 0].p), int(Xq[k, 0].q)) for j, k in colpos.items()}
Q = [Fraction(0)] * nr
for r_, c_, v_ in zip(ri, ci, data):
    if c_ in lam:
        Q[r_] += lam[c_] * int(v_)
neg = sum(1 for q in Q if q < 0)
print(f'[{TAG}] exact Q orbit rows: zero {sum(1 for q in Q if q == 0)}, positive {sum(1 for q in Q if q > 0)}, '
      f'negative {neg}', flush=True)
pickle.dump(dict(lam=lam, Q=Q), open(f'/tmp/gen_exact_{TAG}.pkl', 'wb'))
if neg == 0:
    print(f'[{TAG}] EXACT CERTIFICATE (orbit form) -> /tmp/gen_exact_{TAG}.pkl')

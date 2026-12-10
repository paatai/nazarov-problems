"""LP certificate search for the (P_5) system in the normal form f = (1,0), (0,1), (1,1), (1,1+u):
Theta_12 = Theta_13 = Theta_23 = Theta_24 = 1, Theta_14 = 1 + u, Theta_34 = u  (u > 0; any 4 lines reduce to this).

Usage: python3 lp_n5.py BA BT DQ DC MODE U [DU] [tag]
  MODE slice: masses = 1, u = U (rational);  MODE masses: masses variables, u = U;  MODE full: masses and u variables
  (u-monomials of degree <= DU in the multipliers).
No symmetry is used.  Exact vertex as in lp_general.py.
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
from polyE import from_sympy, monomials_upto
from lpsym import build_columns, build_matrix

BA, BT, DQ, DC = (int(t) for t in sys.argv[1:5])
MODE = sys.argv[5]
U = sp.Rational(sys.argv[6])
DU = int(sys.argv[7]) if len(sys.argv) > 7 else 0
TAG = sys.argv[8] if len(sys.argv) > 8 else f'n5_{MODE}_{BA}{BT}_{DQ}{DC}_u{sys.argv[6].replace("/", "o")}_{DU}'
N = 4
u = sp.Symbol('u')
uval = u if MODE == 'full' else U
Th = [[0, 1, 1, 1 + uval], [1, 0, 1, 1], [1, 1, 0, uval], [1 + uval, 1, uval, 0]]
R, I = sysn.build(N, Th)
V = I['V']
BODY = sysn.body_vars(V)
MASS = [V['sq'], *V['s']]
names = list(R)
BID = {'k0': (0, 1), 'a0': (2, 0), 'd0': (2, 0), 'z3': (0, 1), 'sq': (0, 1), 'u': (0, 0)}
for l in range(1, N + 1):
    BID.update({f'k{l}': (1, 0), f'x{l}': (1, 0), f'y{l}': (1, 0), f'w{l}': (1, 0), f's{l}': (1, 0),
                f'v{l}': (0, 1), f'a{l}': (1, 1), f'e{l}': (1, 1)})
if MODE == 'slice':
    VARS = BODY
    P = [from_sympy(R[n].subs({m: 1 for m in MASS}), VARS) for n in names]
elif MODE == 'masses':
    VARS = BODY + MASS
    P = [from_sympy(R[n], VARS) for n in names]
else:
    VARS = BODY + MASS + [u]
    P = [from_sympy(R[n], VARS) for n in names]
vn = [str(v) for v in VARS]
nv, nb = len(VARS), len(BODY)
allv = BODY + MASS + [u]
alln = [str(v) for v in allv]
Pall = [from_sympy(R[n] if MODE == 'full' else R[n], BODY + MASS) for n in names]


def bd(m, nms):
    return (sum(e * BID[x][0] for e, x in zip(m, nms)), sum(e * BID[x][1] for e, x in zip(m, nms)))


rb = []
for p in Pall:
    bs = {bd(m, [str(v) for v in BODY + MASS]) for m in p}
    assert len(bs) == 1, bs
    rb.append(bs.pop())
degs = [max(sum(m[:nb]) for m in p) for p in Pall]
bnames = [str(v) for v in BODY]


def mass_part(i, j):
    out = []
    for comb in itertools.combinations_with_replacement(range(N), i):
        e = [j] + [0] * N
        for c in comb:
            e[1 + c] += 1
        out.append(tuple(e))
    return out


t0 = time.time()
mult = []
bm = {d: monomials_upto(nb, d) for d in {DQ, DC}}
for r in range(len(P)):
    lst = []
    for m in bm[DQ if degs[r] <= 2 else DC]:
        b = bd(m, bnames)
        gi, gj = BA - b[0] - rb[r][0], BT - b[1] - rb[r][1]
        if gi < 0 or gj < 0:
            continue
        if MODE == 'slice':
            lst.append(m)
        elif MODE == 'masses':
            lst += [m + mu for mu in mass_part(gi, gj)]
        else:
            lst += [m + mu + (ju,) for mu in mass_part(gi, gj) for ju in range(DU + 1)]
    mult.append(lst)
ident = [list(range(nv))]
cols = build_columns(P, mult, ident, [list(range(len(P)))])
M, Mex, rows, rsize = build_matrix(P, cols, ident)
nr, nc = M.shape
print(f'[{TAG}] columns {nc}, rows {nr}, nnz {M.nnz}, build {time.time()-t0:.1f}s', flush=True)
pickle.dump(dict(cols=cols, Mex=Mex, rows=rows, rsize=rsize, names=names, VARS=vn, shape=M.shape,
                 theta=str(Th)), open(f'/tmp/lp_{TAG}.pkl', 'wb'))
ri, ci, data = Mex
normex = {}
for r_, c_, v_ in zip(ri, ci, data):
    normex[c_] = normex.get(c_, 0) + int(rsize[r_]) * v_
norm = np.array([float(normex.get(j, 0)) for j in range(nc)])
A1 = sps.vstack([M, sps.csr_matrix(norm[None, :])]).tocsc()
import os
h = highspy.Highs()
h.setOptionValue('output_flag', False)
h.setOptionValue('solver', os.environ.get('LPSOLVER', 'ipm'))
h.setOptionValue('run_crossover', 'on')
h.setOptionValue('primal_feasibility_tolerance', 1e-9)
h.setOptionValue('dual_feasibility_tolerance', 1e-9)
h.setOptionValue('time_limit', float(os.environ.get('LPTIME', '1500')))
h.setOptionValue('threads', 2)
lp = highspy.HighsLp()
lp.num_col_, lp.num_row_ = nc, nr + 1
lp.col_cost_ = np.zeros(nc)
lp.col_lower_ = np.full(nc, -np.inf)
lp.col_upper_ = np.full(nc, np.inf)
lp.row_lower_ = np.concatenate([np.zeros(nr), [1.0]])
lp.row_upper_ = np.concatenate([np.full(nr, np.inf), [1.0]])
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
den = 1
for v_ in data:
    if isinstance(v_, Fraction):
        den = den * v_.denominator // np.gcd(den, v_.denominator)
Aex = flint.fmpq_mat(n, n)
for r_, c_, v_ in zip(ri, ci, data):
    if r_ in rowpos and c_ in colpos:
        Aex[rowpos[r_], colpos[c_]] = flint.fmpq(int(Fraction(v_).numerator), int(Fraction(v_).denominator))
rhs = flint.fmpq_mat(n, 1)
if nr in rowpos:
    for j, k in colpos.items():
        q = Fraction(normex.get(j, 0))
        Aex[rowpos[nr], k] = flint.fmpq(q.numerator, q.denominator)
    rhs[rowpos[nr], 0] = 1
t0 = time.time()
Xq = Aex.solve(rhs)
print(f'[{TAG}] exact solve {n}x{n}: {time.time()-t0:.1f}s', flush=True)
lam = {j: Fraction(int(Xq[k, 0].p), int(Xq[k, 0].q)) for j, k in colpos.items()}
Q = [Fraction(0)] * nr
for r_, c_, v_ in zip(ri, ci, data):
    if c_ in lam:
        Q[r_] += lam[c_] * Fraction(v_)
neg = sum(1 for q in Q if q < 0)
print(f'[{TAG}] exact Q rows: zero {sum(1 for q in Q if q == 0)}, positive {sum(1 for q in Q if q > 0)}, negative {neg}',
      flush=True)
pickle.dump(dict(lam=lam, Q=Q), open(f'/tmp/exact_{TAG}.pkl', 'wb'))
if neg == 0:
    print(f'[{TAG}] EXACT CERTIFICATE -> /tmp/exact_{TAG}.pkl')

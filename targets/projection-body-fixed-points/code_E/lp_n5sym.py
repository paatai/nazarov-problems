"""LP certificate search for the (P_5) system in the Klein-symmetric normal form (lines p_1..p_4 labelled in angular
order, rescaled by rho_l so that Theta_lm = theta_lm rho_l rho_m is invariant under V_4 = {id, (12)(34), (13)(24), (14)(23)}):
    Theta_12 = Theta_34 = A = u^2 + 2u,  Theta_13 = Theta_24 = B = u^2 + 2u + 2,  Theta_14 = Theta_23 = C = 2u + 2,
u > 0 (Ptolemy: B^2 = A^2 + C^2).  Every configuration of four distinct lines in E_3 is of this form for one u > 0.

Usage: python3 lp_n5sym.py BA BT DQ DC MODE U [DU] [tag]
  MODE slice : masses = 1, u = U
  MODE masses: masses variables, u = U
  MODE full  : masses and u variables (u-degree of multiplier monomials <= DU)
For u = p/q (modes slice, masses) Theta is scaled by q^2 to be integral (an equivalent system).
Multipliers V_4-equivariant (lpsym.py); Q bihomogeneous of bidegree (BA, BT) in the grading of bideg.py.
Writes /tmp/n5s_lp_<tag>.pkl and, if feasible, the exact vertex /tmp/n5s_exact_<tag>.pkl.
Environment options: LPSOLVER (ipm|simplex), LPTHREADS, LPTIME (s), LPTOL, LPSEED; MASSVAL=sq,s1,s2,s3,s4 (slice mass values,
default all 1) with GROUP=c2 (symmetry {id, (13)(24)} only) for mass values not V_4-invariant; SUPPORT=lp_pickle,exact_pickle and
SUPPORT_P4=cert_P4.json restrict the body monomials of the multipliers (to an earlier certificate's support / a transplanted n = 4 one).
"""
import os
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
from lpsym import build_columns, build_matrix, check_equivariance

BA, BT, DQ, DC = (int(t) for t in sys.argv[1:5])
MODE = sys.argv[5]
U = sp.Rational(sys.argv[6])
DU = int(sys.argv[7]) if len(sys.argv) > 7 else 0
TAG = sys.argv[8] if len(sys.argv) > 8 else f'{MODE}_{BA}{BT}_{DQ}{DC}_u{sys.argv[6].replace("/", "o")}_{DU}'
N = 4
u = sp.Symbol('u')
if MODE == 'full':
    Ae, Be, Ce = u**2 + 2*u, u**2 + 2*u + 2, 2*u + 2
else:
    # u = p/q: Theta scaled by q^2 (equivalent system: Lemma 5.0 with constant rho), so that Theta is integral
    pp, qq = int(U.p), int(U.q)
    Ae, Be, Ce = (sp.Integer(pp*pp + 2*pp*qq), sp.Integer(pp*pp + 2*pp*qq + 2*qq*qq), sp.Integer(2*pp*qq + 2*qq*qq))
Th = [[0, Ae, Be, Ce], [Ae, 0, Ce, Be], [Be, Ce, 0, Ae], [Ce, Be, Ae, 0]]
R, I = sysn.build(N, Th)
V = I['V']
BODY = sysn.body_vars(V)
MASS = [V['sq'], *V['s']]
names = list(R)
MASSVAL = [int(t) for t in os.environ.get('MASSVAL', '1,1,1,1,1').split(',')]
if MODE == 'slice':
    VARS = BODY
    P = [from_sympy(sp.expand(R[n].subs(dict(zip(MASS, MASSVAL)))), VARS) for n in names]
elif MODE == 'masses':
    VARS = BODY + MASS
    P = [from_sympy(sp.expand(R[n]), VARS) for n in names]
else:
    VARS = BODY + MASS + [u]
    P = [from_sympy(sp.expand(R[n]), VARS) for n in names]
vn = [str(v) for v in VARS]
nv, nb = len(VARS), len(BODY)
vidx = {s: i for i, s in enumerate(vn)}
BID = {'k0': (0, 1), 'a0': (2, 0), 'd0': (2, 0), 'z3': (0, 1), 'sq': (0, 1), 'u': (0, 0)}
for l in range(1, N + 1):
    BID.update({f'k{l}': (1, 0), f'x{l}': (1, 0), f'y{l}': (1, 0), f'w{l}': (1, 0), f's{l}': (1, 0),
                f'v{l}': (0, 1), f'a{l}': (1, 1), f'e{l}': (1, 1)})


def bd(m, nms):
    return (sum(e * BID[x][0] for e, x in zip(m, nms)), sum(e * BID[x][1] for e, x in zip(m, nms)))


Pbm = [from_sympy(sp.expand(R[n].subs({u: 1})) if MODE == 'full' else sp.expand(R[n]), BODY + MASS) for n in names]
bmn = [str(v) for v in BODY + MASS]
rb = []
for p in Pbm:
    bs = {bd(m, bmn) for m in p}
    assert len(bs) == 1, bs
    rb.append(bs.pop())
degs = [max(sum(m[:nb]) for m in p) for p in Pbm]
bnames = [str(v) for v in BODY]

V4 = [(0, 1, 2, 3), (1, 0, 3, 2), (2, 3, 0, 1), (3, 2, 1, 0)]
if os.environ.get('GROUP') == 'c2':   # only {id, (13)(24)}, for mass values invariant under it
    V4 = [(0, 1, 2, 3), (2, 3, 0, 1)]
for pi in V4:
    assert all(sp.simplify(Th[pi[l]][pi[m]] - Th[l][m]) == 0 for l in range(N) for m in range(N))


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


VP = [var_perm(p) for p in V4]
RP = [res_perm(p) for p in V4]
assert check_equivariance(P, VP, RP)


def mass_part(i, j):
    out = []
    for comb in itertools.combinations_with_replacement(range(N), i):
        e = [j] + [0] * N
        for c in comb:
            e[1 + c] += 1
        out.append(tuple(e))
    return out


t0 = time.time()
bm = {d: monomials_upto(nb, d) for d in {DQ, DC}}
SUPPORT = None
if os.environ.get('SUPPORT'):
    # restrict body monomials to the support of an earlier (slice) certificate: SUPPORT=lp_pickle,exact_pickle
    lpf, exf = os.environ['SUPPORT'].split(',')
    d0_, e0_ = pickle.load(open(lpf, 'rb')), pickle.load(open(exf, 'rb'))
    assert d0_['names'] == names
    SUPPORT = {(r, tuple(m[:nb])) for j, val in e0_['lam'].items() if val != 0 for r, m in d0_['cols'][j]}
    print(f'[{TAG}] restricted to {len(SUPPORT)} (residual, body monomial) pairs', flush=True)
if os.environ.get('SUPPORT_P4'):
    # add the body monomials of an n = 4 certificate, transplanted by all injective maps {1,2,3} -> {1,...,4}
    import json
    c4 = json.load(open(os.environ['SUPPORT_P4']))
    v4 = c4['variables']
    pos = {n: i for i, n in enumerate(names)}
    SUPPORT = set() if SUPPORT is None else SUPPORT
    for sig in itertools.permutations(range(N), 3):
        def mp(nm):
            return nm[:-1] + str(sig[int(nm[-1]) - 1] + 1) if nm[-1].isdigit() and nm not in ('At0', 'D0', 'k0', 'a0',
                                                                                          'd0', 'z3') else nm
        for ename, terms in c4['multipliers'].items():
            r = pos[mp(ename)]
            for ex, _ in terms:
                m = [0] * nb
                for vname, k_ in zip(v4, ex):
                    if k_ and vname not in ('sq', 's1', 's2', 's3'):
                        m[vidx[mp(vname)]] += k_
                SUPPORT.add((r, tuple(m)))
    print(f'[{TAG}] with n = 4 transplant: {len(SUPPORT)} (residual, body monomial) pairs', flush=True)
mult = []
for r in range(len(P)):
    lst = []
    for m in bm[DQ if degs[r] <= 2 else DC]:
        if SUPPORT is not None and (r, tuple(m)) not in SUPPORT:
            continue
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
cols = build_columns(P, mult, VP, RP)
M, Mex, rows, rsize = build_matrix(P, cols, VP)
nr, nc = M.shape
print(f'[{TAG}] columns {nc}, rows {nr}, nnz {M.nnz}, build {time.time()-t0:.1f}s', flush=True)
pickle.dump(dict(cols=cols, Mex=Mex, rows=rows, rsize=rsize, names=names, VARS=vn, shape=M.shape, theta=str(Th)),
            open(f'/tmp/n5s_lp_{TAG}.pkl', 'wb'))
ri, ci, data = Mex
normex = {}
for r_, c_, v_ in zip(ri, ci, data):
    normex[c_] = normex.get(c_, 0) + int(rsize[r_]) * Fraction(v_)
norm = np.array([float(normex.get(j, 0)) for j in range(nc)])
A1 = sps.vstack([M, sps.csr_matrix(norm[None, :])]).tocsc()
h = highspy.Highs()
h.setOptionValue('output_flag', False)
h.setOptionValue('solver', os.environ.get('LPSOLVER', 'ipm'))
h.setOptionValue('run_crossover', 'on')
h.setOptionValue('random_seed', int(os.environ.get('LPSEED', '0')))
h.setOptionValue('primal_feasibility_tolerance', float(os.environ.get('LPTOL', '1e-9')))
h.setOptionValue('dual_feasibility_tolerance', float(os.environ.get('LPTOL', '1e-9')))
h.setOptionValue('time_limit', float(os.environ.get('LPTIME', '1500')))
h.setOptionValue('threads', int(os.environ.get('LPTHREADS', '2')))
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
Aex = flint.fmpq_mat(n, n)
for r_, c_, v_ in zip(ri, ci, data):
    if r_ in rowpos and c_ in colpos:
        q = Fraction(v_)
        Aex[rowpos[r_], colpos[c_]] = flint.fmpq(q.numerator, q.denominator)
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
print(f'[{TAG}] exact Q orbit rows: zero {sum(1 for q in Q if q == 0)}, positive {sum(1 for q in Q if q > 0)}, '
      f'negative {neg}', flush=True)
pickle.dump(dict(lam=lam, Q=Q), open(f'/tmp/n5s_exact_{TAG}.pkl', 'wb'))
if neg == 0:
    print(f'[{TAG}] EXACT CERTIFICATE (orbit form) -> /tmp/n5s_exact_{TAG}.pkl')

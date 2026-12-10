"""Uniform-in-n certificate search for (P_n) (free thetas, masses 1).

Multipliers: for each column pattern j (S_N-orbit type of a pair (residual, monomial), N-independent canonical key) one
coefficient c_j, carried by every member of the orbit, for every N.  For a row pattern O (orbit type of a monomial with k_O
indices) the coefficient of Q^(N) at each member of O is
      q_O(N) = sum_j c_j T_{O,j}(N),   T_{O,j}(N) = |orbit_j(N)| S_{O,j}(N) / |O(N)|,
S_{O,j}(N) = sum over the members mm of O of coeff_mm(m_j P_{r_j}^(N)).  T_{O,j}(N) is affine in N for N >= k_O (locality:
every monomial of every residual carries its summation indices, so only the residual index of a multiplier term can lie
outside the monomial).  LP: q_O(a_O) >= 0 and slope_O >= 0 for every O, a_O = max(N0, k_O).
Usage: python3 uniform.py N0 NMAX [H BT DQ DC]
"""
import sys
import time
import math
import json
import pickle
import itertools
from fractions import Fraction
import numpy as np
import scipy.sparse as sps
import highspy
import flint
import sysF
import lpFn

N0, NMAX = int(sys.argv[1]), int(sys.argv[2])
H, BT, DQ, DC = (int(t) for t in sys.argv[3:7]) if len(sys.argv) > 6 else (2, 2, 2, 1)


def aut_count(key):
    """|automorphism group| of a canonical key (free, enc_v, enc_e)."""
    _, ev, ee = key
    k = len(ev)
    classes = {}
    for i, lab in enumerate(ev):
        classes.setdefault(lab, []).append(i)
    E = sorted(ee)
    cnt = 0
    cls = list(classes.values())
    for combo in itertools.product(*[itertools.permutations(c) for c in cls]):
        sig = {}
        for c, img in zip(cls, combo):
            for a, b in zip(c, img):
                sig[a] = b
        E2 = sorted((min(sig[a], sig[b]), max(sig[a], sig[b]), ex) for a, b, ex in ee)
        if E2 == E:
            cnt += 1
    return cnt


def falling(N, k):
    out = 1
    for i in range(k):
        out *= (N - i)
    return out


t0 = time.time()
base = lpFn.NProblem(5, H, BT, DQ, DC)        # column patterns (stable for N >= 5)
cols = base.colrep
colkeys = base.colkeys
ncols = len(cols)
print(f'column patterns: {ncols} ({time.time()-t0:.1f}s)', flush=True)
colaut = [aut_count(k[1]) for k in colkeys]
colk = [len(k[1][1]) for k in colkeys]
names5 = base.names

T = {}          # N -> dict (rowkey, j) -> Fraction
rowk = {}
rowaut = {}
sumcoef5 = None
for N in range(5, NMAX + 1):
    t1 = time.time()
    P, ring = sysF.build(N, 'vars', tuple([1] * (N + 1)))
    names = ring.names
    lay = lpFn.Layout(names, N)
    pos = {nm: i for i, nm in enumerate(names)}
    rn = list(P)
    TN = {}
    sc = []
    for j, (r5, m5) in enumerate(cols):
        rname = base.rnames[r5]
        e = [0] * len(names)
        for i, ex in enumerate(m5):
            if ex:
                e[pos[names5[i]]] += ex
        m = tuple(e)
        acc = {}
        s_ = 0
        for mp, c in P[rname].items():
            mm = tuple(a + b for a, b in zip(m, mp))
            key = lay.canon(mm)
            acc[key] = acc.get(key, 0) + c
            s_ += c
        sc.append(s_)
        osz = falling(N, colk[j]) // colaut[j]
        for key, S in acc.items():
            if S == 0:
                continue
            if key not in rowk:
                rowk[key] = len(key[1])
                rowaut[key] = aut_count(key)
            Osz = falling(N, rowk[key]) // rowaut[key]
            TN[(key, j)] = Fraction(osz * S, Osz)
    if N == 5:
        sumcoef5 = [Fraction(falling(5, colk[j]) // colaut[j]) * sc[j] for j in range(ncols)]
    T[N] = TN
    print(f'N={N}: {len({k for k, _ in TN})} row patterns, {len(TN)} nonzeros ({time.time()-t1:.1f}s)', flush=True)

rows = sorted(rowk, key=lambda k: (rowk[k], str(k)))
print(f'row patterns total: {len(rows)}; max indices in a row pattern: {max(rowk.values())}', flush=True)
# affinity check and (A, B) extraction
A, Bs = {}, {}
bad = 0
for key in rows:
    k = rowk[key]
    a = max(5, k)
    Ns = [N for N in range(a, NMAX + 1)]
    if len(Ns) < 2:
        continue
    for j in range(ncols):
        vals = [T[N].get((key, j), Fraction(0)) for N in Ns]
        if all(v == 0 for v in vals):
            continue
        sl = vals[1] - vals[0]
        if any(vals[i + 1] - vals[i] != sl for i in range(len(vals) - 1)):
            bad += 1
        A[(key, j)] = vals[0] - sl * (a - k)
        Bs[(key, j)] = sl
print(f'affinity violations: {bad}', flush=True)
usable = [key for key in rows if max(5, rowk[key]) + 1 <= NMAX]
missing = [key for key in rows if max(5, rowk[key]) + 1 > NMAX]
print(f'row patterns with slope data: {len(usable)}; without (need larger NMAX): {len(missing)}', flush=True)
pickle.dump(dict(cols=cols, colkeys=colkeys, colaut=colaut, colk=colk, rows=rows, rowk=rowk, rowaut=rowaut, A=A, B=Bs,
                 sumcoef5=sumcoef5, rnames5=base.rnames, names5=names5, N0=N0, NMAX=NMAX),
            open(f'/tmp/uniform_data_{N0}_{NMAX}.pkl', 'wb'))

# LP: rows (value at a_O) and (slope) for every usable pattern
ri, ci, data = [], [], []
rlab = []
for key in usable:
    k = rowk[key]
    aO = max(N0, k)
    i_val, i_sl = len(rlab), len(rlab) + 1
    rlab += [('val', key), ('slope', key)]
    for j in range(ncols):
        a_ = A.get((key, j))
        if a_ is None:
            continue
        b_ = Bs[(key, j)]
        v = a_ + b_ * (aO - k)
        if v:
            ri.append(i_val); ci.append(j); data.append(v)
        if b_:
            ri.append(i_sl); ci.append(j); data.append(b_)
nr = len(rlab)
M = sps.csc_matrix((np.array([float(x) for x in data]), (ri, ci)), shape=(nr, ncols))
nrm = np.array([float(x) for x in sumcoef5])
A1 = sps.vstack([M, sps.csr_matrix(nrm[None, :])]).tocsc()
h = highspy.Highs()
h.setOptionValue('output_flag', False)
h.setOptionValue('solver', 'simplex')
h.setOptionValue('primal_feasibility_tolerance', 1e-9)
h.setOptionValue('dual_feasibility_tolerance', 1e-9)
h.setOptionValue('time_limit', 900.0)
h.setOptionValue('threads', 1)
lp = highspy.HighsLp()
lp.num_col_, lp.num_row_ = ncols, nr + 1
lp.col_cost_ = np.zeros(ncols)
lp.col_lower_ = np.full(ncols, -np.inf)
lp.col_upper_ = np.full(ncols, np.inf)
lp.row_lower_ = np.concatenate([np.zeros(nr), [1.0]])
lp.row_upper_ = np.concatenate([np.full(nr, np.inf), [1.0]])
lp.a_matrix_.format_ = highspy.MatrixFormat.kColwise
lp.a_matrix_.start_ = A1.indptr
lp.a_matrix_.index_ = A1.indices
lp.a_matrix_.value_ = A1.data
h.passModel(lp)
t1 = time.time()
h.run()
st = h.modelStatusToString(h.getModelStatus())
print(f'uniform LP ({nr} rows, {ncols} columns): {st}, {time.time()-t1:.1f}s', flush=True)
if 'ptimal' not in st:
    sys.exit(0)
basis = h.getBasis()
Bst = highspy.HighsBasisStatus
basic = [j for j in range(ncols) if basis.col_status[j] == Bst.kBasic]
nbr = [i for i in range(nr + 1) if basis.row_status[i] != Bst.kBasic]
assert len(basic) == len(nbr), (len(basic), len(nbr))
cp = {j: t for t, j in enumerate(basic)}
rp = {i: t for t, i in enumerate(nbr)}
n = len(basic)
Mx = flint.fmpq_mat(n, n)
for r_, c_, v_ in zip(ri, ci, data):
    if r_ in rp and c_ in cp:
        Mx[rp[r_], cp[c_]] = flint.fmpq(v_.numerator, v_.denominator)
rhs = flint.fmpq_mat(n, 1)
if nr in rp:
    for j, t in cp.items():
        Mx[rp[nr], t] = flint.fmpq(sumcoef5[j].numerator, sumcoef5[j].denominator)
    rhs[rp[nr], 0] = 1
X = Mx.solve(rhs)
c = {j: Fraction(int(X[t, 0].p), int(X[t, 0].q)) for j, t in cp.items()}
vals = [Fraction(0)] * nr
for r_, c_, v_ in zip(ri, ci, data):
    if c_ in c:
        vals[r_] += c[c_] * v_
neg = sum(1 for v in vals if v < 0)
print(f'exact uniform vertex: {sum(1 for v in vals if v == 0)} rows zero, {sum(1 for v in vals if v > 0)} positive, '
      f'{neg} negative', flush=True)
pickle.dump(dict(c=c, vals=vals, rlab=rlab), open(f'/tmp/uniform_sol_{N0}_{NMAX}.pkl', 'wb'))
if neg == 0:
    den = 1
    for v in c.values():
        if v:
            den = den * v.denominator // math.gcd(den, v.denominator)
    ints = {j: int(v * den) for j, v in c.items() if v}
    g = 0
    for v in ints.values():
        g = math.gcd(g, v)
    ints = {j: v // g for j, v in ints.items()}
    entries = [[base.rnames[cols[j][0]], list(cols[j][1]), cf] for j, cf in sorted(ints.items())]
    out = {'description': f'uniform (P_n) certificate (free thetas, masses 1): the same S_N-orbit multipliers for every '
                          f'N = n - 1 >= {N0}; variables listed for N = 5 (indices 1..5)',
           'lines': 5, 'theta': 'independent variables t_lm (l < m)', 'variables': names5, 'equations': base.rnames,
           'orbit_multipliers': entries}
    json.dump(out, open(f'cert_uniform_N{N0}.json', 'w'), separators=(',', ':'))
    print(f'UNIFORM EXACT CERTIFICATE -> cert_uniform_N{N0}.json ({len(entries)} orbit multipliers, '
          f'max |c| {max(abs(v) for v in ints.values())})')

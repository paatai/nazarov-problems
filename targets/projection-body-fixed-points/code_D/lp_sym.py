"""S_3-symmetric LP certificate search.  Base equations K_0, D_0, L_01, C_01 (C_ij = A_i s_i - A_j s_j);
every base monomial multiplier m contributes sum_{pi in S_3} pi.(m * P_base) (C picks up the sign of the pair order).
Objective: minimize weighted L1 norm (weights per base equation, given as argv) -> sparse/simple certificate.

Usage: python3 lp_sym.py DEG wK wD wL wC [fixD]
  fixD=1 forces the D multiplier to be 2 A_0 (the value found before).
"""
import itertools
import json
import sys
import time
import numpy as np
import scipy.sparse as sps
from scipy.optimize import linprog
import sympy as sp
from sysd import I3, ORDERED, K_VARS, Cres, Kres, Lres, Dres, kap, a, z, d, W, A
from polyd import from_sympy, monomials_upto

DEG = int(sys.argv[1])
wts = [float(x) for x in sys.argv[2:6]] if len(sys.argv) >= 6 else [1, 1, 1, 1]
gens = K_VARS
nv = len(gens)
idx = {v: t for t, v in enumerate(gens)}


def perm_index_map(p):
    """variable index permutation for x -> p.x (variable with index i -> variable with index p[i])."""
    m = [0] * nv
    for i in I3:
        m[idx[kap[i]]] = idx[kap[p[i]]]
        m[idx[a[i]]] = idx[a[p[i]]]
        m[idx[z[i]]] = idx[z[p[i]]]
        m[idx[d[i]]] = idx[d[p[i]]]
    for (i, j) in ORDERED:
        m[idx[W[(i, j)]]] = idx[W[(p[i], p[j])]]
    return m


PERMS = list(itertools.permutations(I3))
PMAP = [perm_index_map(p) for p in PERMS]


def act(mono, pm):
    e = [0] * nv
    for t, ex in enumerate(mono):
        if ex:
            e[pm[t]] += ex
    return tuple(e)


base = {'K': Kres(0), 'D': Dres(0), 'L': Lres(0, 1), 'C': Cres(0, 1)}
Pb = {k: from_sympy(v, gens) for k, v in base.items()}
degs = {k: max(sum(m) for m in p) for k, p in Pb.items()}


def sign_C(p):
    # pi maps C_01 to C_{p0 p1}; as a multiple of the canonical C_{min,max} it has sign +1 iff p0 < p1
    return 1 if p[0] < p[1] else -1


cols = []
for key in ['K', 'D', 'L', 'C']:
    dm = DEG - (degs[key] - 2)
    for m in monomials_upto(nv, dm):
        cols.append((key, m))
row_index = {}
data, ri, ci = [], [], []
for col, (key, m) in enumerate(cols):
    contrib = {}
    for p, pm in zip(PERMS, PMAP):
        s = 1  # T_p(m * P_base) = T_p(m) * P_{p(base)} as polynomials; C_{p0 p1} already carries its sign
        for mp, cf in Pb[key].items():
            mm = act(tuple(x + y for x, y in zip(m, mp)), pm)
            contrib[mm] = contrib.get(mm, 0) + s * float(cf)
    for mm, v in contrib.items():
        if v == 0:
            continue
        if mm not in row_index:
            row_index[mm] = len(row_index)
        ri.append(row_index[mm]); ci.append(col); data.append(v)
M = sps.csr_matrix((data, (ri, ci)), shape=(len(row_index), len(cols)))
n = len(cols)
print('cols', n, 'rows', M.shape[0], 'nnz', M.nnz, flush=True)
norm = np.asarray(M.sum(axis=0)).ravel()
wvec = np.array([wts['KDLC'.index(k)] for k, m in cols])
Aub = sps.hstack([-M, M]).tocsr()
Aeq = [np.concatenate([norm, -norm])]
beq = [1.0]
if len(sys.argv) > 6 and sys.argv[6] == '1':
    # force D multiplier = t * 2 A_0 with free t: express as equality constraints on D-columns
    target = from_sympy(2 * A(0), gens)
    tvec = None
    # D columns: coefficient for monomial m equals target[m] * t ; implement by ratios to the constant term
    dcols = {m: c for c, (k, m) in enumerate(cols) if k == 'D'}
    c0 = dcols[tuple([0] * nv)]
    for m, c in dcols.items():
        row = np.zeros(2 * n)
        row[c] = 1; row[n + c] = -1
        row[c0] -= float(target.get(m, 0)) / float(target[tuple([0] * nv)])
        row[n + c0] += float(target.get(m, 0)) / float(target[tuple([0] * nv)])
        if m != tuple([0] * nv):
            Aeq.append(row); beq.append(0.0)
Aeq = np.array(Aeq)
t0 = time.time()
res = linprog(np.concatenate([wvec, wvec]), A_ub=Aub, b_ub=np.zeros(M.shape[0]), A_eq=Aeq, b_eq=beq,
              bounds=[(0, None)] * (2 * n), method='highs', options={'time_limit': 3000})
print('status', res.status, res.message, round(time.time() - t0, 1), 's')
if res.status != 0:
    sys.exit()
lam = res.x[:n] - res.x[n:]
u = None
out = {}
for col in np.where(np.abs(lam) > 1e-11)[0]:
    key, m = cols[col]
    out.setdefault(key, []).append((m, lam[col]))
# scale so that the D constant coefficient is 8 (as before) if present
d0 = [v for m, v in out.get('D', []) if sum(m) == 0]
scale = 8 / d0[0] if d0 else 1 / np.abs(lam).max()
from fractions import Fraction
expr = {}
for key, lst in out.items():
    e = 0
    for m, v in lst:
        cf = Fraction(v * scale).limit_denominator(240)
        mon = sp.Integer(1)
        for t, ex in enumerate(m):
            if ex:
                mon *= gens[t] ** ex
        e += sp.Rational(cf.numerator, cf.denominator) * mon
    expr[key] = e
    print(key, ':', sp.factor_terms(e))
json.dump({k: str(v) for k, v in expr.items()}, open(f'/tmp/lp_sym_deg{DEG}.json', 'w'), indent=1)

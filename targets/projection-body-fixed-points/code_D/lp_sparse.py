"""Sparse LP certificate: minimize sum |lambda| subject to M lambda >= 0, normalization; report structure.

Usage: python3 lp_sparse.py DEG eqset [allowed-multiplier-vars]
"""
import sys
import time
import json
import numpy as np
import scipy.sparse as sps
from scipy.optimize import linprog
from sysd import I3, ORDERED, K_VARS, Cres, Kres, Lres, Dres
from polyd import from_sympy, monomials_upto

DEG = int(sys.argv[1])
EQSET = sys.argv[2] if len(sys.argv) > 2 else 'all'
gens = K_VARS
nv = len(gens)
ALL = {'C01': Cres(0, 1), 'C02': Cres(0, 2), 'C12': Cres(1, 2)}
ALL.update({f'K{i}': Kres(i) for i in I3})
ALL.update({f'L{i}{j}': Lres(i, j) for (i, j) in ORDERED})
ALL.update({f'D{i}': Dres(i) for i in I3})
if EQSET == 'all':
    names = ['C01', 'C02'] + [f'K{i}' for i in I3] + [f'L{i}{j}' for (i, j) in ORDERED] + [f'D{i}' for i in I3]
else:
    names = [n for n in ALL if any(n.startswith(t) for t in EQSET.split(','))]
eqs = [ALL[n] for n in names]
print('equations used:', names)
P = [from_sympy(e, gens) for e in eqs]
degs = [max(sum(m) for m in p) for p in P]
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
        ri.append(row_index[mm]); ci.append(col); data.append(float(cf))
M = sps.csr_matrix((data, (ri, ci)), shape=(len(row_index), len(cols)))
n = len(cols)
norm = np.asarray(M.sum(axis=0)).ravel()
# variables: lam+ (n), lam- (n)
Aub = sps.hstack([-M, M]).tocsr()
Aeq = np.concatenate([norm, -norm])[None, :]
t0 = time.time()
res = linprog(np.ones(2 * n), A_ub=Aub, b_ub=np.zeros(M.shape[0]), A_eq=Aeq, b_eq=[1.0],
              bounds=[(0, None)] * (2 * n), method='highs', options={'time_limit': 3000})
print('status', res.status, res.message, round(time.time() - t0, 1), 's')
lam = res.x[:n] - res.x[n:]
nz = np.where(np.abs(lam) > 1e-10)[0]
print('nonzero multipliers', len(nz), 'L1', np.abs(lam).sum())
mons = {v: k for k, v in row_index.items()}
Q = M @ lam
print('Q min', Q.min(), 'n pos', int((Q > 1e-10).sum()))
out = []
for col in nz:
    r, m = cols[col]
    mon = '*'.join(f'{gens[t]}^{e}' if e > 1 else f'{gens[t]}' for t, e in enumerate(m) if e) or '1'
    out.append((names[r], mon, lam[col]))
out.sort()
for o in out:
    print(o)
json.dump({'deg': DEG, 'eqset': EQSET, 'mult': [(o[0], o[1], float(o[2])) for o in out]},
          open(f'/tmp/lp_sparse_deg{DEG}_{EQSET}.json', 'w'), indent=0)
qpos = [(mons[i], Q[i]) for i in np.where(Q > 1e-10)[0]]
print('first positive Q monomials:')
for m, v in sorted(qpos, key=lambda t: -t[1])[:40]:
    print('*'.join(f'{gens[t]}^{e}' if e > 1 else f'{gens[t]}' for t, e in enumerate(m) if e), v)

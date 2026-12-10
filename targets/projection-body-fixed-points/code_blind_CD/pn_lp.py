"""R5 extra: exact certificate search for the finite (P_n) system at a FIXED rational configuration.

Normalization: p_1 = e_1, p_2 = e_2, further p_m with rational coordinates, s_0 = s_i = 1 (by default).
Positive variables: a0, z3, d0 = zeta0 - a0, and for each i: b_i, g_i, t_i, r_i, y_i, e_i = mu_i - sum_{l != i} delta_il b_l
(e_i > 0 because mu_i >= sum_l |D_l | p_i^perp| + |Z | p_i^perp|), kappa_0..kappa_{n-1} (> 0 by the line equations).
c-free basis (as in R3): Dst_0 = D_0 - z3 E_0, Dst_m = D_m - y_m E_m, K_0 = A_0 - s_0 E_0, K_i = A_i - s_i E_i,
C_0i = E_i - E_0, and the 3(n-1) line equations.  LP: multipliers of degree <= DEG with sum_r lambda_r P_r = Q >= 0
coefficientwise and sum of coefficients of Q = 1; then rationalization and exact verification (sympy).
Usage: python3 pn_lp.py n DEG [p3x p3y ...]  e.g.  python3 pn_lp.py 4 2 3/5 4/5
"""
import sys
import time
import itertools
from fractions import Fraction
import numpy as np
import scipy.sparse as sps
from scipy.optimize import linprog
import sympy as sp
from pn_system import pn_system, symbols_for

n = int(sys.argv[1]); DEG = int(sys.argv[2])
m1 = n - 1
P = [(sp.Integer(1), sp.Integer(0)), (sp.Integer(0), sp.Integer(1))]
rest = [sp.Rational(x) for x in sys.argv[3:]]
for t in range(0, len(rest), 2):
    P.append((rest[t], rest[t + 1]))
assert len(P) == m1, 'need coordinates of p_3..p_{n-1}'
for (x, yv) in P:
    assert x**2 + yv**2 == 1
delta = [[abs(P[i][0] * P[l][1] - P[i][1] * P[l][0]) for l in range(m1)] for i in range(m1)]
s0, s = sp.Integer(1), [sp.Integer(1)] * m1

V = symbols_for(n)
d0 = sp.Symbol('d0'); ev = [sp.Symbol(f'e{i+1}') for i in range(m1)]
kap = [sp.Symbol(f'k{i}') for i in range(n)]
eq, aux = pn_system(n, s0, s, delta, V, kappa=kap)
sub = {V['zeta0']: d0 + V['a0']}
for i in range(m1):
    sub[V['mu'][i]] = ev[i] + sum(delta[i][l] * V['b'][l] for l in range(m1) if l != i)
eq = {kq: sp.expand(e.subs(sub, simultaneous=True)) for kq, e in eq.items()}
B = {}
B['Dst0'] = sp.expand(eq['D0'] - V['z3'] * eq['E0'])
B['K0'] = sp.expand(eq['A0'] - s0 * eq['E0'])
for i in range(m1):
    B[f'Dst{i+1}'] = sp.expand(eq[f'D{i+1}'] - V['y'][i] * eq[f'E{i+1}'])
    B[f'K{i+1}'] = sp.expand(eq[f'A{i+1}'] - s[i] * eq[f'E{i+1}'])
    B[f'C0{i+1}'] = sp.expand(eq[f'E{i+1}'] - eq['E0'])
for kq in eq:
    if kq.startswith('L'):
        B[kq] = eq[kq]
GENS = [V['a0'], V['z3'], d0] + [V[x][i] for x in ('b', 'g', 't', 'r', 'y') for i in range(m1)] + ev + kap
for kq, e in B.items():
    assert V['c'] not in e.free_symbols, kq
names = list(B)
nv = len(GENS)
print(f'n={n}, configuration p={P}, delta={delta}; {len(names)} basis polynomials in {nv} variables', flush=True)


def monomials(nvars, deg):
    out = []
    for dgr in range(deg + 1):
        for comb in itertools.combinations_with_replacement(range(nvars), dgr):
            m = [0] * nvars
            for c_ in comb:
                m[c_] += 1
            out.append(tuple(m))
    return out


pd = {}
for kq in names:
    Pq = sp.Poly(B[kq], *GENS)
    pd[kq] = [(m, float(cf)) for m, cf in zip(Pq.monoms(), Pq.coeffs())]
mons = monomials(nv, DEG)
cols = [(kq, m) for kq in names for m in mons]
rowidx = {}
I, J, Vv = [], [], []
t0 = time.time()
for jc, (kq, m) in enumerate(cols):
    for mon, cf in pd[kq]:
        prod = tuple(x + y for x, y in zip(m, mon))
        row = rowidx.setdefault(prod, len(rowidx))
        I.append(row); J.append(jc); Vv.append(cf)
M = sps.csr_matrix((Vv, (I, J)), shape=(len(rowidx), len(cols)))
nr, nc = M.shape
print(f'LP: {nc} multiplier coefficients, {nr} monomial rows (built in {time.time()-t0:.0f}s)', flush=True)
ones = np.asarray(M.sum(axis=0)).ravel()
import os
method = os.environ.get('PN_LP_METHOD', 'highs')
print('LP method:', method, flush=True)
res = linprog(np.ones(2 * nc), A_ub=sps.hstack([-M, M]).tocsr(), b_ub=np.zeros(nr),
              A_eq=np.concatenate([ones, -ones])[None, :], b_eq=[1.0], bounds=[(0, None)] * (2 * nc),
              method=method, options={'time_limit': 5400})
print('status', res.status, res.message, f'({time.time()-t0:.0f}s)', flush=True)
if res.status != 0:
    print('RESULT: no certificate found at this degree')
    sys.exit(0)
x = res.x[:nc] - res.x[nc:]
big = np.abs(x).max()
nz = [jc for jc in range(nc) if abs(x[jc]) > 1e-9 * big]
small = min(abs(x[jc]) for jc in nz)
mult = {kq: sp.Integer(0) for kq in names}
for jc in nz:
    kq, m = cols[jc]
    q = Fraction(x[jc] / small).limit_denominator(64)
    mon = sp.Integer(1)
    for g_, e_ in zip(GENS, m):
        mon *= g_**e_
    mult[kq] += sp.Rational(q.numerator, q.denominator) * mon
Q = sp.expand(sum(mult[kq] * B[kq] for kq in names))
cf = sp.Poly(Q, *GENS).coeffs() if Q != 0 else []
neg = [c_ for c_ in cf if c_ < 0]
ok = bool(cf) and not neg
tag = '_'.join(str(v).replace('/', 'o') for v in sys.argv[3:]) or 'std'
fname = f'pn_cert_n{n}_deg{DEG}_{tag}.txt' if ok else f'/tmp/FAILED_pn_cert_n{n}_deg{DEG}_{tag}.txt'
with open(fname, 'w') as f:
    f.write(('# EXACTLY VERIFIED' if ok else '# NOT A CERTIFICATE (exact verification failed)') +
            f' certificate for the (P_{n}) finite system, configuration p = {P}, s = 1; basis as in pn_lp.py\n')
    for kq in names:
        f.write(f'lambda[{kq}] = {sp.expand(mult[kq])}\n')
    f.write(f'# Q ({len(cf)} terms) =\n{Q}\n')
nterms = sum(len(sp.Add.make_args(sp.expand(mult[kq]))) for kq in names if mult[kq] != 0)
print(f'multiplier terms: {nterms}; Q terms: {len(cf)}; negative coefficients: {len(neg)}; '
      f'min coefficient: {min(cf) if cf else None}')
print('RESULT:', 'EXACTLY VERIFIED certificate' if ok else 'rationalization failed (not a certificate)', '->', fname)

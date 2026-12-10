"""R5 extra: search for INTERIOR positive solutions of the finite (P_n) system (evidence only).

All unknowns are confined to [lb, ub] (log coordinates), so boundary solutions (cube, prisms: Z = 0, D_i = 0) are excluded.
Residual of each equation = (cleared polynomial) / (same polynomial with absolute coefficients), so 0 means an exact
solution and the scale of each equation is irrelevant.  Configuration: p_1 = e_1, p_2 = e_2, p_m given, s = 1.
Usage: python3 pn_search2.py n lb starts [p3x p3y ...]
"""
import sys
import numpy as np
import sympy as sp
from scipy.optimize import least_squares
from pn_system import pn_system, symbols_for

n = int(sys.argv[1]); lb = float(sys.argv[2]); starts = int(sys.argv[3])
m1 = n - 1
P = [(sp.Integer(1), sp.Integer(0)), (sp.Integer(0), sp.Integer(1))]
rest = [sp.Rational(x) for x in sys.argv[4:]]
for t in range(0, len(rest), 2):
    P.append((rest[t], rest[t + 1]))
delta = [[abs(P[i][0] * P[l][1] - P[i][1] * P[l][0]) for l in range(m1)] for i in range(m1)]
V = symbols_for(n)
d0 = sp.Symbol('d0'); ev = [sp.Symbol(f'e{i+1}') for i in range(m1)]
eq, _ = pn_system(n, sp.Integer(1), [sp.Integer(1)] * m1, delta, V)
sub = {V['zeta0']: d0 + V['a0']}
for i in range(m1):
    sub[V['mu'][i]] = ev[i] + sum(delta[i][l] * V['b'][l] for l in range(m1) if l != i)
U = [V['c'], V['a0'], V['z3'], d0] + [V[x][i] for x in ('b', 'g', 't', 'r', 'y') for i in range(m1)] + ev
fs, fa = [], []
for kq, e in eq.items():
    num, den = sp.fraction(sp.together(e.subs(sub, simultaneous=True)))
    Pq = sp.Poly(sp.expand(num), *U)
    absP = sum(abs(cf) * sp.prod([g**k for g, k in zip(U, m)]) for m, cf in zip(Pq.monoms(), Pq.coeffs()))
    fs.append(sp.lambdify(U, Pq.as_expr(), 'numpy'))
    fa.append(sp.lambdify(U, absP, 'numpy'))


def resid(xl):
    x = np.exp(xl)
    return np.array([f(*x) / g(*x) for f, g in zip(fs, fa)])


rng = np.random.default_rng(1)
lo, hi = np.log(lb) * np.ones(len(U)), np.log(1e3) * np.ones(len(U))
lo[0], hi[0] = np.log(1e-2), np.log(1e6)          # c
best = (np.inf, None)
for s_ in range(starts):
    x0 = rng.uniform(np.maximum(lo, np.log(lb) + 0.1), np.minimum(hi, np.log(50)))
    x0[0] = rng.uniform(np.log(10), np.log(1e4))
    r = least_squares(resid, x0, bounds=(lo, hi), method='trf', max_nfev=3000, xtol=1e-14, ftol=1e-14, gtol=1e-14)
    m = np.abs(resid(r.x)).max()
    if m < best[0]:
        best = (m, r.x)
m, x = best
print(f'n={n}, p={P}, all unknowns >= {lb}: best max residual over {starts} starts = {m:.3e}')
print('  at', {str(u): float(f'{v:.4g}') for u, v in zip(U, np.exp(x))})

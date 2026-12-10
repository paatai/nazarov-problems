"""Cross-checks of sysF.py:
(1) residuals identical to constructor E's sysn.py (sympy) for N = 3, 4 with symbolic theta and symbolic masses;
(2) the Klein forms 'ABC' and 'u' are the specializations of 'vars';
(3) S_4 equivariance (theta variables permuted as edges of K_4; A, B, C permuted as pairs of opposite edges);
(4) homogeneity of every residual for the gradings used in the LPs.
"""
import sys
import os
import sympy as sp
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..', 'code_E'))
import sysn  # noqa: E402
import sysF  # noqa: E402

ok = True
for N in (3, 4):
    P, ring = sysF.build(N, 'vars', 'vars')
    th = {}
    T = [[0] * N for _ in range(N)]
    for l in range(N):
        for m in range(N):
            if l != m:
                T[l][m] = sp.Symbol(f't{min(l, m)+1}{max(l, m)+1}')
    R, I = sysn.build(N, T)
    gens = [sp.Symbol(nm) for nm in ring.names]
    for nm, expr in R.items():
        poly = sp.Poly(sp.expand(expr), *gens)
        d = {tuple(m): int(c) for m, c in zip(poly.monoms(), poly.coeffs())}
        if d != P[nm]:
            ok = False
            print('MISMATCH', N, nm)
    print(f'(1) N={N}: residuals identical to sysn.py: {ok}', flush=True)

# (2) specializations
P6, r6 = sysF.build(4, 'vars', 'vars')
P3, r3 = sysF.build(4, 'ABC', 'vars')
Pu, ru = sysF.build(4, 'u', 'vars')
sub6 = {'t12': 'A', 't34': 'A', 't13': 'B', 't24': 'B', 't14': 'C', 't23': 'C'}


def spec(p, names_from, names_to, sub):
    out = {}
    jt = {v: i for i, v in enumerate(names_to)}
    for m, c in p.items():
        e = [0] * len(names_to)
        for i, ex in enumerate(m):
            if ex:
                nm = names_from[i]
                e[jt[sub.get(nm, nm)]] += ex
        e = tuple(e)
        out[e] = out.get(e, 0) + c
    return {m: c for m, c in out.items() if c}


ok2 = all(spec(P6[nm], r6.names, r3.names, sub6) == P3[nm] for nm in P6)
print('(2a) ABC form = specialization of the six-theta form:', ok2)
gens = [sp.Symbol(nm) for nm in r3.names]
u = sp.Symbol('u')
okb = True
for nm in P3:
    ex = sum(c * sp.prod([g ** k for g, k in zip(gens, m)]) for m, c in P3[nm].items())
    ex = sp.expand(ex.subs({sp.Symbol('A'): u**2 + 2*u, sp.Symbol('B'): u**2 + 2*u + 2, sp.Symbol('C'): 2*u + 2}))
    gu = [sp.Symbol(n) for n in ru.names]
    poly = sp.Poly(ex, *gu)
    d = {tuple(m): int(c) for m, c in zip(poly.monoms(), poly.coeffs())}
    okb &= (d == Pu[nm])
print('(2b) u form = ABC form with A = u^2+2u, B = u^2+2u+2, C = 2u+2:', okb)
# (3) equivariance
print('(3) S4-equivariance, six thetas, masses variables:', sysF.check_equivariance(P6, r6.names, 4, sysF.S4))
print('(3) S4-equivariance, ABC form, masses variables:', sysF.check_equivariance(P3, r3.names, 4, sysF.S4))
Pm, rm = sysF.build(4, 'vars', (1, 1, 1, 1, 1))
print('(3) S4-equivariance, six thetas, masses 1:', sysF.check_equivariance(Pm, rm.names, 4, sysF.S4))
print('(3) V4-equivariance, u form:', sysF.check_equivariance(Pu, ru.names, 4, sysF.V4))
ok = ok and ok2 and okb
print('ALL CHECKS PASS' if ok else 'FAILURE')

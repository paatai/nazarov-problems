"""Hostile auditor E: symbolic checks of Lemma 1.1(c), Lemma 1.2, Lemma 5.0, Lemma 5.1 (Klein normal form) of constructor_E.md,
using the auditor's own residuals (hv_cert.geometry) with sympy symbols.  Imports nothing from code_E / code_D.
"""
import random
import math
import sympy as sp
from hv_cert import geometry, all_names


class RingSym:
    def __init__(self, subs=None):
        self.subs = subs or {}

    def var(self, name):
        return self.subs.get(name, sp.Symbol(name))


def resid(N, theta, subs=None):
    return {r: sp.expand(p) for r, p in geometry(RingSym(subs), N, theta)['P'].items()}


ok_all = True


def report(name, ok):
    global ok_all
    ok_all &= bool(ok)
    print(f'{name}: {bool(ok)}')


# ---------------------------------------------------------------- Lemma 1.2 / Lemma 5.0 (rescaling)
def rescale_check(N, Theta):
    rho = sp.symbols(f'rho1:{N+1}', positive=True)
    theta = [[Theta[l][m] / (rho[l] * rho[m]) if l != m else 0 for m in range(N)] for l in range(N)]
    subs = {}
    for l in range(N):
        r = rho[l]
        subs[f's{l+1}'] = r * sp.Symbol(f'S{l+1}')
        subs[f'x{l+1}'] = sp.Symbol(f'X{l+1}') / r
        subs[f'y{l+1}'] = sp.Symbol(f'Y{l+1}') / r
        subs[f'w{l+1}'] = r * sp.Symbol(f'W{l+1}')
        subs[f'a{l+1}'] = r * sp.Symbol(f'A{l+1}')
        subs[f'e{l+1}'] = sp.Symbol(f'E{l+1}') / r
        subs[f'k{l+1}'] = sp.Symbol(f'K{l+1}') / r
    lhs = resid(N, theta, subs)
    new = {f's{l+1}': sp.Symbol(f'S{l+1}') for l in range(N)}
    new.update({f'x{l+1}': sp.Symbol(f'X{l+1}') for l in range(N)})
    new.update({f'y{l+1}': sp.Symbol(f'Y{l+1}') for l in range(N)})
    new.update({f'w{l+1}': sp.Symbol(f'W{l+1}') for l in range(N)})
    new.update({f'a{l+1}': sp.Symbol(f'A{l+1}') for l in range(N)})
    new.update({f'e{l+1}': sp.Symbol(f'E{l+1}') for l in range(N)})
    new.update({f'k{l+1}': sp.Symbol(f'K{l+1}') for l in range(N)})
    rhs = resid(N, Theta, new)
    factors = {}
    good = True
    for r in lhs:
        q = sp.factor(sp.cancel(lhs[r] / rhs[r]))
        is_mono = q.free_symbols <= set(rho) and sp.Poly(sp.numer(q), *rho).is_monomial and sp.Poly(sp.denom(q), *rho).is_monomial
        good &= bool(is_mono)
        factors[r] = q
    return good, factors


good, fac = rescale_check(3, [[sp.Integer(1) if l != m else 0 for m in range(3)] for l in range(3)])
report('Lemma 1.2 (N=3, theta_lm = 1/(rho_l rho_m)): every residual = rho-monomial * residual of the theta==1 system', good)
print('   factors:', {r: str(f) for r, f in sorted(fac.items())})
Th = sp.symbols('T12 T13 T14 T23 T24 T34', positive=True)
T = [[0, Th[0], Th[1], Th[2]], [Th[0], 0, Th[3], Th[4]], [Th[1], Th[3], 0, Th[5]], [Th[2], Th[4], Th[5], 0]]
good, fac = rescale_check(4, T)
report('Lemma 5.0 (N=4, symbolic Theta, theta = Theta/(rho_l rho_m)): every residual = rho-monomial * Theta-residual', good)
# explicit rho for three lines
t12, t13, t23 = sp.symbols('t12 t13 t23', positive=True)
r1, r2, r3 = sp.sqrt(t23 / (t12 * t13)), sp.sqrt(t13 / (t12 * t23)), sp.sqrt(t12 / (t13 * t23))
report('rho_1^2 = theta23/(theta12 theta13) (cyclic) gives theta_lm rho_l rho_m = 1',
       all(sp.simplify(e) == 1 for e in (t12 * r1 * r2, t13 * r1 * r3, t23 * r2 * r3)))

# ---------------------------------------------------------------- Lemma 1.1(c): kappa-forms of the line equations
for label, theta in [('theta==1', [[1] * 3 for _ in range(3)]),
                     ('symbolic theta', [[0, t12, t13], [t12, 0, t23], [t13, t23, 0]])]:
    G = geometry(RingSym(), 3, theta)
    k0, k = sp.Symbol('k0'), [sp.Symbol(f'k{l+1}') for l in range(3)]
    res = True
    counts = []
    for l in range(3):
        x, w, v = sp.Symbol(f'x{l+1}'), sp.Symbol(f'w{l+1}'), sp.Symbol(f'v{l+1}')
        for name, kap, unk, needle in ((f'L0_{l+1}', k0, x, f'e{l+1}'), (f'Lp{l+1}', k[l], w, 'd0'), (f'Le{l+1}', k[l], v, f'e{l+1}')):
            Pr = sp.expand(G['P'][name])
            # residual = kappa*unk - P  => P = kappa*unk - residual
            P = sp.expand(kap * unk - Pr)
            poly = sp.Poly(P, *sorted(P.free_symbols, key=str))
            nonneg = all(c > 0 for c in poly.coeffs()) if label == 'theta==1' else \
                all(sp.Poly(c, t12, t13, t23).coeffs() and all(cc > 0 for cc in sp.Poly(c, t12, t13, t23).coeffs())
                    for c in sp.Poly(P, *[s for s in P.free_symbols if str(s)[0] != 't']).coeffs())
            has = sp.Symbol(needle) in P.free_symbols
            nok = kap not in P.free_symbols
            res &= nonneg and has and nok
            counts.append((name, len(sp.Add.make_args(P))))
    report(f'Lemma 1.1(c) [{label}]: each line equation is kappa*unknown = P, P with positive coefficients, free of kappa, containing e_l (L0, Le) or d0 (Lp)', res)
    print('   number of terms of P:', counts[:3])

# ---------------------------------------------------------------- Lemma 5.1: Klein normal form
u = sp.Symbol('u', positive=True)
A, B, C = u**2 + 2 * u, u**2 + 2 * u + 2, 2 * u + 2
report('B^2 = A^2 + C^2', sp.expand(B**2 - A**2 - C**2) == 0)
report('A/B = 1 - 2/(u^2+2u+2), strictly increasing from 0 to 1 on (0, oo)',
       sp.simplify(A / B - (1 - 2 / B)) == 0 and sp.limit(A / B, u, 0) == 0 and sp.limit(A / B, u, sp.oo) == 1
       and sp.simplify(sp.diff(A / B, u) - 4 * (u + 1) / B**2) == 0)
report('A <= C iff u <= sqrt(2)', sp.solve(sp.Eq(A, C), u) == [sp.sqrt(2)])
vals = {}
for uu in [sp.Rational(1, 10), sp.Rational(1, 4), sp.Rational(1, 2), sp.Integer(1), sp.Rational(4, 3)]:
    a_, b_, c_ = (e.subs(u, uu) for e in (A, B, C))
    q = sp.denom(uu)**2
    vals[str(uu)] = ((q * a_, q * b_, q * c_), (a_ / b_)**2)
print('   (q^2 A, q^2 B, q^2 C) and cross-ratio (A/B)^2:', {k: (tuple(int(t) for t in v[0]), str(v[1])) for k, v in vals.items()})
report('slice matrices of constructor E: (21,221,220), (9,41,40), (5,13,12), (3,5,4), (40,58,42); cross-ratios 441/48841, 81/1681, 25/169, 9/25, 400/841',
       [tuple(int(t) for t in vals[k][0]) for k in ['1/10', '1/4', '1/2', '1', '4/3']] ==
       [(21, 221, 220), (9, 41, 40), (5, 13, 12), (3, 5, 4), (40, 58, 42)] and
       [vals[k][1] for k in ['1/10', '1/4', '1/2', '1', '4/3']] ==
       [sp.Rational(441, 48841), sp.Rational(81, 1681), sp.Rational(25, 169), sp.Rational(9, 25), sp.Rational(400, 841)])
# Ptolemy on random angles: theta13 theta24 = theta12 theta34 + theta14 theta23 for phi_1 < ... < phi_4 in [0, pi)
rng = random.Random(5)
worst = 0.0
for _ in range(10000):
    ph = sorted(rng.uniform(0, math.pi) for _ in range(4))
    th = lambda i, j: abs(math.sin(ph[i] - ph[j]))
    worst = max(worst, abs(th(0, 2) * th(1, 3) - th(0, 1) * th(2, 3) - th(0, 3) * th(1, 2)))
report(f'Ptolemy identity for sorted line angles (10^4 random samples, max error {worst:.1e})', worst < 1e-12)
# rotation of the cyclic order swaps alpha and gamma
ph = sorted(rng.uniform(0, math.pi) for _ in range(4))
th = lambda P, i, j: abs(math.sin(P[i] - P[j]))
P2 = ph[1:] + [ph[0] + math.pi]
al, ga = th(ph, 0, 1) * th(ph, 2, 3), th(ph, 0, 3) * th(ph, 1, 2)
al2, ga2 = th(P2, 0, 1) * th(P2, 2, 3), th(P2, 0, 3) * th(P2, 1, 2)
report('cyclic relabelling swaps theta12*theta34 and theta14*theta23', abs(al - ga2) < 1e-12 and abs(ga - al2) < 1e-12)
# V4-equivariance of the Theta(u) system (auditor's residuals, symbolic u)
ThU = [[0, A, B, C], [A, 0, C, B], [B, C, 0, A], [C, B, A, 0]]
Pu = resid(4, ThU)
names = all_names(4)
perms = {'(12)(34)': [1, 0, 3, 2], '(13)(24)': [2, 3, 0, 1], '(14)(23)': [3, 2, 1, 0]}
eq_ok = True
for gname, g in perms.items():
    sub = {}
    for nm in names:
        if nm[-1].isdigit() and nm not in ('k0', 'a0', 'd0', 'z3') and not nm.startswith('L'):
            base, idx = nm.rstrip('0123456789'), int(nm[len(nm.rstrip('0123456789')):])
            sub[sp.Symbol(nm)] = sp.Symbol(f'{base}{g[idx-1]+1}')
    for r, p in Pu.items():
        rb = r.rstrip('0123456789')
        if r in ('At0', 'D0'):
            r2 = r
        else:
            idx = int(r[len(rb):])
            r2 = f'{rb}{g[idx-1]+1}'
        eq_ok &= sp.expand(p.xreplace(sub) - Pu[r2]) == 0
report('Theta(u) system invariant under V4 (residual r maps to residual g(r)), symbolic u', eq_ok)
print('ALL LEMMA CHECKS PASS' if ok_all else 'SOME LEMMA CHECK FAILED')

"""Exact checks of sysn.py (constructor_E.md, section 1).

(1) sysn.build agrees with constructor D's code_D/pn_system.build (up to the sign convention of each residual) for
    N = 2, 3, 4 with random rational theta and symbolic masses.
(2) Rescaling identity: with theta_lm = 1/(rho_l rho_m) (rho symbolic) and
        s_l = rho_l S_l, x_l = X_l/rho_l, y_l = Y_l/rho_l, w_l = rho_l W_l, a_l = rho_l A~_l, e_l = E~_l/rho_l, k_l = K_l/rho_l
    (all other unknowns unchanged), every residual equals a monomial in rho times the theta == 1 residual in the new
    variables.  Hence the system for ANY three (or N) distinct lines is equivalent to the theta == 1 system.
(3) Prisms (Z = 0, D_l = 0) solve the theta == 1 system for N = 3 identically in a0, x_l and the masses.
(4) Each line condition has the form kappa * (unknown) = P with P a polynomial with nonnegative coefficients (in all
    unknowns and masses) containing d0 or an e_l; so kappa_0, kappa_l > 0 on positive solutions.
"""
import os
import sys
import random
import sympy as sp

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import sysn  # noqa: E402

sys.path.insert(0, os.path.join(HERE, '..', 'code_D'))
import pn_system  # noqa: E402

rng = random.Random(2026)
ok_all = True


def rand_theta(N):
    T = [[0] * N for _ in range(N)]
    for l in range(N):
        for m in range(l + 1, N):
            T[l][m] = T[m][l] = sp.Rational(rng.randint(1, 60), rng.randint(1, 60))
    return T


# (1) agreement with D's builder
for N in (2, 3, 4):
    T = rand_theta(N)
    Rm, Im = sysn.build(N, T)
    Rd, VARS, Id = pn_system.build(N, T)
    V = Im['V']
    sub = {Id['k0']: V['k0'], Id['a0']: V['a0'], Id['d0']: V['d0'], Id['z3']: V['z3'], Id['sq']: V['sq']}
    for l in range(N):
        sub.update({Id['k'][l]: V['k'][l], Id['x'][l]: V['x'][l], Id['y'][l]: V['y'][l], Id['a'][l]: V['a'][l],
                    Id['w'][l]: V['w'][l], Id['v'][l]: V['v'][l], Id['dl'][l]: V['e'][l], Id['s'][l]: V['s'][l]})
    good = True
    for key in Rm:
        rd = sp.expand(Rd[key].subs(sub, simultaneous=True))
        if sp.expand(Rm[key] - rd) == 0:
            continue
        if sp.expand(Rm[key] + rd) == 0:
            continue
        good = False
        print('  mismatch', N, key)
    print(f'(1) N={N}: sysn == +-pn_system for all {len(Rm)} residuals: {good}')
    ok_all &= good

# (2) rescaling identity
for N in (3, 4):
    rho = sp.symbols(f'rho1:{N+1}', positive=True)
    T = [[0 if l == m else 1 / (rho[l] * rho[m]) for m in range(N)] for l in range(N)]
    R, I = sysn.build(N, T)
    R1, I1 = sysn.build(N, sysn.theta_ones(N))
    V = I['V']
    sub = {}
    for l in range(N):
        sub[V['s'][l]] = rho[l] * V['s'][l]
        sub[V['x'][l]] = V['x'][l] / rho[l]
        sub[V['y'][l]] = V['y'][l] / rho[l]
        sub[V['w'][l]] = rho[l] * V['w'][l]
        sub[V['a'][l]] = rho[l] * V['a'][l]
        sub[V['e'][l]] = V['e'][l] / rho[l]
        sub[V['k'][l]] = V['k'][l] / rho[l]
    good = True
    for key in R:
        q = sp.factor(sp.together(R[key].subs(sub, simultaneous=True) / R1[key]))
        if q.free_symbols - set(rho):
            good = False
            print('  not a rho-monomial:', key, q)
        else:
            num, den = sp.fraction(q)
            if not (sp.Poly(num, *rho).is_monomial and sp.Poly(den, *rho).is_monomial):
                good = False
                print('  not a rho-monomial:', key, q)
    print(f'(2) N={N}: every residual = rho-monomial * (theta==1 residual): {good}')
    ok_all &= good

# (3) prisms
N = 3
R, I = sysn.build(N, sysn.theta_ones(N))
V = I['V']
zero = {V['d0']: 0, V['z3']: 0}
for l in range(N):
    zero.update({V['y'][l]: 0, V['a'][l]: 0, V['w'][l]: 0, V['v'][l]: 0, V['e'][l]: 0})
A0 = I['A0'].subs(zero)
cval = 16 * V['sq'] * A0
sub = dict(zero)
sub[V['k0']] = sp.together(cval / (4 * A0) - 4 * I['H0'].subs(zero))
for l in range(N):
    sub[V['k'][l]] = sp.together(cval / (4 * I['A'][l].subs(zero)) - 4 * I['H'][l].subs(zero))
good = all(sp.simplify(sp.together(R[key].subs(sub, simultaneous=True))) == 0 for key in R)
print(f'(3) prisms over C_0 + zonogon solve all {len(R)} equations (theta==1, symbolic masses): {good};'
      f' kappa_0 = {sp.simplify(sub[V["k0"]])}')
ok_all &= good

# (4) kappa-forms
allv = sysn.body_vars(V) + [V['sq'], *V['s']]
good = True
for key in R:
    if not key.startswith('L'):
        continue
    l = int(key[-1]) - 1
    kv, var = {'L0': (V['k0'], V['x'][l]), 'Lp': (V['k'][l], V['w'][l]), 'Le': (V['k'][l], V['v'][l])}[key[:2]]
    P = sp.expand(kv * var - R[key])
    poly = sp.Poly(P, *allv)
    neg = [m for m, cf in poly.terms() if cf < 0]
    has_d = any(sp.Poly(P, d).degree() > 0 for d in [V['d0'], *V['e']])
    g = (not neg) and (kv not in P.free_symbols) and has_d
    good &= g
    print(f'    {key:5s}: kappa*var = P, P has {len(poly.terms())} terms, negative {len(neg)}, contains d0/e: {has_d}')
print(f'(4) kappa-forms with nonnegative P containing a d: {good}')
ok_all &= good
print('ALL CHECKS PASS' if ok_all else 'SOME CHECK FAILED')

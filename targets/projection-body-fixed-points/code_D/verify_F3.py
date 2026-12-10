"""Stand-alone EXACT verification of the Lemma F3 certificate (constructor_D.md, section 4).

Self-contained (only sympy and the standard library; does not import the other code_D modules). It
 (1) builds constructor C's twelve conditions (A_i), (L_ij), (D_i) of Prop. 2.2 (s_i = 1) in the original variables
     c, a_i, w^i_j, z_i, d_i (zeta_i = a_i + d_i), exactly as displayed in constructor_C.md;
 (2) builds the kappa-form polynomials C_ij, K_i, L_ij, D''_i in the variables kappa_i, a_i, w^i_j, z_i, d_i and checks
     that under kappa_i := c/(4A_i) - 4H_i they coincide with C's conditions (C_ij becomes 0);
 (3) builds the multipliers from the closed formulas of section 4 and checks that they equal those stored in
     cert_F3.json;
 (4) expands  Q := sum_r lambda_r P_r  and checks that every coefficient of Q is a nonnegative rational, Q != 0,
     and that Q equals the list stored in cert_F3.json;
 (5) re-checks the identity  sum_r lambda_r P_r = Q  at 200 random rational points with exact Fractions.
Run:  python3 verify_F3.py      (about 10 s)
"""
import json
import os
import random
from fractions import Fraction as Fr
import sympy as sp

HERE = os.path.dirname(os.path.abspath(__file__))
I3 = (0, 1, 2)
PAIRS = [(i, j) for i in I3 for j in I3 if i != j]
c = sp.Symbol('c')
k = sp.symbols('k0:3')
a = sp.symbols('a0:3')
z = sp.symbols('z0:3')
d = sp.symbols('d0:3')
w = {(i, j): sp.Symbol(f'w{i}{j}') for (i, j) in PAIRS}
KV = list(k) + list(a) + [w[p] for p in [(0, 1), (0, 2), (1, 0), (1, 2), (2, 0), (2, 1)]] + list(z) + list(d)


def oth(i):
    return [x for x in I3 if x != i]


def A(i):
    j, l = oth(i)
    return a[i] + 4 * w[(i, j)] + 4 * w[(i, l)] + 4


def H(i):
    j, l = oth(i)
    return z[i] + w[(j, i)] + w[(l, i)] + 1


def nu(i, j):
    return z[j] + w[(i, j)]


def zeta(i):
    return a[i] + d[i]


# ---- (1) constructor C's conditions, residuals "LHS - RHS" as displayed in constructor_C.md Prop. 2.2 ----
def sigC(i):
    return c / (4 * A(i))


def kapC(i):
    return sigC(i) - 4 * H(i)


def condA(i):
    j, l = oth(i)
    return c - (16 * zeta(i) + 16 * (A(j) * nu(i, j) + A(l) * nu(i, l)) + 4 * A(j) * A(l))


def condL(i, j):
    l = 3 - i - j
    return kapC(i) * w[(i, j)] - (d[l] + 4 * w[(j, i)] * nu(l, j) + 4 * z[j])


def condD(i):
    j, l = oth(i)
    s = sigC(i)
    return c * z[i] - (s ** 2 * a[i] - 16 * zeta(i) + 16 * s * (nu(l, i) * w[(i, j)] + nu(j, i) * w[(i, l)])
                       + 64 * nu(l, i) * nu(j, i))


# ---- (2) kappa-form ----
def sig(i):
    return k[i] + 4 * H(i)


def P_C(i, j):
    return A(i) * sig(i) - A(j) * sig(j)


def P_K(i):
    j, l = oth(i)
    return 16 * zeta(i) + 16 * (A(j) * nu(i, j) + A(l) * nu(i, l)) + 4 * A(j) * A(l) - 4 * A(i) * sig(i)


def P_L(i, j):
    l = 3 - i - j
    return k[i] * w[(i, j)] - d[l] - 4 * z[j] * (1 + w[(j, i)]) - 4 * w[(j, i)] * w[(l, j)]


def P_D(i):
    j, l = oth(i)
    s = sig(i)
    return (a[i] * (s ** 2 - 16) + 16 * s * (w[(l, i)] * w[(i, j)] + w[(j, i)] * w[(i, l)]) + 64 * w[(l, i)] * w[(j, i)]
            - 16 * d[i] - z[i] * (16 * k[i] + 64 + 4 * a[i] * s))


sub = {k[i]: kapC(i) for i in I3}
ok2 = True
for i in I3:
    ok2 &= sp.simplify(sp.together(P_K(i).subs(sub) + condA(i))) == 0
    ok2 &= sp.simplify(sp.together(P_D(i).subs(sub) + condD(i))) == 0
for (i, j) in PAIRS:
    ok2 &= sp.simplify(sp.together(P_L(i, j).subs(sub) - condL(i, j))) == 0
for (i, j) in [(0, 1), (0, 2), (1, 2)]:
    ok2 &= sp.simplify(sp.together(P_C(i, j).subs(sub))) == 0
print('(2) kappa-form = C\'s conditions under kappa_i = c/(4A_i) - 4H_i  [K=-A, L=L, D=-D, C=0]:', ok2)


# ---- (3) multipliers from the closed formulas ----
S_plus = w[(0, 1)] + w[(1, 2)] + w[(2, 0)]
S_minus = w[(1, 0)] + w[(2, 1)] + w[(0, 2)]


def S(i, j):
    return S_plus if (j - i) % 3 == 1 else S_minus


lam = {}
for i in I3:
    lam[f'D{i}'] = 4 * A(i)
    j, l = oth(i)
    t = 4 * d[i] + 2 * a[i] * (w[(j, i)] + w[(l, i)])
    for (p, q) in [(j, l), (l, j)]:
        t += a[p] * (k[p] / 2 + 2 * H(p) + 2) - 2 * (k[p] + 4) * w[(p, q)]
    lam[f'K{i}'] = t
for (i, j) in PAIRS:
    l = 3 - i - j
    lam[f'L{i}{j}'] = 8 * (4 * d[l] - A(j) * k[j] - 16 * (1 + S(i, j)))
for (i, j) in [(0, 1), (0, 2), (1, 2)]:
    l = 3 - i - j
    lam[f'C{i}{j}'] = 2 * (a[j] * (sig(j) + 4 + 4 * w[(i, l)]) - a[i] * (sig(i) + 4 + 4 * w[(j, l)])
                           + 4 * (d[i] - d[j]) + 4 * k[l] * (w[(l, i)] - w[(l, j)])
                           + 16 * (w[(i, j)] * w[(j, l)] - w[(j, i)] * w[(i, l)]) + 16 * (w[(i, l)] - w[(j, l)]))
cert = json.load(open(os.path.join(HERE, 'cert_F3.json')))
loc = {str(v): v for v in KV}
ok3 = all(sp.expand(lam[n] - sp.sympify(cert['multipliers'][n], locals=loc)) == 0 for n in lam) and \
    set(lam) == set(cert['multipliers'])
print('(3) closed-form multipliers agree with cert_F3.json:', ok3)

# ---- (4) expansion ----
P = {f'D{i}': P_D(i) for i in I3}
P.update({f'K{i}': P_K(i) for i in I3})
P.update({f'L{i}{j}': P_L(i, j) for (i, j) in PAIRS})
P.update({f'C{i}{j}': P_C(i, j) for (i, j) in [(0, 1), (0, 2), (1, 2)]})
Q = sp.Poly(sp.expand(sum(lam[n] * P[n] for n in P)), *KV)
coeffs = Q.coeffs()
ok4 = all(cf >= 0 for cf in coeffs) and len(coeffs) > 0
stored = {tuple(m): sp.Rational(cf) for m, cf in cert['Q_terms']}
ok4b = stored == {tuple(m): cf for m, cf in zip(Q.monoms(), coeffs)}
print('(4) Q = sum lambda_r P_r: %d terms, total degree %d, min coeff %s, all >= 0: %s; equals stored Q: %s'
      % (len(coeffs), Q.total_degree(), min(coeffs), ok4, ok4b))

# ---- (5) random exact evaluations ----
random.seed(12345)


def terms(expr):
    p = sp.Poly(sp.expand(expr), *KV)
    return [(m, Fr(int(cf.p), int(cf.q))) for m, cf in zip(p.monoms(), p.coeffs())]


def ev(tl, vals):
    tot = Fr(0)
    for m, cf in tl:
        t = cf
        for v, e in zip(vals, m):
            if e:
                t *= v ** e
        tot += t
    return tot


lamT = {n: terms(lam[n]) for n in P}
PT = {n: terms(P[n]) for n in P}
Qterms = [(m, Fr(int(cf.p), int(cf.q))) for m, cf in stored.items()]
ok5 = True
for trial in range(200):
    vals = [Fr(random.randint(-60, 60), random.randint(1, 13)) for _ in KV]
    lhs = sum(ev(lamT[n], vals) * ev(PT[n], vals) for n in P)
    ok5 &= (lhs == ev(Qterms, vals))
print('(5) identity at 200 random rational points (exact):', ok5)
print('VERIFIED' if (ok2 and ok3 and ok4 and ok4b and ok5) else 'NOT VERIFIED')

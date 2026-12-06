"""Hostile audit: exact algebra for the claimed maximizer and the constant kappa.

Independent of constructor_A's sigma(t): we compute the common root s of the two critical equations by Euclid's
algorithm in Q(T)[s], T = t* (root of p6), and the minimal polynomial of kappa by linear algebra in the basis
1, T, ..., T^5.  We also verify the identities used by our own certificate (certify_F.py):
   D(t*) = D'(t*) = 0, where D(t) = 96 kappa a(t) - b(t)^2 and alpha(s,t) = a(t) s^2 + b(t) s + 24 kappa is the
   numerator kappa*Den - Num of kappa - J(s,t,0) (Den > 0).
Galois group: Dedekind factorization patterns mod primes + transitivity.
"""
import sympy as sp

s, t, c, k, T, tau = sp.symbols('s t c k T tau')

J = -(3 * c ** 2 - 4 * c * s * t + 6 * c * s - 4 * c + s ** 2 * t ** 4 - 4 * s ** 2 * t + 3 * s ** 2 + 4 * s * t ** 3 - 4 * s) / (
    12 * (1 + s * t) * (2 - c - s * (1 - t) ** 2))
Num = -(3 * c ** 2 - 4 * c * s * t + 6 * c * s - 4 * c + s ** 2 * t ** 4 - 4 * s ** 2 * t + 3 * s ** 2 + 4 * s * t ** 3 - 4 * s)
Den = 12 * (1 + s * t) * (2 - c - s * (1 - t) ** 2)
J0 = J.subs(c, 0)

p6 = sp.Poly(T ** 6 + 2 * T ** 5 + 8 * T ** 4 + 6 * T ** 3 + 7 * T ** 2 + 16 * T - 4, T)
print("p6 irreducible over Q:", p6.is_irreducible)
print("real roots of p6:", [sp.N(r, 20) for r in sp.real_roots(p6)])
print("roots of p6 in (0,1):", p6.count_roots(0, 1))


def red(expr):
    """reduce a polynomial expression in T modulo p6"""
    return sp.Poly(sp.expand(expr), T).rem(p6)


def inv(pol):
    """inverse in Q[T]/p6"""
    g, a_, b_ = sp.Poly(pol, T).gcdex(p6) if False else (None, None, None)
    s_, t_, h = sp.gcdex(sp.Poly(pol, T).as_expr(), p6.as_expr(), T)
    assert sp.simplify(h - 1) == 0
    return sp.Poly(s_, T).rem(p6)


# critical equations (own derivation)
n0, d0 = sp.fraction(sp.together(J0))
Ns = sp.factor(sp.diff(n0, s) * d0 - n0 * sp.diff(d0, s))
Nt = sp.factor(sp.diff(n0, t) * d0 - n0 * sp.diff(d0, t))
print("numerator of dJ0/ds factors:", Ns)
print("numerator of dJ0/dt factors:", Nt)
# keep the nontrivial factors (polynomials in s of degree >= 2)
fs = [f for f, e in sp.factor_list(Ns)[1] if sp.degree(f, s) >= 2]
ft = [f for f, e in sp.factor_list(Nt)[1] if sp.degree(f, s) >= 2]
assert len(fs) == 1 and len(ft) == 1
Es, Et = fs[0], ft[0]
R = sp.factor(sp.resultant(Es, Et, s))
print("Res_s(Es, Et) =", R)

# Euclid in Q(T)[s]: Et mod Es -> linear in s -> common root s = -r0/r1
EsT = sp.Poly(Es.subs(t, T), s)
EtT = sp.Poly(Et.subs(t, T), s)
# pseudo-remainder (coefficients polynomials in T), then reduce mod p6
prem = sp.prem(EtT.as_expr(), EsT.as_expr(), s)
pr = sp.Poly(prem, s)
assert pr.degree() == 1
r1 = red(pr.coeff_monomial(s))
r0 = red(pr.coeff_monomial(1))
assert not r1.is_zero
s_star = (-r0 * inv(r1)).rem(p6)
print("common root s*(T) mod p6 =", s_star.as_expr())
sigma_claimed = sp.Poly(T ** 5 / 36 - T ** 4 / 12 + 5 * T ** 3 / 36 - 19 * T ** 2 / 36 + sp.Rational(4, 3) * T + sp.Rational(7, 9), T)
print("agrees with constructor's sigma(T):", (s_star - sigma_claimed).rem(p6).is_zero)
# both critical equations vanish
for name, E in (("Es", Es), ("Et", Et)):
    v = red(E.subs({s: s_star.as_expr(), t: T}))
    print("  %s(s*,t*) == 0 in Q(t*):" % name, v.is_zero)
# the other root of Es(., t*) is not a root of Et (so the interior critical point is unique)
tstar = [r for r in sp.Poly(p6.as_expr(), T).nroots(n=50) if r.is_real and 0 < r < 1][0]
Es_t = sp.Poly(Es.subs(t, tstar), s)
roots_s = Es_t.nroots(n=40)
print("roots of Es(., t*):", roots_s, " Et at them:", [sp.N(Et.subs({t: tstar, s: r}), 10) for r in roots_s])

# kappa in Q(t*)
nk, dk = sp.fraction(sp.together(J0.subs({s: s_star.as_expr(), t: T})))
kap = (red(nk) * inv(red(dk))).rem(p6)
print("kappa(T) mod p6 =", kap.as_expr())
# minimal polynomial by linear algebra on powers
pows = [sp.Poly(1, T)]
for j in range(6):
    pows.append((pows[-1] * kap).rem(p6))
Mtx = sp.Matrix([[pw.coeff_monomial(T ** i) for pw in pows] for i in range(6)])  # 6 x 7
ns = Mtx.nullspace()
assert len(ns) == 1
v = ns[0]
v = v / sp.gcd(list(v)) if all(x.is_Rational for x in v) else v
lcm = sp.ilcm(*[sp.fraction(x)[1] for x in v])
v = [sp.Integer(x * lcm) for x in v]
g = sp.igcd(*v)
v = [x / g for x in v]
if v[-1] < 0:
    v = [-x for x in v]
minpoly = sum(v[j] * k ** j for j in range(7))
print("minimal polynomial of kappa (own linear algebra):", sp.expand(minpoly))
claimed = 360 * k ** 6 + 1992 * k ** 5 + 3876 * k ** 4 - 1890 * k ** 3 + 129 * k ** 2 + 34 * k - 3
print("equals the claimed sextic:", sp.expand(minpoly - claimed) == 0)


def minpoly_in_field(elem, var):
    pw = [sp.Poly(1, T)]
    for j in range(6):
        pw.append((pw[-1] * elem).rem(p6))
    Mt = sp.Matrix([[q.coeff_monomial(T ** i) for q in pw] for i in range(6)])
    v = Mt.nullspace()[0]
    den = sp.ilcm(*[sp.fraction(z)[1] for z in v])
    v = [sp.Integer(z * den) for z in v]
    g = sp.igcd(*v)
    v = [z / g for z in v]
    if v[-1] < 0:
        v = [-z for z in v]
    return sp.expand(sum(v[j] * var ** j for j in range(7)))


Svar = sp.symbols('S')
mp_s = minpoly_in_field(s_star, Svar)
mp_a = minpoly_in_field((sp.Poly(1, T) - s_star * sp.Poly(1 - T, T)).rem(p6), Svar)
print("minpoly of s*:", mp_s, "; claimed 6S^6-10S^5-36S^4+136S^3-103S^2+12S-8:",
      sp.expand(mp_s - (6 * Svar ** 6 - 10 * Svar ** 5 - 36 * Svar ** 4 + 136 * Svar ** 3 - 103 * Svar ** 2 + 12 * Svar - 8)) == 0)
print("minpoly of a* = 1 - s*(1-t*):", mp_a, "; claimed a^6-6a^5-19a^4-34a^3+27a^2-20a+3:",
      sp.expand(mp_a - (Svar ** 6 - 6 * Svar ** 5 - 19 * Svar ** 4 - 34 * Svar ** 3 + 27 * Svar ** 2 - 20 * Svar + 3)) == 0)
Pk = sp.Poly(claimed, k)
print("sextic irreducible:", Pk.is_irreducible, "; real roots:", [sp.N(r, 30) for r in sp.real_roots(Pk)])
kap_num = sp.N(kap.as_expr().subs(T, tstar), 50)
print("kappa =", kap_num)
print("sextic(kappa) ~", sp.N(claimed.subs(k, kap_num), 5))

# Galois group via Dedekind: transitive (irreducible) + 5-cycle + transposition => S6
disc = sp.discriminant(claimed, k)
print("discriminant of sextic =", sp.factorint(disc), " perfect square:", sp.sqrt(disc).is_Integer)
from sympy.polys.galoistools import gf_factor_sqf, gf_from_int_poly
from sympy.polys.domains import ZZ
found = {}
coeffs = [int(x) for x in Pk.all_coeffs()]
for p in sp.primerange(5, 400):
    if disc % p == 0 or 360 % p == 0:
        continue
    f = gf_from_int_poly(coeffs, p)
    lc, facs = gf_factor_sqf(f, p, ZZ)
    pattern = tuple(sorted([len(g) - 1 for g in facs], reverse=True))
    assert sum(pattern) == 6
    found.setdefault(pattern, p)
print("factorization patterns mod p (pattern: first prime):", found)
has5 = (5, 1) in found
# an element of cycle type (3,2,1) has a transposition as its cube
has2 = (2, 1, 1, 1, 1) in found or (3, 2, 1) in found
print("5-cycle present:", has5, "; transposition present (directly or as cube of a (3,2,1)-element):", has2,
      "=> transitive + 5-cycle => 2-transitive; + transposition => Galois group S6:", has5 and has2 and Pk.is_irreducible)

# ---------------- identities for the independent certificate ----------------
# alpha(s,t) = kappa*Den - Num at c = 0, as a quadratic in s
alpha = sp.expand(k * Den.subs(c, 0) - Num.subs(c, 0))
aa = sp.factor(sp.Poly(alpha, s).coeff_monomial(s ** 2))
bb = sp.expand(sp.Poly(alpha, s).coeff_monomial(s))
cc = sp.expand(sp.Poly(alpha, s).coeff_monomial(1))
print("alpha = a s^2 + b s + c0 with a =", aa, "; b =", sp.factor(bb), "; c0 =", cc)
Dpoly = sp.expand(4 * aa * cc - bb ** 2)
print("D(t;k) = 4 a c0 - b^2 =", sp.collect(Dpoly, k))
for name, expr in (("D", Dpoly), ("dD/dt", sp.diff(Dpoly, t))):
    val = red(expr.subs({t: T, k: kap.as_expr()}))
    print("  %s(t*; kappa) == 0 exactly:" % name, val.is_zero)
d2 = sp.diff(Dpoly, t, 2).subs({t: tstar, k: kap_num})
print("  D''(t*) =", sp.N(d2, 15))
# beta(s,t) = d/dc (kappa*Den - Num) at c = 0; Phi = alpha + beta c + 3 c^2
Phi = sp.expand(k * Den - Num)
print("Phi c^2-coefficient:", sp.Poly(Phi, c).coeff_monomial(c ** 2))
beta = sp.Poly(Phi, c).coeff_monomial(c)
print("beta(s,t) =", sp.collect(sp.expand(beta), k))
print("beta(s*,t*) =", sp.N(beta.subs({s: s_star.as_expr().subs(T, tstar), t: tstar, k: kap_num}), 15))
print("a(t*) =", sp.N(aa.subs({t: tstar, k: kap_num}), 15), " s* =", sp.N(s_star.as_expr().subs(T, tstar), 30), " t* =", sp.N(tstar, 30))

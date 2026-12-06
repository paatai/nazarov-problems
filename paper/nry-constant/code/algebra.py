"""Exact algebra behind Sections 4-6 and 8: the face c = 0, the critical point (s*, t*), the minimal
polynomial of kappa and its Galois group, the values at the optimum, and the identities used in Step 1
of the proof of Lemma 5.2 and in Remark 8.3.  Usage: python3 algebra.py
"""
import sympy as sp

s, t, c, k, T, z = sp.symbols('s t c k T z')
Num = -(3*c**2 - 4*c*s*t + 6*c*s - 4*c + s**2*t**4 - 4*s**2*t + 3*s**2 + 4*s*t**3 - 4*s)
Den = 12*(1 + s*t)*(2 - c - s*(1 - t)**2)
J = Num/Den
A = 1 - (s*(1 - t)**2 + c)/2
M = sp.Rational(-1, 2) + s*(1 - t)**2*(2 + t)/6 + c/3
assert sp.cancel((-A - s*t**2)/(2*(1 + s*t)) - M/A - J) == 0

# faces
J0 = sp.factor(J.subs(c, 0))
assert sp.cancel(J0 - s*(1 - t)*(4*(1 + t + t**2) - s*(1 - t)*(3 + 2*t + t**2))
                 / (12*(1 + s*t)*(2 - s*(1 - t)**2))) == 0
assert sp.cancel(J.subs(t, 1) - c*(4 - 3*c - 2*s)/(12*(1 + s)*(2 - c))) == 0
f = c*(4 - 3*c)/(12*(2 - c))
assert sp.cancel(J.subs(s, 0) - f) == 0 and f.subs(c, 1) == sp.Rational(1, 12)
cm = 2 - 2/sp.sqrt(3)
assert sp.simplify(sp.diff(f, c).subs(c, cm)) == 0 and sp.simplify(f.subs(c, cm) - (2 - sp.sqrt(3))/3) == 0
print('J(s,t,0) =', J0, '\nJ(0,t,c) =', f, ' max (2-sqrt3)/3 at c = 2-2/sqrt3;  J(0,t,1) = 1/12')

# identities of Step 1: M + A/2 >= 0 and c_p + 1/2
assert sp.expand(M + A/2 - (s*(1 - t)**2*(1 + 2*t) + c)/12) == 0
assert sp.cancel((-A - s*t**2)/(2*(1 + s*t)) + sp.Rational(1, 2)
                 - ((1 - A) + s*t*(1 - t))/(2*(1 + s*t))) == 0

# critical points of J(., ., 0)
n0, d0 = sp.fraction(J0)
Es = 3*s**2*t**5 - s**2*t**4 + 2*s**2*t**3 + 2*s**2*t**2 - 9*s**2*t + 3*s**2 + 4*s*t**3 + 4*s*t**2 + 4*s*t \
    - 12*s + 8*t**2 + 8*t + 8
Et = (s**3*(t**6 - 4*t**5 + 3*t**4 + 8*t**3 - 17*t**2 + 12*t - 3) + s**2*(2*t**5 - 20*t**4 + 12*t**3 + 16*t**2
      - 22*t + 12) + s*(4*t**4 - 40*t**3 + 12*t**2 + 8*t - 8) - 24*t**2)
dS = sp.cancel(sp.diff(J0, s)*(12*(1 + s*t)*(s*(1 - t)**2 - 2))**2)
dT = sp.cancel(sp.diff(J0, t)*(12*(1 + s*t)*(s*(1 - t)**2 - 2))**2)
assert sp.expand(dS + 12*(t - 1)*Es) == 0 and sp.expand(dT - 12*s*Et) == 0
p6 = t**6 + 2*t**5 + 8*t**4 + 6*t**3 + 7*t**2 + 16*t - 4
R = sp.factor(sp.resultant(Es, Et, s))
assert sp.expand(R - 576*t**2*(t - 1)**2*(t + 1)*(2*t + 1)*(t**2 + 1)**4*p6) == 0
print('Res_s(Es, Et) =', R)
P6 = sp.Poly(p6, t)
assert P6.is_irreducible and P6.count_roots(0, 1) == 1 and P6.count_roots() == 2
sig = (t**5 - 3*t**4 + 5*t**3 - 19*t**2 + 48*t + 28)/36
for E in (Es, Et):
    assert sp.rem(sp.expand(E.subs(s, sig)), p6, t) == 0
kap = (2*t**5 + 3*t**4 + 2*t**3 + t**2 + 6*t + 4)/60
nk, dk = sp.fraction(sp.together(J0.subs(s, sig)))
assert sp.rem(sp.expand(nk - kap*dk), p6, t) == 0        # J(sig(t*), t*, 0) = kap(t*)
print('verified: Es = Et = 0 at s = sig(t) mod p6, and J(sig(t*),t*,0) = kap(t*)')

# minimal polynomials
S = 360*k**6 + 1992*k**5 + 3876*k**4 - 1890*k**3 + 129*k**2 + 34*k - 3
Rk = sp.factor_list(sp.resultant(p6, sp.expand(60*k - 60*kap), t))
assert len(Rk[1]) == 1 and sp.expand(Rk[1][0][0] - S) == 0 and Rk[1][0][1] == 1
SP = sp.Poly(S, k)
assert SP.is_irreducible and SP.count_roots() == 2 and SP.count_roots(0, None) == 1
assert SP.eval(sp.Rational(1, 12)) < 0 < SP.eval(sp.Rational(1, 11))
print('minimal polynomial of kappa:', S, '; S(1/12) =', SP.eval(sp.Rational(1, 12)),
      ' S(1/11) =', SP.eval(sp.Rational(1, 11)))
for name, expr in (('s*', sig), ('a* = 1 - s*(1-t*)', 1 - sig*(1 - t))):
    print('minimal polynomial of', name, ':', sp.factor_list(sp.resultant(p6, sp.expand(z - expr), t)))

# Galois group of S: S_6 (Dedekind's theorem; the sympy routine is an independent cross-check)
disc = sp.discriminant(S, k)
print('disc(S) =', sp.factorint(disc))
for p in (13, 23):
    fl = sp.Poly(S, k, modulus=p).factor_list()[1]
    print('S mod', p, ': factor degrees', sorted(g.degree() for g, e in fl), ' squarefree:', all(e == 1 for g, e in fl))
from sympy.polys.numberfields.galoisgroups import galois_group
print('galois_group(S):', galois_group(SP, by_name=True)[0])

# values at the optimum (40 digits)
ts = [r for r in P6.nroots(n=50) if r.is_real and 0 < r < 1][0]
vals = {'t*': ts, 's*': sig.subs(t, ts)}
vals['kappa'] = kap.subs(t, ts)
vals['a* = 1-s*(1-t*)'] = 1 - vals['s*']*(1 - ts)
vals['A*/l'] = A.subs({s: vals['s*'], t: ts, c: 0})
vals['P*/l = 2+2s*t*'] = 2 + 2*vals['s*']*ts
vals['c_a*'] = (M/A).subs({s: vals['s*'], t: ts, c: 0})
vals['c_p*'] = ((-A - s*t**2)/(2*(1 + s*t))).subs({s: vals['s*'], t: ts, c: 0})
vals['J(s*,t*,0) direct'] = J0.subs({s: vals['s*'], t: ts})
for name, v in vals.items():
    print('%-22s %s' % (name, sp.N(v, 40)))

# Remark 8.3: the polynomial of the one-variable inequality of the alternative argument
Pz = (z**2 - 2*k*z - 2*k)**3 + 3*z**4 - (2 + 6*k)*z**3 + 6*k*z**2
dz = sp.factor(sp.discriminant(Pz, z))
assert sp.expand(dz - 2**15*3**6*k**8*S) == 0
print('disc_z P(z) =', dz)

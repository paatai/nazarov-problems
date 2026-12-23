# Curated by Paata Ivanisvili
# Exponent inequalities of constructor_A.md (N165), written from my own reading (exact rational arithmetic).
# Every quantity is kappa^(c0 + c1*eta + c2*eps), eps = nu = (1/14 - eta)/10, 0 < eta < 1/14.
# "X << Y" means exponent(X) > exponent(Y) for every eta in (0,1/14); both sides are linear in eta, so it is enough that the
# difference is >= 0 at eta = 0 and eta = 1/14 and > 0 at one of them. Logarithms and constants are then absorbed for small kappa.
from fractions import Fraction as Fr
def E(c0, c1=0, c2=0): return (Fr(c0), Fr(c1), Fr(c2))
def prod(*f):
    s = [Fr(0)] * 3
    for x, p in f:
        for i in range(3): s[i] += Fr(p) * x[i]
    return tuple(s)
def val(c, eta):
    eps = (Fr(1, 14) - eta) / 10
    return c[0] + c[1] * eta + c[2] * eps
k = E(1); one = E(0); ep = E(0, 0, 1)
b = E(Fr(1, 2), -1); Y0 = b; Y = prod((b, 1), (ep, -1)); rho = E(Fr(2, 9)); l1 = E(Fr(1, 6), Fr(1, 3), 1)
Hs = E(Fr(5, 4), Fr(1, 2), 6); e2 = E(Fr(1, 4), Fr(1, 2), 6)
RT = E(Fr(-1, 2), -1)                      # R_T = b/kappa
d1 = E(0, 2, 2)                            # lower bound of d_1 in Lemma 10
a2 = E(0, 2, 4)
# d_A in Corollary (beta): kappa^{(1+eps)(1/2+eta)}/Y; the product eps*eta is quadratic, so I use the bound eps*eta <= eps/14
dA_beta = prod((E(Fr(1, 2), 1, Fr(1, 2) + Fr(1, 14)), 1), (Y, -1))
checks = []
def ll(name, X, Y_, strict=True): checks.append((name, X, Y_, strict))
# Section 3
ll('kappa <= b^2', k, prod((b, 2)), False)
ll('Y0 << Y', Y0, Y); ll('Y << rho', Y, rho); ll('rho << l1', rho, l1); ll('l1 << 1', l1, one)
# Lemma 4
ll('L4 visc: kappa/b << b^(1/3)', prod((k, 1), (b, -1)), prod((b, Fr(1, 3))))
ll('L4: b^(1/3) << kappa^(1/8)', prod((b, Fr(1, 3))), E(Fr(1, 8)))
ll('L4: kappa^5 << b^3 kappa^2', E(5), prod((b, 3), (k, 2)))
# 4.7
ll('4.16: b^2/l1^3 << kappa^(1/5)', prod((b, 2), (l1, -3)), E(Fr(1, 5))); ll('4.16: b << kappa^(1/5)', b, E(Fr(1, 5)))
ll('T < L: (1/2+eta)/0.9 < 1', prod((E(1), 1)), prod((RT, Fr(-10, 9))))
# Lemma 8, Corollary
ll('alpha: y_c=l1 >= k^(-eps/2) Y0', prod((Y0, 1), (ep, Fr(-1, 2))), l1); ll('alpha: b << l1^2', b, prod((l1, 2)))
ll('alpha: l1^3 << k^(2eps) R_T^-(1+eps)', prod((l1, 3)), prod((ep, 2), (E(Fr(1, 2), 1, Fr(1, 2) + Fr(1, 14)), 1)))
ll('beta: a2 << k^(2eps) d_A', a2, prod((ep, 2), (dA_beta, 1))); ll('beta: b << a2', b, a2); ll('beta: a2 << 1', a2, one)
ll('4.19: H << kappa', Hs, k)
# Lemma 9
for nm, X in {'kappa/Y': prod((k, 1), (Y, -1)), 'b^3/rho^3': prod((b, 3), (rho, -3)), 'kappa/rho': prod((k, 1), (rho, -1)), 'rho^2': prod((rho, 2)),
              'rho b': prod((rho, 1), (b, 1)), 'rho b^2/l1^4': prod((rho, 1), (b, 2), (l1, -4)), 'rho b^2/l1^3': prod((rho, 1), (b, 2), (l1, -3)),
              'rho kappa b/l1^3': prod((rho, 1), (k, 1), (b, 1), (l1, -3)), 'rho H/l1^2': prod((rho, 1), (Hs, 1), (l1, -2))}.items(): ll('L9(i): ' + nm + ' << eps2', X, e2)
ll('L9(ii): kappa << kappa^(eps/2) eps2 Y', k, prod((ep, Fr(1, 2)), (e2, 1), (Y, 1)))
G6 = prod((E(Fr(1, 6)), 1), (Hs, 1))
for nm, X in {'kappa/Y^2': prod((k, 1), (Y, -2)), 'b^3/rho^4': prod((b, 3), (rho, -4)), 'kappa/rho^2': prod((k, 1), (rho, -2)), 'b^2/l1^4': prod((b, 2), (l1, -4)),
              'b^3/l1^4': prod((b, 3), (l1, -4)), 'kappa b/l1^3': prod((k, 1), (b, 1), (l1, -3)), 'H/l1^2': prod((Hs, 1), (l1, -2)), 'b': b, 'rho': rho}.items():
    ll('L9(iii): kappa Y * ' + nm + ' << k^(1/6) H', prod((k, 1), (Y, 1), (X, 1)), G6)
# Lemma 10
ll('L10: rho Y << b', prod((rho, 1), (Y, 1)), b); ll('L10: b << d1', b, d1); ll('L10: l1 << d1', l1, d1); ll('L10: l1 << a2', l1, a2)
for nm, X in {'kappa^2/b': prod((k, 2), (b, -1)), 'kappa b^2/l1^3': prod((k, 1), (b, 2), (l1, -3)), 'kappa b': prod((k, 1), (b, 1)), 'kappa^2/Y': prod((k, 2), (Y, -1)),
              'kappa b^3/rho^3': prod((k, 1), (b, 3), (rho, -3)), 'kappa b^2/l1^2': prod((k, 1), (b, 2), (l1, -2)), 'kappa^2 b/l1^2': prod((k, 2), (b, 1), (l1, -2)),
              'kappa H/l1': prod((k, 1), (Hs, 1), (l1, -1)), 'kappa b/d1': prod((k, 1), (b, 1), (d1, -1))}.items(): ll('L10: ' + nm + ' << H', X, Hs)
kH = prod((ep, 1), (Hs, 1))
ll('L10 S: kappa b eps2/Y = k^eps H (identity)', prod((k, 1), (b, 1), (e2, 1), (Y, -1)), kH, False)
for nm, X in {'kappa b': prod((k, 1), (b, 1)), 'kappa b^2/rho^2': prod((k, 1), (b, 2), (rho, -2)), 'k^(6/5) b/rho': prod((E(Fr(6, 5)), 1), (b, 1), (rho, -1))}.items(): ll('L10 S (y0>rho): ' + nm + ' << k^eps H', X, kH)
ll('L10(iii): H << kappa b/Y', Hs, prod((k, 1), (b, 1), (Y, -1))); ll('L10(iii): kappa Y^2 << b^3', prod((k, 1), (Y, 2)), prod((b, 3)))
# 4.11
ll('Z_max >> Y', Y, prod((k, 1), (b, 1), (Hs, -1))); ll('L12(e): H << kappa', Hs, k); ll('L12(f): kappa Y << b^2', prod((k, 1), (Y, 1)), prod((b, 2)))
ll('P13: eps2 << k^eps', e2, ep); ll('P13: kappa/Y << k^eps', prod((k, 1), (Y, -1)), ep); ll('P13: k^(1/6) << k^eps', E(Fr(1, 6)), ep)
Sh = prod((ep, 2), (b, 1), (rho, 1), (k, 2))     # S^ without R_T/R_t
ll('P14: alpha_0 <= k^-2', prod((rho, 1), (b, 3)), prod((Sh, 1), (E(-2), 1)))
ll('P14: R_T^(1/2) << Y^(-7/2)', prod((Y, Fr(-7, 2))), prod((RT, Fr(1, 2))), True)   # reversed: exponent of Y^{-7/2} is smaller
ll('P14: rho kappa b^2/Y^4 << k^(1/5)', prod((rho, 1), (k, 1), (b, 2), (Y, -4)), E(Fr(1, 5)))
ll('P14: k^-eps rho Y^3 H^2/(kb) << k^(4eps) S', prod((ep, -1), (rho, 1), (Y, 3), (Hs, 2), (k, -1), (b, -1)), prod((ep, 4), (Sh, 1)))
ll('P14: k^-eps eps2^2 rho b k Y << k^(4eps) S', prod((ep, -1), (e2, 2), (rho, 1), (b, 1), (k, 1), (Y, 1)), prod((ep, 4), (Sh, 1)))
ll('P14: k^-eps eps2^2 rho b^3 << k^(4eps) S R_T', prod((ep, -1), (e2, 2), (rho, 1), (b, 3)), prod((ep, 4), (Sh, 1), (RT, 1)))
ll('P14 initial: rho Y^3 H^2/(kb) << S R_T', prod((rho, 1), (Y, 3), (Hs, 2), (k, -1), (b, -1)), prod((Sh, 1), (RT, 1)))
bad = 0
for nm, X, Y_, strict in checks:
    d = tuple(x - y for x, y in zip(X, Y_))
    if 'R_T^(1/2)' in nm: d = tuple(-x for x in d)
    v0, v1 = val(d, Fr(0)), val(d, Fr(1, 14))
    ok = (v0 >= 0 and v1 >= 0 and (v0 > 0 or v1 > 0)) if strict else (v0 >= 0 and v1 >= 0)
    bad += (not ok)
    print(('ok  ' if ok else 'BAD ') + f'{nm:52s} difference at eta=0: {float(v0):8.4f}   at eta=1/14: {float(v1):8.4f}')
print('number of failures:', bad, ' of', len(checks))
# margins that vanish at eta = 1/14 (they force eta < 1/14):
print('margins that vanish at eta = 1/14:', [nm for nm, X, Y_, s in checks if s and val(tuple(x - y for x, y in zip(X, Y_)), Fr(1, 14)) == 0])

# Curated by Paata Ivanisvili
"""Exact check of the polynomial inequality in Section 14 of the paper
"Power growth of reflectionless measures for Riesz transforms".

W(x,eta) = prod_{k=1}^{4} (x+k+i*eta) * prod_{k=0}^{4} (x+19/4+k-i*eta).
We expand 4^5 Re W as a polynomial in x and u = eta^2 with integer coefficients, check that
all coefficients of x, x^2, ..., x^9 are >= 0, and check the certificate for the constant term.
We also evaluate the product for d = 20, s = 11, l = 0, eta = 3.
"""
from sympy import symbols, I, Rational, expand, re, im, Poly, prod, count_roots, conjugate

x, e, u = symbols('x eta u', real=True)
W = prod([(x + k + I*e) for k in range(1, 5)]) * prod([(x + Rational(19, 4) + k - I*e) for k in range(5)])
W = expand(W)
ReW = expand((W + W.subs(I, -I))/2)
P = Poly(expand(4**5*ReW), x, e)
coeffs = {}
for (i, j), c in P.terms():
    assert j % 2 == 0
    coeffs.setdefault(i, {})[j//2] = c
for i in sorted(coeffs, reverse=True):
    q = sum(c*u**j for j, c in coeffs[i].items())
    print('x^%d:' % i, q)
    if i >= 1:
        assert all(c >= 0 for c in coeffs[i].values())
q0 = sum(c*u**j for j, c in coeffs[0].items())
cert = 5*(4864*(u**2 + Rational(135, 16)*u - 85)**2 + 45524*u**2 + 2075275*u + 26306792)
assert expand(q0 - cert) == 0
print('constant term = certificate; real roots in [0, oo):', count_roots(Poly(q0, u), 0, None))
z = expand(prod([(k + 3*I)*(5 + k - 3*I) for k in range(5)]))
print('product for d=20, s=11, l=0, eta=3:', z)

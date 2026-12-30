# Curated by Paata Ivanisvili
# Integer order sigma=2 (s=d-3) without Gamma functions: symbol p(lambda) of (-Delta)^2 on r^lambda Y_l, lambda=-gamma+i xi.
# The sign of the multiplier is that of N = Re[(x0-i e)(x+i e)(x+1+i e)(x+b-i e)(x+b+1-i e)], x = x0 + l/2.
import sympy as sp
x0, h, b, e = sp.symbols('x0 h b eta', positive=True)      # h = l/2 >= 0
x = x0 + h
N = sp.expand(sp.re(sp.expand((x0-sp.I*e)*(x+sp.I*e)*(x+1+sp.I*e)*(x+b-sp.I*e)*(x+b+1-sp.I*e))))
P = sp.Poly(N, e)
for k in (4, 2, 0):
    c = sp.Poly(sp.expand(P.coeff_monomial(e**k)), x0, h, b)
    print('eta^%d: all coefficients positive: %s ;' % (k, all(t > 0 for t in c.coeffs())), sp.factor(c.as_expr()) if k == 4 else '%d terms' % len(c.coeffs()))
print('odd powers:', [P.coeff_monomial(e**k) for k in (5, 3, 1)])
# check of the symbol of (-Delta)^2 against the product formula
l, d, la = sp.symbols('l d lambda')
xi, tau = sp.symbols('xi tau')
p = sp.prod([-(la-2*j-l)*(la-2*j+l+d-2) for j in range(2)])
ga = tau - b
sub = {la: -ga + 2*sp.I*e, d: 4+2*tau}
X = (ga + l)/2
print('symbol identity:', sp.simplify(sp.expand(p.subs(sub) - 16*(X-sp.I*e)*(X+1-sp.I*e)*(X+b+sp.I*e)*(X+b+1+sp.I*e))) == 0)

# Curated by Paata Ivanisvili
# Theta(a;h=5,D) = sum_{j<5} [arctan(eta/(a+j)) - arctan(eta/(a+D+j))] = arg prod (a+j+i eta)(a+D+j-i eta).
# Theta < pi for all eta > 0  <=>  I_a(y) = Im(prod)/eta > 0 for all y = eta^2 >= 0.
import sympy as sp
a, y, e = sp.symbols('a y eta', real=True)
def I_poly(D, h=5):
    P = sp.Integer(1)
    re, im = sp.Integer(1), sp.Integer(0)
    for j in range(h):
        for (r, m) in ((a+j, e), (a+D+j, -e)):
            re, im = sp.expand(re*r-im*m), sp.expand(re*m+im*r)
    q = sp.expand(sp.cancel(im/e))
    return sp.expand(q.subs(e, sp.sqrt(y)))
for D in (sp.Rational(19, 4), sp.Rational(9,2)):
    I = I_poly(D)
    pol = sp.Poly(I, y)
    print('D =', D)
    for k, c in enumerate(reversed(pol.all_coeffs())):
        print('  y^%d:' % k, sp.factor(c), '| coefficients in a:', sp.Poly(c, a).all_coeffs())
    for l in range(0, 14):
        pl = sp.Poly(I.subs(a, sp.Rational(l, 2)), y)
        n = pl.count_roots(0, sp.oo)
        signs = [int(sp.sign(c)) for c in pl.all_coeffs()]
        print('  l', l, 'real roots y>=0:', n, 'coefficient signs (top first):', signs)

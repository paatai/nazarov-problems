# Curated by Paata Ivanisvili
# Theta(h,D) = arg prod_{j<h}(a+j+i eta)(a+D+j-i eta), integer h; I_a(y) = Im/eta, y = eta^2.  Exact positivity test.
import sympy as sp
a, y, e, D = sp.symbols('a y eta D')
def I_poly(h):
    re, im = sp.Integer(1), sp.Integer(0)
    for j in range(h):
        for (r, m) in ((a+j, e), (a+D+j, -e)):
            re, im = sp.expand(re*r-im*m), sp.expand(re*m+im*r)
    return sp.expand(sp.expand(sp.cancel(im/e)).subs(e, sp.sqrt(y)))
for h, Dmax in ((3, 12), (4, sp.Rational(13, 2))):
    I = I_poly(h)
    print('h', h, 'test D =', Dmax, '(d = %s, s = %s or %s)' % (2*(h+Dmax), 2*h+1, 2*Dmax+1))
    for l in range(0, 8):
        p = sp.Poly(I.subs({D: Dmax, a: sp.Rational(l, 2)}), y)
        print('  l', l, 'coeffs (top first):', [str(c) for c in p.all_coeffs()], 'roots y>=0:', p.count_roots(0, sp.oo))
    J = sp.Poly(sp.expand(I.subs(D, Dmax)), y)
    for k, c in enumerate(reversed(J.all_coeffs())):
        print('  y^%d as polynomial in a:' % k, sp.Poly(c, a).all_coeffs())
I3 = sp.Poly(I_poly(3).subs(a, 0), y)
c2, c1, c0 = I3.all_coeffs()
print('h=3, a=0: c0', sp.factor(c0), ' c1', sp.factor(c1), ' c2', sp.factor(c2))
disc = sp.factor(c1**2-4*c0*c2); print('disc', disc)
print('real roots in D of disc:', [sp.N(r, 8) for r in sp.Poly(sp.expand(sp.cancel(disc/D**2)), D).nroots() if abs(sp.im(r)) < 1e-12])

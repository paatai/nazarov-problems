# Exact re-computation of the algebra in Lemma 2 and Section 7 (sympy).
import sympy as sp
P, lam, x, c = sp.symbols('P lambda x c', positive=True)
# identity behind delta > 0
lhs = sp.expand((2-4*P+P**2)**2 - 4*(1-P)**2*(1-2*P)); print("(2-4P+P^2)^2-4(1-P)^2(1-2P) =", lhs)
# equivalence of the squared inequality
print("5-2P-(1+P)/(1-P) times (1-P)/2 =", sp.expand(sp.simplify((5-2*P-(1+P)/(1-P))*(1-P)/2)))
# monotonicity
d = 2-sp.sqrt(1-2*P)-sp.sqrt((1+P)/(1-P))
print("delta' - claimed =", sp.simplify(sp.diff(d, P) - ((1-2*P)**sp.Rational(-1, 2) - (1-P)**sp.Rational(-3, 2)*(1+P)**sp.Rational(-1, 2))))
print("(1-P)^3(1+P)-(1-2P) =", sp.factor(sp.expand((1-P)**3*(1+P)-(1-2*P))))
print("delta at 1/2 =", sp.simplify(d.subs(P, sp.Rational(1, 2))), "; series at 0:", sp.series(d, P, 0, 6))
# bracket: 2 lam - 2 sqrt(lam(lam-P)) = 2P/(1+sqrt(1-P/lam)), numerically and at lam=1/2
for (l, p) in ((0.5, 0.3), (0.4, 0.1), (0.9, 0.77)):
    print("bracket", 2*l-2*sp.sqrt(l*(l-p)), 2*p/(1+sp.sqrt(1-p/l)))
# caps: v(-x), k = 1/2
v = -sp.log(1+c**2*x**2)/2 + 2*c**2/(1+c**2)*sp.log(1+x)
num = sp.factor(sp.together(sp.diff(v, x)).as_numer_denom()[0]); print("cap: numerator of d/dx v(-x):", num)
r = sp.symbols('r', positive=True)
print("cap: -Laplace v = 2 rho:", sp.simplify(-(sp.diff(-sp.log(1+c**2*r**2)/2, r, 2)+sp.diff(-sp.log(1+c**2*r**2)/2, r)/r) - 2*c**2/(1+c**2*r**2)**2),
      " area = 4 int rho =", sp.simplify(4*2*sp.pi*sp.integrate(c**2*r/(1+c**2*r**2)**2, (r, 0, 1))))
print("normal derivative on the circle:", sp.simplify(sp.diff(-sp.log(1+c**2*r**2)/2, r).subs(r, 1) + c**2/(1+c**2)))
# Koebe-type example with equality: psi = c z/(1-z)^2, V = -log(1+|w|^2)/2 has its critical point at w = 0 = psi(0).

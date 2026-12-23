# Curated by Paata Ivanisvili
# Exact checks of the numbers printed in item (xii) of the sheet N112 (rational arithmetic, Sturm sequences).
from fractions import Fraction as F
import sympy as sp
w = F(1285, 1000); eta = (w**3 - 1)/(w**3 + 1); e0 = F(3594, 10000)
assert eta < e0                                                                     # eta < 0.3594
th = F(15, 128) + F(63, 64)*e0**2/(20 - 14*e0**2); assert th < F(1242, 10000)        # |grad X|^2 <= 0.1242 |grad Y|^2
assert 6*w*F(1242, 10000) < F(96, 100)                                              # 6*1.285*0.1242 < 0.96
assert F(-1, 2)**2 == F(-1, 2)/16 + F(15, 128) + F(21, 128) and 6*F(21, 128) == F(63, 64)
assert all((x - F(3, 8))*(x + F(5, 16)) == x*x - x/16 - F(15, 128) for x in (F(0), F(1), F(2)))
s5 = sp.sqrt(5); assert (1 + s5)/4 < sp.Rational(80902, 100000) and (1 + s5)/4 < sp.Rational(8091, 10000)
assert F(2191455, 2921182) > F(75019, 100000) and F(1649, 1000) < w**2
t = sp.symbols('t'); R = sp.Rational                                               # profiles: 1 - t + t^2/3 = 1/(2 gamma), gamma = C/|K|
N = R(1, 3) - t/2 + t**2/5; d = (3*t - t**2)/2; D = R(1, 3) - 2*d/3 + d**2/2 - 2*d**3/15
hi = R(449238, 10**6); assert 1/(2*(1 - hi + hi**2/3)) > (1 + s5)/4                 # so the parameter is below 0.449238
for q in (R(1649, 1000), R(1284, 1000)**2):
    P = sp.Poly(sp.expand(q*D - N), t); assert P.count_roots(0, hi) == 0 and P.eval(0) > 0 and P.eval(hi) > 0
    print('quotient of the two extremal profiles <', q, 'for all C < (1+sqrt5)/4 |K|')
for n in range(2, 60):                                                              # the step from the last bound to (3)
    p0 = (2 + (n - 1)*sp.sqrt(n + 2))/(n*(n + 1)); assert sp.simplify(R(n, 2)*p0 - (2 + (n - 1)*sp.sqrt(n + 2))/(2*(n + 1))) == 0
print('all assertions hold;  eta = %.6f, theta = %.6f' % (eta, F(15, 128) + F(63, 64)*eta**2/(20 - 14*eta**2)))

# Curated by Paata Ivanisvili
# Audit of constructor_A2.md, Theorem F: all numbers again, own code, rational arithmetic with one-sided bounds; equality in Theorem E (b) for truncated balls.
from fractions import Fraction as F
import sympy as sp
def eup(x):                                   # upper bound of exp(x), 0 <= x < 1, rational
    s, t = F(0), F(1)
    for j in range(1, 14): s += t; t = t*x/j
    return s + 2*t
def elo(x): return 1/eup(-x) if x < 0 else sum((F(x)**j/sp.factorial(j) for j in range(12)), F(0))
def P0(k):
    v = F(1)
    for j in range(2, k + 1, 2): v *= -F(j - 1, j)
    return v
x = sp.symbols('x'); P6 = sp.legendre(6, x); r = [q for q in sp.Poly(P6, x).nroots(n=40) if q > 0]; pr = sp.integrate(P6, x)
I6 = sum(abs(pr.subs(x, b) - pr.subs(x, a)) for a, b in zip([sp.Integer(0)] + sorted(r), sorted(r) + [sp.Integer(1)])); print('int_0^1 |P_6| =', sp.N(I6, 12)); I6u = F(23850, 100000); assert I6 < I6u
be, fp, tau = F(2), F(26, 10), F(65, 100)
def Flow(k, om):                              # lower bound of F_k for this omega
    e = lambda c: eup(c*om); s = F(5, 16)*13*F(1, 2)*(e(2) - 1)*I6u; m = 2*P0(k); E3 = e(3) - 1
    v = ((1 + be*(1 - om))/e(4) - be*tau*E3/2)/m**2 + be/m - be*E3/(2*tau) - (1 + 2*e(1) + 2*be)*e(2) - 42*fp*s*(F(15, 100)*e(2) + e(4)) - 78*s*fp**2*e(5)/(2 + be)
    return v + (2*fp - fp**2*e(4)/(2 + be) if k == 6 else 0)
om = F(295, 100000); print('omega = 0.00295:', {k: round(float(Flow(k, om)), 5) for k in range(4, 26, 2)})
assert all(Flow(k, om) > 0 for k in range(4, 400, 2))
a = (1 + be*(1 - om))/eup(4*om) - be*tau*(eup(3*om) - 1)/2; assert 2*a*abs(1/(2*P0(10))) > be       # increasing in 1/|m_k| for k >= 12
assert all(abs(P0(k + 2)) < abs(P0(k)) for k in range(4, 400, 2))
for w in (F(297, 100000), F(300, 100000), F(310, 100000)): print('omega = %.5f:' % float(w), {k: round(float(Flow(k, w)), 5) for k in (4, 6, 10)})
eps, s0 = F(1, 1000), F(972, 10**6); q = F(4, 9)/F(173205, 100000); lhs = F(15, 4)*q*(F(61, 10)*s0**2 + eup(2*s0)*(eps + eps**2/2)); assert lhs < s0
print('Lemma 5: %.4e < s0 = %.4e ; log(1+eps)+2 s0 <= %.7f < 0.00295' % (float(lhs), float(s0), float(eps - eps**2/2 + eps**3/3 + 2*s0))); assert eps - eps**2/2 + eps**3/3 + 2*s0 < om
sm = s0; ze = 2*sm**2*eup(2*sm) + (F(201, 100)*sm)**2/(1 - F(201, 100)*sm); assert ze <= F(61, 10)*sm**2 and 2*sm + 2*sm**2*eup(2*sm) <= F(201, 100)*sm; print('zeta: %.4f s0^2 <= 6.1 s0^2' % float(ze/sm**2))
print('for comparison, constructor_A4.md of volume-product-global, n = 3: position max/min <= 1.0036, distance <= 1.0013; here exp(0.00295) <= %.6f and 1.001' % float(eup(om)))
# equality in E log(h/rho) <= E|grad log h|^2 for the ball cut by <x,+-e> = cos(eps)
s, ep = sp.symbols('s epsilon', positive=True)
f1 = sp.log(sp.cos(ep - s)*sp.cos(s)/sp.cos(ep))*sp.sin(s); f2 = sp.tan(ep - s)**2*sp.sin(s); H = -sp.cos(s)*sp.log(sp.cos(ep - s)*sp.cos(s)/sp.cos(ep)) + sp.tan(ep - s)*sp.sin(s)
print('(f1 - f2) - dH/ds =', sp.simplify(sp.expand_trig(sp.simplify(f1 - f2 - sp.diff(H, s)))), ';  H(0), H(eps) =', sp.simplify(H.subs(s, 0)), sp.simplify(H.subs(s, ep)))

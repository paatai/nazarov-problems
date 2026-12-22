# Curated by Paata Ivanisvili
# Recorder's checks for item (xiv) of the sheet N112, and for the remarks in blind_reconstruction_A2.md that Theorem F holds with 1.0019 (n = 3).
from fractions import Fraction as F
import sympy as sp
h, R, s, b = sp.symbols('h R s b', positive=True)
# 1. right side of Theorem E (a) with Lambda = 0 is 2((1+|grad log h|^2)^(3/2) - 1), and it is at most 3t^2 + t^4
assert sp.simplify(2*(R - h)/h + 2*R*(R**2 - h**2)/h**3 - 2*(R**3/h**3 - 1)) == 0
x = sp.symbols('x', nonnegative=True); d = sp.expand((1 + (3*x + x**2)/2)**2 - (1 + x)**3); assert all(c >= 0 for c in sp.Poly(d, x).coeffs())
# 2. the two pointwise identities of the blind report: coefficient of det A, scalar part, coefficient of Q
def pointwise(a, Fu): p2 = R**2 - h**2; return [sp.simplify(e) for e in (2*a + sp.diff(a, R)*p2/R, -2*h*Fu + sp.diff(Fu, h)*p2, -sp.diff(a, h) + sp.diff(Fu, R)/R, Fu - (a*h - sp.diff(a, h)*p2))]
r = pointwise(1/(h*(R + h)), R/h**2 - 1/(R + h)); assert [sp.simplify(u - v) for u, v in zip(r, (1/(h*R), -(2*R**3/h**3 - 1), 2/(h**2*R), 0))] == [0]*4
l = lambda z: (1 + sp.log(z))/z
r = pointwise(h*(l(h) - l(R))/(R**2 - h**2), -1/h + (1 + sp.log(h))/(R + h) + R*(sp.log(R) - sp.log(h))/(R**2 - h**2)); assert [sp.simplify(sp.expand(sp.simplify(u - v))) for u, v in zip(r, (h*sp.log(R)/R**3, -(sp.log(h) - (R**2 - h**2)/h**2), -1/(h*R*(R + h)), 0))] == [0]*4
# 3. equality for the ball without a cap of radius b (all three integrals in closed form)
assert sp.simplify(sp.diff(1/sp.cos(s) + sp.cos(s), s) - sp.tan(s)**2*sp.sin(s)) == 0                                  # int tan^2 s sin s = sec b + cos b - 2
G = sp.sin(b)*sp.tan(s) - sp.cos(b)*sp.tan(s)**2/2; assert sp.simplify(sp.expand_trig(sp.diff(G, s) - sp.sin(b - s)/sp.cos(s)**3)) == 0
assert sp.simplify(2*G.subs(s, b) - 2*(1 - sp.cos(b)) - (1/sp.cos(b) + sp.cos(b) - 2)) == 0
H = -sp.cos(s)*sp.log(sp.cos(b - s)*sp.cos(s)/sp.cos(b)) + sp.tan(b - s)*sp.sin(s); f = sp.log(sp.cos(b - s)*sp.cos(s)/sp.cos(b))*sp.sin(s) - sp.tan(b - s)**2*sp.sin(s)
assert sp.simplify(sp.expand_trig(sp.simplify(f - sp.diff(H, s)))) == 0 and sp.simplify(H.subs(s, 0)) == 0 and sp.simplify(H.subs(s, b)) == 0
print('identities and equality cases: all assertions hold')
# 4. Proposition F' and Theorem F with the constants of the blind report, one-sided rational bounds
def up(v):                                             # upper bound for exp(v), 0 <= v < 1
    t, S = F(1), F(0)
    for j in range(1, 12): S += t; t = t*v/j
    return S + 2*t
def rt(v): import_ = sp.integer_nthroot(int(v*10**40), 2)[0]; return F(import_ + 1, 10**20)                           # upper bound for sqrt
P0 = lambda k: F(int(sp.legendre(k, 0).p), int(sp.legendre(k, 0).q)); L4, L6 = P0(4), P0(6)
def margins(ka, be, ga, mu):
    q = up(2*ka); sh = (up(ka) - 1/up(ka))/2; s2 = (q - 1/q)/2                                                         # upper bounds; q >= 1
    s1 = rt((60*L4)**2 + 13*(42*L6)**2)*sh; sg = rt(8505*L4**2 + 54327*L6**2)*sh
    P = q*q*(2 + q + 2*be*q*s1); C = 4*be - 2*be*be*q*q; E = q*q*(4*be*s2 + 2*be*be*q*q*sg); lo = P + ga*E/2; hi = lo - C + E/(2*ga)
    m = {k: F(1, 4) + mu*P0(k) - P0(k)**2*(hi if k < 8 else lo) for k in range(4, 200, 2)}; assert all(m[k] >= m[10] for k in range(12, 200, 2)); return m
for ka, pr in ((F(295, 10**5), (F(3, 4), F(3, 5), F(1, 10))), (F(515, 10**5), (F(1, 2), F(4, 5), F(14, 100)))):
    m = margins(ka, *pr); assert min(m.values()) > 0; print("F' for max/min <= exp(%.5f): margins k = 4, 6, 8, 10:" % float(ka), ' '.join('%.6f' % float(m[k]) for k in (4, 6, 8, 10)))
for ep, de, ka in ((F(1, 1000), F(18, 10**4), F(295, 10**5)), (F(19, 10**4), F(31, 10**4), F(515, 10**5))):
    e2 = up(2*de); lhs = F(314159, 10**6)*(1 - 1/(1 + 2*de + 2*de**2))/e2                                              # exp(2d) >= 1+2d+2d^2
    assert lhs > ((1 + ep)**2 - 1)/2 and ep - ep**2/2 + ep**3/3 + de < ka; print('Theorem F with the factor %.4f: position %.6f > %.6f ; log(1+eps)+delta < %.5f' % (1 + ep, float(lhs), float(((1 + ep)**2 - 1)/2), float(ka)))

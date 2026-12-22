"""theta_0 = pi/3, N = 3, corrected family alpha_n = b + 2c cos(pi n/3) - 4 b c^2 cos(2 pi n/3) (e = -2bc^2).
Exact Taylor expansions (b, c ~ t) up to t^10 of: H at -1 (gap at -1 open iff H > 0, g^2 ~ (8/3) H), H_1 at +1
(antiperiodic gap near 1, g^2 ~ (8/3) H_1), the local extremum near 1, and the band edges near +-2."""
import sympy as sp
b, c, t, E = sp.symbols('b c t E', real=True)
al = {n: b * t + 2 * c * t * sp.cos(sp.pi * sp.Rational(n, 3)) - 4 * b * c ** 2 * t ** 3 * sp.cos(2 * sp.pi * sp.Rational(n, 3)) for n in range(6)}
A = lambda k: al[k % 6]
ORD = 11
def ser(x):
    x = sp.expand(x)
    return sp.expand(sum(x.coeff(t, k) * t ** k for k in range(ORD))) if x.is_polynomial(t) else sp.expand(sp.series(x, t, 0, ORD).removeO())
def sqrt_ser(x):      # x = 1 + O(t)
    y = ser(x) - 1
    out, pw = sp.Integer(1), sp.Integer(1)
    for k in range(1, ORD):
        pw = ser(pw * y)
        out += sp.binomial(sp.Rational(1, 2), k) * pw
    return ser(out)
def inv_ser(x):       # x = x0 + O(t), x0 != 0
    x0 = x.subs(t, 0)
    y = ser(x / x0) - 1
    out, pw = sp.Integer(1), sp.Integer(1)
    for k in range(1, ORD):
        pw = ser(pw * (-y))
        out += pw
    return ser(out / x0)
P2 = [ser((1 - A(2 * n - 3)) * (1 - A(2 * n - 2) ** 2) * (1 + A(2 * n - 1))) for n in range(3)]
Q = [ser((1 - A(2 * n - 1)) * A(2 * n) - (1 + A(2 * n - 1)) * A(2 * n - 2)) for n in range(3)]
Pi = sqrt_ser(P2[0] * P2[1] * P2[2])
F = sp.expand((E - Q[0]) * (E - Q[1]) * (E - Q[2]) - P2[1] * (E - Q[2]) - P2[2] * (E - Q[0]) - P2[0] * (E - Q[1]))
a0, a1, a2, a3 = [ser(F.coeff(E, k)) for k in range(4)]
assert sp.expand(a3 - 1) == 0
disc = ser((a2 ** 2 - 3 * a1) / 9)
r = sqrt_ser(disc)
val = lambda x: ser(x ** 3 + a2 * x ** 2 + a1 * x + a0)
Em = ser(-a2 / 3 - r); Ep = ser(-a2 / 3 + r)
H = ser(val(Em) / 2 - Pi)          # near -1
H1 = ser(-(val(Ep) / 2 + Pi))       # near +1: antiperiodic gap iff F(E_1) < -2 Pi
def show(name, x):
    print(name)
    for k in range(ORD):
        ck = sp.factor(x.coeff(t, k))
        if ck != 0:
            print('   t^%d: %s' % (k, ck))
show('H at -1 (gap at -1):', H)
show('H_1 at +1 (gap at +1):', H1)
show('local extremum near +1, E_1 - 1:', ser(Ep - 1))
def edge(sign, E0):
    x = sp.Integer(E0)
    for _ in range(5):
        x = ser(x - ser(val(x) - 2 * sign * Pi) * inv_ser(ser(3 * x ** 2 + 2 * a2 * x + a1)))
    return x
show('E_+ - 2:', ser(edge(1, 2) - 2))
show('E_- + 2:', ser(edge(-1, -2) + 2))

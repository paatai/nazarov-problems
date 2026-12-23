"""theta_0 = pi/3, N = 3: alpha_n = b + 2c cos(pi n/3) + 2e cos(2 pi n/3).  Is there a correction e = kappa b c^2 that
closes the gap at -1 = 2cos(2 theta_0) to higher order?  Exact Taylor expansion of H = F(E_*)/2 - Pi (gap at -1 open iff
H > 0, g^2 ~ (8/3) H) and of the band edges near +-2.  Weights: b, c ~ t, e ~ t^3."""
import sympy as sp
b, c, e, t, E = sp.symbols('b c e t E', real=True)
al = {n: b * t + 2 * c * t * sp.cos(sp.pi * sp.Rational(n, 3)) + 2 * e * t ** 3 * sp.cos(2 * sp.pi * sp.Rational(n, 3)) for n in range(6)}
A = lambda k: al[k % 6]
ORD = 9
ser = lambda x: sp.expand(sp.series(sp.expand(x), t, 0, ORD).removeO())
P2 = [ser((1 - A(2 * n - 3)) * (1 - A(2 * n - 2) ** 2) * (1 + A(2 * n - 1))) for n in range(3)]
Q = [ser((1 - A(2 * n - 1)) * A(2 * n) - (1 + A(2 * n - 1)) * A(2 * n - 2)) for n in range(3)]
Pi = ser(sp.sqrt(ser(P2[0] * P2[1] * P2[2])))
F = sp.expand((E - Q[0]) * (E - Q[1]) * (E - Q[2]) - P2[1] * (E - Q[2]) - P2[2] * (E - Q[0]) - P2[0] * (E - Q[1]))
co = [ser(F.coeff(E, k)) for k in range(4)]
a0, a1, a2, a3 = co
assert sp.simplify(a3 - 1) == 0
r = ser(sp.sqrt(ser(a2 ** 2 - 3 * a1)))            # F' = 3E^2 + 2 a2 E + a1, roots (-a2 -+ r)/3
Es = ser((-a2 - r) / 3)
H = ser((Es ** 3 + a2 * Es ** 2 + a1 * Es + a0) / 2 - Pi)
print('H (gap at -1), lowest terms:')
for k in range(ORD):
    ck = sp.factor(H.coeff(t, k))
    if ck != 0:
        print('  t^%d:' % k, ck)
# band edges: top edge = largest root of F - 2 Pi near 2, bottom edge = root of F - 2 Pi near ... (N = 3: -2 is an antiperiodic edge: F + 2 Pi)
def edge(sign, E0):
    # solve F(E) = sign * 2 Pi near E0 by Newton in power series
    x = sp.Integer(E0)
    for _ in range(4):
        val = ser(x ** 3 + a2 * x ** 2 + a1 * x + a0 - 2 * sign * Pi)
        der = ser(3 * x ** 2 + 2 * a2 * x + a1)
        x = ser(x - val * ser(1 / der))
    return x
for nm, sg, E0 in (('top edge E_+ - 2', 1, 2), ('bottom edge E_- + 2', -1, -2)):
    x = edge(sg, E0)
    print(nm, ':')
    for k in range(1, ORD):
        ck = sp.factor(x.coeff(t, k))
        if ck != 0:
            print('  t^%d:' % k, ck)
kap = sp.symbols('kappa')
Hk = sp.expand(H.subs(e, kap * b * c ** 2))
lead = sp.factor(Hk.coeff(t, 6))
print('with e = kappa b c^2: t^6 coefficient:', lead, '  roots kappa:', sp.solve(lead / (b ** 2 * c ** 4), kap))

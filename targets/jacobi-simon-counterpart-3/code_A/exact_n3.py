"""theta_0 = pi/3 (x_0 = 1), N = 3, alpha_n = b + 2c cos(pi n/3): the periodic characteristic polynomial of the
3-periodic Szego image has two roots near -1 = 2cos(2 theta_0).  Exact Taylor expansion of the discriminant."""
import sympy as sp

b, c, t, E = sp.symbols('b c t E', real=True)
al = {n: b + 2 * c * sp.cos(sp.pi * sp.Rational(n, 3)) for n in range(6)}
A = lambda k: al[k % 6]
P2 = [sp.expand((1 - A(2 * n - 3)) * (1 - A(2 * n - 2) ** 2) * (1 + A(2 * n - 1))) for n in range(3)]
Q = [sp.expand((1 - A(2 * n - 1)) * A(2 * n) - (1 + A(2 * n - 1)) * A(2 * n - 2)) for n in range(3)]
print('p_n^2 =', [sp.factor(x) for x in P2])
print('q_n   =', [sp.factor(x) for x in Q])


def ser(x, order):
    """Taylor polynomial in (b, c) of total degree < order, with b -> t b, c -> t c"""
    y = sp.series(x.subs({b: t * b, c: t * c}, simultaneous=True), t, 0, order).removeO()
    return sp.expand(y)


order = 9
prodP = ser(sp.sqrt(sp.expand(P2[0] * P2[1] * P2[2])), order)      # p_0 p_1 p_2
p2s = [ser(x, order) for x in P2]
qs = [ser(x, order) for x in Q]
# det(E - M_+) for the cyclic 3x3 matrix, eps = +1
char = (E - qs[0]) * (E - qs[1]) * (E - qs[2]) - p2s[1] * (E - qs[2]) - p2s[2] * (E - qs[0]) - p2s[0] * (E - qs[1]) - 2 * prodP
char = sp.expand(char)
# coefficients of the cubic E^3 + a2 E^2 + a1 E + a0 up to degree 8 in t
coefs = [sp.expand(sp.series(char.coeff(E, k), t, 0, order).removeO()) for k in range(4)]
a0, a1, a2, a3 = coefs
disc = sp.expand(18 * a3 * a2 * a1 * a0 - 4 * a2 ** 3 * a0 + a2 ** 2 * a1 ** 2 - 4 * a3 * a1 ** 3 - 27 * a3 ** 2 * a0 ** 2)
disc = sp.expand(sp.series(disc, t, 0, order).removeO())
print('free matrix: roots', sp.factor(char.subs(t, 0)))
for k in range(order):
    ck = sp.factor(disc.coeff(t, k))
    print(f'discriminant, order t^{k}:', ck)
    if ck != 0 and k > 0:
        print('   leading g^2 = (order term)/(E_+ - r)^4 at the free matrix = /81:', sp.factor(sp.nsimplify(ck / 81)))
        break

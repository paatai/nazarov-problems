# Curated by Paata Ivanisvili
# Symbolic check of the equations of 3.8-3.11: separation of rational part and coefficient of w = sqrt3, and discriminants.
import sympy as sp

p, al, be, x, y, t, u, v, m = sp.symbols('p alpha beta x y t u v m')
k1, k2, k3, k4 = k = sp.symbols('k1:5')
w = sp.symbols('w')                                       # w^2 = 3


def split(e):
    """(rational part, coefficient of w) of a polynomial in w"""
    q = sp.rem(sp.Poly(sp.expand(e), w), sp.Poly(w ** 2 - 3, w))
    return sp.expand(q.coeff_monomial(1)), sp.expand(q.coeff_monomial(w))


def zero(e):
    return sp.simplify(sp.expand(e)) == 0


W3 = w / 3                                                # 1/sqrt3
# 3.8: s = (2, x, w, x+1), 2x+1 = (al^2 + be^2/3 - 2 al be/w)/p, L = 2 al - 2 be/w
X = ((al ** 2 + be ** 2 / 3 - 2 * al * be * W3) / p - 1) / 2
s = (2, X, w, X + 1)
r, q = split(2 * sum(a * b for a, b in zip(k, s)) - 2 * (2 * al - 2 * be * W3))
M = k2 + k4
print('(7):', zero(3 * p * r - (12 * p * k1 + 6 * p * k4 - 3 * p * M + M * (3 * al ** 2 + be ** 2) - 12 * p * al)),
      zero(-3 * p * q / 2 - (M * al * be - 3 * p * k3 - 2 * p * be)))
# 3.9: s = (1, x, w, x+2), x+1 = (al^2 + be^2/3 + 2 al be/w)/p, L = 2 al + 2 be/w
X = (al ** 2 + be ** 2 / 3 + 2 * al * be * W3) / p - 1
s = (1, X, w, X + 2)
r, q = split(sum(a * b for a, b in zip(k, s)) - (2 * al + 2 * be * W3))
print('(8):', zero(3 * p * r - (3 * p * k1 + 6 * p * k4 - 3 * p * M + M * (3 * al ** 2 + be ** 2) - 6 * p * al)),
      zero(3 * p * q - (2 * M * al * be + 3 * p * k3 - 2 * p * be)))
# 3.10: quadratic equation and discriminant
rho = sp.symbols('rho')
f = sp.Poly(sp.expand(2 * (al + be * rho) ** 2 - 3 * p * (1 - rho ** 2)), rho)
print('3.10 discriminant/4 = 3p(3p + 2 beta^2 - 2 alpha^2):', zero(f.discriminant() / 4 - 3 * p * (3 * p + 2 * be ** 2 - 2 * al ** 2)))
R = u + v * w
for name, s, F, eqs in (
        ('(60,90,120,90)', ((1 - R * W3) / 2, (W3 + R) / 2, (W3 - R) / 2, (1 + R * W3) / 2), 2,
         (3 * (k1 + k4) + 3 * (k4 - k1) * v + 3 * (k2 - k3) * u - 4 * al - 4 * be * u, (k4 - k1) * u + (k2 + k3) + 3 * (k2 - k3) * v - 4 * be * v)),
        ('(60,30,120,150)', (1 - R * W3, W3, W3 - R, R * W3), 1,
         (3 * k1 + 3 * (k4 - k1) * v - 3 * k3 * u - 2 * al - 2 * be * u, (k4 - k1) * u + (k2 + k3) - 3 * k3 * v - 2 * be * v))):
    r, q = split(F * (3 * sum(a * b for a, b in zip(k, s)) - 2 * (al + be * R)))
    print('3.10 equations for', name, ':', zero(r - eqs[0]), zero(q - eqs[1]))
    # reduction modulo p: insert u = -2 al be/D, v = p h/D, D = 2 be^2 + 3p, multiply by D, put p = 0
    h, D = sp.symbols('h'), 2 * be ** 2 + 3 * p
    red = [sp.factor(sp.expand(sp.cancel(sp.together(e.subs({u: -2 * al * be / D, v: p * h / D}) * D))).subs(p, 0)) for e in eqs]
    print('      modulo p:', red)
# 3.10 (II): the congruences for beta = eps alpha
for eps in (1, -1):
    sol1 = sp.solve([(k1 + k4) - eps * (k2 - k3), (k2 + k3) - eps * (k4 - k1)], [k3, k4], dict=True)[0]
    sol2 = sp.solve([eps * k1 + k3, eps * (k2 + k3) - (k4 - k1)], [k3, k4], dict=True)[0]
    print('      eps =', eps, ': first order', sol1, '; second order', sol2)
# 3.11
A = 1 + 2 * t - t ** 2
f = sp.Poly(sp.expand(2 * (al * W3 + be * t) ** 2 - p * A), t)
B = 3 * p + 3 * be ** 2 - al ** 2 - 2 * w * al * be
r = split(f.discriminant() / 4 - 2 * p / 3 * B)
print('3.11 equation:', [zero(c) for c in split(f.as_expr() - ((2 * be ** 2 + p) * t ** 2 + (4 * al * be * W3 - 2 * p) * t + 2 * al ** 2 / 3 - p))],
      ' discriminant/4 = (2p/3) B:', zero(r[0]) and zero(r[1]))

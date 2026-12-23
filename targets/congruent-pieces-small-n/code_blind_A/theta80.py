# Curated by Paata Ivanisvili
# Quadrilateral with angles 60, 80, 120, 100 (cyclic order), sides s_1..s_4, corner j between sides j-1 and j.
# Put s_1+s_4 = A*L, s_2-s_3 = B*L, s_1-s_4 = X*L, s_2+s_3 = Y*L.  The closing condition gives X = A*xA + B*xB,
# Y = A*yA + B*yB.  Exact check in Q(cos 10): 1, xA, xB, yA, yB are linearly independent over Q.
import random
import numpy as np
from sympy import symbols, Poly, QQ, invert, cos, sin, pi, sqrt, Rational, chebyshevt, Matrix, simplify

c = symbols('c')
MP = Poly(64 * c ** 6 - 96 * c ** 4 + 36 * c ** 2 - 3, c, domain=QQ)     # minimal polynomial of cos(pi/18)
assert abs(MP.as_expr().subs(c, cos(pi / 18)).evalf(40)) < 1e-35 and MP.is_irreducible


def P(e):
    return Poly(e, c, domain=QQ).rem(MP)


def mul(p, q):
    return (p * q).rem(MP)


def inv(p):
    return Poly(invert(p, MP), c, domain=QQ)


C = P(c)                                   # cos 10
S3 = P(2 * chebyshevt(3, c))               # sqrt 3 = 2 cos 30
s10 = P(chebyshevt(8, c))                  # sin 10 = cos 80
s40 = P(chebyshevt(5, c))                  # sin 40 = cos 50
c40 = P(chebyshevt(4, c))                  # cos 40
one = P(1)
iS3 = inv(S3)
yA = inv(mul(S3, C))
yB = -mul(s10, yA)
f = mul(P(2), mul(iS3, s40))
xA = P(Rational(-1, 3)) + mul(f, yA)
xB = P(Rational(-2, 3)) * c40
xB = P(xB.as_expr()) + mul(f, yB)


def vec(p):
    p = p.rem(MP)
    return [p.coeff_monomial(c ** j) for j in range(6)]


M = Matrix([vec(p) for p in (one, xA, xB, yA, yB)])
print('rank over Q of 1, xA, xB, yA, yB in Q(cos 10):', M.rank(), '(independent iff 5)')

# numerical check of the formulas for X and Y against the closing condition
num = lambda p: float(p.as_expr().subs(c, cos(pi / 18)).evalf(30))
for t in range(5):
    A, B = random.uniform(0.5, 2), random.uniform(-0.5, 0.5)
    X = A * num(xA) + B * num(xB)
    Y = A * num(yA) + B * num(yB)
    s = np.array([(A + X) / 2, (B + Y) / 2, (Y - B) / 2, (A - X) / 2])
    dirs = np.exp(1j * np.deg2rad([0, 100, 160, 240]))
    print('closing residual', abs((s * dirs).sum()))

# For rational A > 0, B: X and Y are linearly independent modulo Q unless a certain rational quadratic form
# q(A,B) vanishes.  All of xA, xB, yA, yB lie in a 2-dimensional space modulo Q.
rows = [vec(p)[1:] for p in (xA, xB, yA, yB)]
V = Matrix(rows)
print('rank modulo Q of xA, xB, yA, yB:', V.rank())
piv = None
for i in range(5):
    for j in range(i + 1, 5):
        if V[:, [i, j]].rank() == 2:
            piv = (i, j)
            break
    if piv:
        break
Aq, Bq = symbols('A B')
x2 = Aq * Matrix([rows[0]])[0, list(piv)] + Bq * Matrix([rows[1]])[0, list(piv)]
y2 = Aq * Matrix([rows[2]])[0, list(piv)] + Bq * Matrix([rows[3]])[0, list(piv)]
q = Poly(Matrix([x2, y2]).det().expand(), Aq, Bq)
q = Poly(q / q.LC(), Aq, Bq) if q.LC() else q
print('q(A,B) up to a factor:', q.as_expr())
a2, a1, a0 = q.coeff_monomial(Aq ** 2), q.coeff_monomial(Aq * Bq), q.coeff_monomial(Bq ** 2)
disc = a1 ** 2 - 4 * a2 * a0
print('discriminant of q:', disc)
from sympy import sqrt as _s, nsimplify
print('rational zeros B/A:', [r for r in __import__('sympy').solve(q.as_expr().subs(Aq, 1), Bq)])

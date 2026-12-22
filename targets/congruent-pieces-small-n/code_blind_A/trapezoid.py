# Curated by Paata Ivanisvili
# Trapezoid with corners 1,2,3,4 of angles 60, 120, 180-f, f (cyclic order), sides s_1 (leg 1-2), s_2 (base 2-3),
# s_3 (leg 3-4), s_4 (base 4-1); b = s_4 - s_2.
# (1) numerical check: closing, s_1 + b = 2 s_3 cos(f-60), l_1 l_{-1} = 3 s_1 b, area = sqrt3/4 * s_1 (s_2+s_4),
#     with l_w = s_1 - s_2 - w s_3 + s_4.
# (2) f = 80 and f = 100 (all directions multiples of 20 degrees): with x = s_1/s_3, z = b/s_3 and
#     y = x + z - 1 (f = 80), y = x + z + 1 (f = 100), the side of the big triangle L = sum a_j s_j reads
#     y = (3/N)(a_1 x + a_3 + (a_4-a_2) z/2) + (a_2+a_4) (N/(6n)) y^2/x.
#     Exact check: 1, x, z, y^2/x are linearly independent over Q in Q(cos 10).
import random
import numpy as np
from sympy import symbols, Poly, QQ, invert, chebyshevt, Matrix, Rational, cos, pi

for t in range(5):
    f = random.uniform(5, 175)
    s1, s2 = random.uniform(0.3, 2), random.uniform(0.3, 2)
    F = np.deg2rad(f)
    s3 = s1 * np.sqrt(3) / 2 / np.sin(F)
    b = s1 / 2 + s3 * np.cos(F)
    s4 = s2 + b
    if s4 <= 0:
        continue
    d = np.exp(1j * np.deg2rad([0, 60, 60 + f, 240]))
    cl = abs(s1 * d[0] + s2 * d[1] + s3 * d[2] + s4 * d[3])
    l1, lm = s1 - s2 - s3 + s4, s1 - s2 + s3 + s4
    print(f'f={f:7.2f} closing {cl:.1e}  s1+b-2s3cos(f-60) {s1 + b - 2 * s3 * np.cos(F - np.pi / 3):.1e}  l1*l-1-3s1b {l1 * lm - 3 * s1 * b:.1e}')

c = symbols('c')
MP = Poly(64 * c ** 6 - 96 * c ** 4 + 36 * c ** 2 - 3, c, domain=QQ)
P = lambda e: Poly(e, c, domain=QQ).rem(MP)
mul = lambda p, q: (p * q).rem(MP)
inv = lambda p: Poly(invert(p, MP), c, domain=QQ)
vec = lambda p: [p.rem(MP).coeff_monomial(c ** j) for j in range(6)]
S3 = P(2 * chebyshevt(3, c))
sin80 = P(c)                                     # = sin 100 = cos 10
cos80 = P(chebyshevt(8, c))                      # = sin 10
x = mul(P(2), mul(inv(S3), sin80))
for name, z, y in (('f=80', mul(P(Rational(1, 2)), x) + cos80, None), ('f=100', mul(P(Rational(1, 2)), x) - cos80, None)):
    y = x + z - P(1) if name == 'f=80' else x + z + P(1)
    M = Matrix([vec(P(1)), vec(x), vec(z), vec(mul(mul(y, y), inv(x)))])
    print(name, 'rank of 1, x, z, y^2/x over Q:', M.rank(), '(independent iff 4)')
print('relations (alpha,beta,gamma,delta): alpha + beta x + gamma z + delta y^2/x = 0')
for name in ('f=80', 'f=100'):
    z = mul(P(Rational(1, 2)), x) + (cos80 if name == 'f=80' else -cos80)
    y = x + z - P(1) if name == 'f=80' else x + z + P(1)
    M = Matrix([vec(P(1)), vec(x), vec(z), vec(mul(mul(y, y), inv(x)))])
    K = M.T.nullspace()
    v = K[0]
    v = v / [q for q in v if q != 0][0]
    print(name, [str(q) for q in v], 'numeric x,z,y', [round(float(p.as_expr().subs(c, cos(pi / 18)).evalf()), 5) for p in (x, z, y)])

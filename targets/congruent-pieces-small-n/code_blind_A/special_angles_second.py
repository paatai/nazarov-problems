# Curated by Paata Ivanisvili
# Second, exact check of the linear algebra used in Theorem A for theta = 80 and phi = 80, 100 (cubic field, z = 2cos80, c = 2cos20).
import random
from fractions import Fraction as Fr
from quadrilaterals_20 import data, z, c, c1, beta

random.seed(3)
d, sign, s, C, l, delta, rho = data((3, 4, 6, 5))      # cyclic order (60,80,120,100)
for _ in range(20):
    A, B = Fr(random.randint(1, 50), 7), Fr(random.randint(-40, 40), 11)
    s3 = Fr(1, 3) * ((c - 1) * A - (2 - z) * B)
    s4 = Fr(1, 3) * ((1 + z) * A + (c - 1) * B)
    s1 = s[0][0] * s3 + s[0][1] * s4
    s2 = s[1][0] * s3 + s[1][1] * s4
    assert s1 + s4 == A and s2 - s3 == B
    X, Y = s1 - s4, s2 + s3                             # coefficients of z, z^2:
    assert X.x[1:] == (-Fr(2, 3) * A, Fr(2, 3) * B) and Y.x[1:] == (Fr(2, 3) * B, -Fr(2, 3) * A)
print('theta = 80: X = -(2/3)A z + (2/3)B z^2, Y = (2/3)B z - (2/3)A z^2 modulo Q, determinant (4/9)(A^2-B^2): True')
x = beta * (c + 1)                                      # s_1/s_3 = sin80/sin60
for name, tot, e in (('phi = 80', c, 1), ('phi = 100', c1, -1)):
    b = tot - x                                         # b/s_3
    y = tot - e
    q = y * y * x.inv()
    det = x.x[1] * b.x[2] - x.x[2] * b.x[1]
    rel = 1 - Fr(3, 2) * b + Fr(1, 6) * q if e == 1 else x - Fr(1, 2) * b - Fr(1, 6) * q
    print(name, ': 1, x, z independent over Q:', det != 0, '; relation of Section 3.5 exact:', rel == 0)

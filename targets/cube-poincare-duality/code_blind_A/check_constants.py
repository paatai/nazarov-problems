"""Exact rational check of every numerical inequality used in the proof of Theorem 1 (blind_reconstruction_A.md, section 1).
Only the bounds 3.14159 < pi < 3.1416 are used for pi. Everything else is integer/rational arithmetic."""
from fractions import Fraction as F
pi_hi = F(31416, 10000)
def sqrt_upper(x, digits=8):          # rational upper bound of sqrt(x), checked by squaring
    from math import isqrt
    s = 10**digits; r = F(isqrt(int(x * s * s)) + 1, s); assert r * r >= x; return r
ok = []
s = sqrt_upper(pi_hi / 2)
ok.append(('((pi/2)^(1/2)+1)^4 <= 25.8', (s + 1)**4 <= F(258, 10)))
ok.append(('25.8*16/9 <= 45.9', F(258, 10) * F(16, 9) <= F(459, 10)))
ok.append(('(pi+2)^2*17/18 <= 25', (pi_hi + 2)**2 * F(17, 18) <= 25))
ok.append(('8*(25+45.9) <= 600', 8 * (25 + F(459, 10)) <= 600))
eta = F(15, 100)
ok.append(('2 eta^2 + 3*600*eta^4 = 0.95625 < 1', 2 * eta**2 + 1800 * eta**4 == F(95625, 100000) and 2 * eta**2 + 1800 * eta**4 < 1))
q0 = F(216, 100); theta = 4 * (F(1, 2) - 1 / q0)
ok.append(('theta(q_0) = 4/27', theta == F(4, 27)))
# alpha = eta^(-theta/(1-theta)) < 1.4  <=>  1.4^(1-theta) * eta^theta > 1  <=>  1.4^23 * 0.15^4 > 1 ; monotone in theta
ok.append(('1.4^23 * 0.15^4 > 1', F(14, 10)**23 * eta**4 > 1))
ok.append(('1.4^2/2 = 0.98 < 1', F(14, 10)**2 / 2 == F(98, 100)))
ok.append(('p_0 = q_0/(q_0-1) = 54/29', q0 / (q0 - 1) == F(54, 29)))
# C4: (q-2)(5q/96 - 1/2) < 0 for 2 < q <= 4
ok.append(('5*4/96 < 1/2', F(20, 96) < F(1, 2)))
for name, v in ok: print('PASS' if v else 'FAIL', name)
assert all(v for _, v in ok)

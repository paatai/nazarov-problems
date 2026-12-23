"""Curated by Paata Ivanisvili

Exact checks for Section 3 of the paper (dimension three). Rational arithmetic only.

1. The table in the proof of Lemma 3.5: psi >= T1-T2-T3-T4 > 1/3 on five intervals that cover [1/2, 37/20].
2. The constants of Section 3.
3. The identity 3X-2Y-Z = E[x^2 psi(rho)] as an identity between polynomials.
4. Remark 3.6: psi > 2 on [1/Q, Q] (Sturm's theorem) and w < 21 on [1/2, 37/20] (from the table).
"""
from fractions import Fraction as F
from math import ceil
from sympy import Rational, Poly, symbols, expand, count_roots

# ---------------------------------------------------------------- 1. the table
NODES = [F(1, 2), F(7, 10), F(9, 10), F(11, 10), F(27, 20), F(37, 20)]
q = lambda t: 1 + t + t**2 + t**3 + t**4
g = lambda t: 1 + t - q(t)/6
up = lambda y: F(ceil(y*1000), 1000)
print(" t0    t1    q(t0)    q(t1)    T1      T2      T3      T4    difference")
wmax = 0
for t0, t1 in zip(NODES, NODES[1:]):
    T1 = 20 - 2*t1
    T2 = F(147, 10)*max((1 - q(t0)/18)**2, (1 - q(t1)/18)**2)
    T3 = F(45, 32)*(1 + t1)**2
    T4 = F(35, 32)*max(min(g(t0), g(t1))**2, (1 + t1 - q(t0)/6)**2)
    U2, U3, U4 = up(T2), up(T3), up(T4)
    d = T1 - U2 - U3 - U4
    assert T1 - T2 - T3 - T4 >= d > F(1, 3)
    wmax = max(wmax, 4 + 2*t1 + U3 + U4)
    print("%.2f  %.2f  %7.4f  %7.4f  %6.3f  %6.3f  %6.3f  %6.3f  %6.3f" % tuple(map(float, (t0, t1, q(t0), q(t1), T1, U2, U3, U4, d))))
assert wmax < 21
print("psi > 1/3 on [1/2, 37/20]: proved;  w <= %.3f < 21 there" % float(wmax))

# ------------------------------------------------------------ 2. the constants
Q2 = F(10, 3)
assert 1/F(37, 20)**2 < 1/Q2 and Q2 < F(37, 20)**2 and Q2 < 4                       # 1/2 < 1/Q, Q < 37/20
assert Q2 <= (F(20, 7) - 1)**2                                                      # 7/20 <= 1/(1+Q)
assert 8 < 9                                                                        # 7+2 sqrt 2 < 10
assert F(10, 27) > (2 - F(14142135, 10**7))**2                                      # (10/27)^(1/2) > 2-sqrt 2
Q0, Q1 = F(18257, 10**4), F(18258, 10**4)
assert Q0**2 < Q2 < Q1**2 and (Q1 - 1)**2/(4*Q0) < F(1, 10)                         # V < 0.1
print("constants: all inequalities hold")

# ------------------------------------------------------------- 3. the identity
t = symbols("t")
R = Rational
qs = sum(t**k for k in range(5))
x = t - 1
psi = 20 - 2*t - R(147, 10)*(1 - qs/18)**2 - R(45, 32)*(1 + t)**2 - R(35, 32)*(1 + t - qs/6)**2
e1, e2 = x**2*(1 - qs/18)**2, x**2*(1 + t - qs/6)**2
X = 8*x**2 - R(49, 10)*e1
Y = 3*x**2 + x**3
Z = R(45, 32)*(t**2 - 1)**2 + R(35, 32)*e2
assert expand(3*X - 2*Y - Z - x**2*psi) == 0 and expand(t**5 - 1 - x*qs) == 0
w = 4 + 2*t + R(45, 32)*(1 + t)**2 + R(35, 32)*(1 + t - qs/6)**2
assert expand(2*Y + Z - x**2*w) == 0
print("3X-2Y-Z = x^2 psi and 2Y+Z = x^2 w: polynomial identities hold")

# ------------------------------------------------------------- 4. Remark 3.6
a, b = R(547, 1000), R(913, 500)
assert a**2 < R(3, 10) and b**2 > R(10, 3)                                          # [1/Q, Q] is inside [a, b]
p = Poly(psi - 2, t)
assert count_roots(p, a, b) == 0 and p.eval(1) > 0
print("psi > 2 on [0.547, 1.826], which contains [1/Q, Q]: proved (Sturm)")

# Curated by Paata Ivanisvili
"""Formulas and constants of Sections 3 (Theorem 1.2), 5, 19, 20, 21: exact / ball arithmetic."""
from ivl import *
import sympy as sp
# Theorem 1.2: constants
nmin = 6
for n in list(range(6, 60)) + [10 ** 3, 10 ** 6]:
    m = n - 1
    us = Q(Fraction(9, 8)) ** Q(Fraction(1, m)); l = Q(Fraction(7, 8)) ** Q(Fraction(1, m))
    assert us ** -n > Q(Fraction(13, 15)) and 1 / l < Q(Fraction(103, 100)) and us / l < Q(Fraction(20, 19))
    B = us * (1 - l ** m) / l ** n
    assert B < Q(Fraction(151, 1000))
    r = {2: Fraction(-1, n - 1)}
    r[0] = Fraction(1)
    for j in range(2, 60, 2):
        r[j + 2] = -r[j] * Fraction(j + 1, j + n - 1)
    lam = lambda j: j * (j + n - 2)
    # positive coefficients -(m+B lam) r_j  occur for j=2,6,10,..; bound for j>=6 : 5/21+20B/7, for j=2: 1+3B
    for j in range(2, 60, 4):
        c = -(m + B * lam(j)) * Q(r[j])
        lim = 1 + 3 * B if j == 2 else Q(Fraction(5, 21)) + Q(Fraction(20, 7)) * B
        assert float(c.lower()) <= float(lim.upper()) * (1 + 1e-12)
b = Fraction(151, 1000)
left = Fraction(13, 15) - Fraction(5, 21) - 20 * b / 7 - (1 + 3 * b) / 144
right = Fraction(103, 100) * (Fraction(1, 96) + b * Fraction(20, 19) ** 2)
print("Theorem 1.2: left coefficient %.5f > .187, right %.5f < .184" % (left, right)); assert left > Fraction(187, 1000) and right < Fraction(184, 1000)
us3, l3 = Q(Fraction(9, 8)) ** Q(Fraction(3, 5)), Q(Fraction(7, 8)) ** Q(Fraction(3, 5))
assert ((us3 - l3) / (us3 + l3)) ** 2 < Q(Fraction(1, 144)); print("V_2 <= V/144 ok")
# decrease of |t_j|
j, n = sp.symbols('j n')
assert sp.expand(j * (j + n - 2) * (j + n - 1) - (j + 2) * (j + n) * (j + 1) - ((n - 6) * j * (j + n) - 2 * n)) == 0
print("|t_j| decreasing: identity ok")
# (8) scalar identity in 22.3
y, xi = sp.symbols('y xi')
l0 = 1 / (xi ** 2 * (1 + 2 * xi)); k = (1 + 2 * xi + 3 * xi ** 2) * l0
assert sp.simplify(y * (1 - k * (y - 1) + l0 * (y ** 3 - 1)) - 1 - l0 * (y - 1) * (y - xi) ** 2 * (y + 1 + 2 * xi)) == 0
print("identity y[1-k(y-1)+l0(y^3-1)]-1 = l0 (y-1)(y-xi)^2(y+1+2xi) ok")
# plateau moments 21.3
t, e = sp.symbols('t e')
for nn in (3, 6, 9):
    for jj in (0, 2, 4):
        a = sp.integrate(sp.expand(t ** jj * (1 - (1 - e) * t) ** (nn - 1)), (t, 0, 1))
        c = sum(sp.binomial(i + jj, jj) * e ** i for i in range(nn)) / (nn * sp.binomial(nn + jj, jj))
        assert sp.simplify(a - c) == 0
print("I_j(e') closed form ok")
# J_j(d) of 21.1 against direct integration, and C_* bounds
d = sp.symbols('d')
for nn in (4, 7):
    for jj in (0, 2, 4):
        s = sp.symbols('s')
        direct = (1 - d) ** (jj + 1) / (jj + 1) + sp.integrate(sp.expand(((1 - d) + nn * d * s) ** jj * (1 - s) ** (nn - 1)), (s, 0, 1)) * nn * d
        tot = 0
        for l_ in range(jj + 1):
            pr = 1
            for i in range(1, l_ + 1):
                pr *= 1 + sp.Rational(i, nn)
            tot += sp.binomial(jj, l_) * (1 - d) ** (jj - l_) * d ** l_ * sp.factorial(l_) / pr
        assert sp.expand(direct - (1 - d) ** (jj + 1) / (jj + 1) - d * tot) == 0
print("J_j(d) ok")


def Cstar(n):
    a0 = arb.pi().sqrt() / 2 * (Q(Fraction(n + 1, 2)).lgamma() - Q(Fraction(n, 2) + 1).lgamma()).exp()
    chi = Fraction(n + 4, 3 * (n + 2))
    J = lambda jj, x: Q(1) * (1 - x) ** (jj + 1) / (jj + 1) + x * sum((Q(sp.binomial(jj, l_)) * (1 - x) ** (jj - l_) * x ** l_ * Q(sp.factorial(l_)) / prod(1 + Q(Fraction(i, n)) for i in range(1, l_ + 1)) for l_ in range(jj + 1)), arb(0))
    P = lambda x: Q(chi) * J(4, x) - J(2, x) ** 2
    lo_, hi_ = Fraction(300, 1000), Fraction(315, 1000)
    assert (P(Q(lo_)) < 0 and P(Q(hi_)) > 0) or (P(Q(lo_)) > 0 and P(Q(hi_)) < 0), (n, P(Q(lo_)), P(Q(hi_)))
    s0 = P(Q(lo_)) < 0
    for _ in range(40):
        m = (lo_ + hi_) / 2
        if bool(P(Q(m)) < 0) == bool(s0):
            lo_ = m
        else:
            hi_ = m
    return a0 * ((n + 2) * J(2, fival(lo_, hi_))).sqrt()


def prod(it):
    p = arb(1)
    for v in it:
        p *= v
    return p


vals = {n: Cstar(n) for n in range(14, 26)}
print("C_* (lower bound of C, Section 19.1):", {n: round(lo(v), 5) for n, v in vals.items()})
assert all(vals[n] > Q("0.85") for n in range(16, 21)) and all(vals[n] > Q("0.848") for n in range(21, 26))

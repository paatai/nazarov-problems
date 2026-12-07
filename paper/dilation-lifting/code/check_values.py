"""Recompute the numerical values quoted in the paper (Sections 6-9).

Single-threaded; needs only the Python standard library and mpmath.
Usage: python3 check_values.py > check_values_output.txt
"""
from fractions import Fraction as F

import mpmath as mp

mp.mp.dps = 30


def phi(kappa, u, delta):
    """phi_kappa(u) = (delta u^kappa + 1 - delta)^(1/kappa), kappa != 0."""
    return (delta * u ** kappa + 1 - delta) ** (1 / kappa)


def phi_exact_m1(u, delta):
    """phi_{-1}(u) in exact rational arithmetic."""
    return 1 / (delta / u + 1 - delta)


print("== Proposition 6.2: V = 1+|x|, m = 1, delta = 1/2, b = -2")
G = 1 - F(1, 2) * F(1, 3)  # 1 - (1/2) * int_2^oo (1+x)^-2 dx
print("G(b) =", G, " phi_{-1}(G(b)) =", phi_exact_m1(G, F(1, 2)))
closed = mp.sqrt(2) * (mp.pi + 2) / 8
quad = mp.quad(lambda s: mp.sqrt(1 - mp.e ** (-2 * s) / 2) * mp.e ** (-s), [0, mp.inf])
print("closed form sqrt2(pi+2)/8 =", mp.nstr(closed, 20))
print("quadrature                =", mp.nstr(quad, 20))
print("10/11                     =", mp.nstr(mp.mpf(10) / 11, 20), " closed < 10/11:", closed < mp.mpf(10) / 11)

print()
print("== Remark 6.4(i): V = max(1, 1-x) on (-oo, R), m = 1, b = 0, delta = 1/2")
for R in [2, 3, 4, 5, 10, 30, 100, 1000]:
    R = mp.mpf(R)
    G = R / (1 + R)
    target = phi(-1, G, mp.mpf(1) / 2)
    bessel = mp.e ** (1 / (2 * R)) * mp.besselk(1, 1 / (2 * R)) / (2 * (1 + R))
    quadv = mp.quad(lambda s: mp.sqrt(R * s * (1 + R * s)) * mp.e ** (-s), [0, 1, 10, mp.inf]) / (1 + R)
    print("R = %5d  gamma value (Bessel) = %s  (quadrature) = %s  target = %s  value - target = %s"
          % (int(R), mp.nstr(bessel, 15), mp.nstr(quadv, 15), mp.nstr(target, 15), mp.nstr(bessel - target, 5)))

print()
print("== Remark 6.4(ii): V = max(1-x, 1+x/100) on (-oo, 10), m = 1, b = delta = 1/100")
b = mp.mpf(1) / 100
delta = mp.mpf(1) / 100
Zmu = mp.mpf(111) / 11


def Zs(s):
    return mp.e ** (-s) / s + (100 / s) * mp.e ** (-s) * (1 - mp.e ** (-s / 10))


def right_mass(s):
    return (100 / s) * (mp.e ** (-s * (1 + b / 100)) - mp.e ** (-s * mp.mpf(11) / 10))


def integrand(s):
    return (right_mass(s) / Zs(s)) ** delta * s * Zs(s) / Zmu


value = mp.quad(integrand, [0, 0.1, 1, 10, 100, mp.inf])
Gb = F(99000, 110011)
target = phi_exact_m1(Gb, F(1, 100))
print("gamma certificate value =", mp.nstr(value, 20))
print("target phi_{-1}(G(b))   =", mp.nstr(mp.mpf(target.numerator) / target.denominator, 20), "=", target)
print("difference              =", mp.nstr(value - mp.mpf(target.numerator) / target.denominator, 6))

print()
print("== Example 8.6 (exact rational arithmetic)")
Z = F(111, 11)
bq = F(1, 100)
dq = F(1, 100)
# G(b) = (1/Z) int_b^10 (1+x/100)^-2 dx = (100/Z) (1/(1+b/100) - 1/(1+10/100))
Gb = (100 / Z) * (1 / (1 + bq / 100) - 1 / (1 + F(10, 100)))
muJ = 1 - Gb
Vb = 1 + bq / 100  # V(b) = max(1-b, 1+b/100)
# {V < V(b)} on J is (-(Vb-1), b); int of V^-2 there:
left = 1 - 1 / Vb  # int_{-(Vb-1)}^0 (1-x)^-2 dx
right = 100 * (1 - 1 / Vb)  # int_0^b (1+x/100)^-2 dx
length = (Vb - 1) + bq
cap = (left + right - length / Vb ** 2) / Z
ph = phi_exact_m1(Gb, dq)
margin = 1 - dq * muJ - (1 - dq) * cap - ph
print("Z =", Z, " G(b) =", Gb, " mu(J) =", muJ)
print("int_J (p - p(b))_+ =", cap)
print("phi_{-1}(G(b)) =", ph)
print("margin 1 - delta mu(J) - (1-delta) cap - phi =", margin, "=", mp.nstr(mp.mpf(margin.numerator) / margin.denominator, 12))

print()
print("== Example after Proposition 8.7: m = 1, eps = 100, a = 1, b = 1, delta = 1/2")
eps, a, bb, dd, m = mp.mpf(100), mp.mpf(1), mp.mpf(1), mp.mpf(1) / 2, 1
theta = eps / (eps + a)
val_closed = theta ** dd * (1 + dd * a * bb) ** (-m)
Gb = theta * (1 + a * bb) ** (-m)
target = phi(-1, Gb, dd)


def Z2(s):
    return mp.e ** (-s) * (1 / eps + 1 / a) / s


def W2(s):  # density of W(ds), formula (6.3)
    return s ** m * Z2(s) / (mp.gamma(m + 1) * (1 / eps + 1 / a) / m)


def right2(s):  # nu_s([b, oo))
    return (mp.e ** (-s * (1 + a * bb)) / (s * a)) / Z2(s)


val_quad = mp.quad(lambda s: right2(s) ** dd * W2(s), [0, 1, 10, mp.inf])
print("value theta^delta (1+delta a b)^-m =", mp.nstr(val_closed, 15), " by quadrature:", mp.nstr(val_quad, 15))
print("target phi_{-1}(G(b))             =", mp.nstr(target, 15))

print()
print("== Bound after Proposition 7.5: kappa = 1/2, density 1 - x/2 on (0,2), b = 1, delta = 1/2")
G = mp.mpf(1) / 4
lmax = min(mp.mpf(1) / 2 * 1, 1 - G)
bound = (1 - dd) * lmax + (1 - lmax) ** (1 - dd) * G ** dd
print("phi_{1/2}(1/4) =", mp.nstr(phi(mp.mpf(1) / 2, G, dd), 10), " G^delta =", mp.nstr(G ** dd, 10),
      " l_max =", mp.nstr(lmax, 10), " bound =", mp.nstr(bound, 10))

"""Hostile audit A (literature): is the one-parameter family of inviscid steady Sivashinsky flame slopes of
Joulin-Denet, Phys. Rev. E 78 (2008) 016315 (arXiv:0806.4338), eq. (35),
    phi_x(x) = -(1/pi) sign(xi) log((cosh xi + 1)/(cosh xi - 1)),   tan(x/2) = A sinh(xi),  0 < A <= 1,  |x| < pi,
equal (after u -> -u and x -> 2 pi t) to the Moebius members  Im q(I^*),  I(z) = (z - a)/(1 - a z),  of Proposition 3
of constructor_A.md (q(z) = 1 + (8/pi^2) artanh(sqrt z)^2)?  For A = 1 it is -V (checked in tfh_compare.py).
We fit a for each A at one point and then compare at other points; also check the constant C = Re q(I(0)) - 1/2
against the flame speed V = 2 N nu (1 - N nu), sin(pi N nu) = A (Joulin-Denet (31), (40)).
"""
from mpmath import mp, mpf, mpc, sqrt, atanh, log, cosh, asinh, tan, pi, exp, findroot, asin, sin

mp.dps = 25


def q(z):
    return 1 + 8 / pi ** 2 * atanh(sqrt(z)) ** 2


def w_mobius(t, a):
    z = exp(2j * pi * t)
    return (q((z - a) / (1 - a * z))).imag


def w_jd(t, A):
    x = 2 * pi * t  # in (-pi, pi)
    xi = asinh(tan(x / 2) / A)
    s = 1 if xi > 0 else -1
    return (1 / pi) * s * log((cosh(xi) + 1) / (cosh(xi) - 1))  # = -phi_x


for A in [mpf("0.3"), mpf("0.7"), mpf("0.95")]:
    t0 = mpf("0.21")
    a = findroot(lambda a: w_mobius(t0, a) - w_jd(t0, A), mpf("0.1"))
    errs = [abs(w_mobius(t, a) - w_jd(t, A)) for t in [mpf("0.02"), mpf("0.1"), mpf("0.33"), mpf("0.45"), mpf("-0.17")]]
    Nnu = asin(A) / pi
    C_moeb = (q(-a)).real - mpf(1) / 2
    print("A =", A, " fitted a =", mp.nstr(a, 15), " max mismatch at 5 other points =", mp.nstr(max(errs), 3),
          " C (Prop. 3) =", mp.nstr(C_moeb, 15), " flame speed 2Nnu(1-Nnu) =", mp.nstr(2 * Nnu * (1 - Nnu), 15))

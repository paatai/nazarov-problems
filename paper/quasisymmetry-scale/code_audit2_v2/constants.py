"""Recompute the numerical constants of version 2 (sections 2, 6, 7, 8, 10, appendix).

Run: python3 constants.py   (mpmath; single-threaded; evidence/arithmetic checks only)
"""
from mpmath import mp, mpf, sqrt, pi, exp, cosh, cos, sin, log, besseljzero, besselj, quad, inf
from mpmath import erfc, findroot, diff, tan, asin

mp.dps = 30

import sys
from scipy.special import jv
from scipy.optimize import brentq


def jzero1(nu):
    """First positive zero of J_nu (scipy), bracketed near the DLMF 10.21.40 expansion."""
    g = nu + 1.8557571 * nu ** (1 / 3) if nu > 0 else 2.4
    lo, hi = max(nu, 1e-9) + 1e-9, g + 3.0
    # step from just above nu until the sign changes
    x, step = lo, 0.01 * max(1.0, nu ** (1 / 3))
    fx = jv(nu, x)
    while True:
        y = x + step
        fy = jv(nu, y)
        if fx * fy <= 0:
            return brentq(lambda t: jv(nu, t), x, y, xtol=1e-14)
        x, fx = y, fy


print("== Bessel zeros ==")
for k in range(0, 5):
    print(f"j_{{{k},1}} =", besseljzero(k, 1))
sys.stdout.flush()
print("j_{0,2} =", besseljzero(0, 2), "  j_{1,2} =", besseljzero(1, 2))
print("j_{1/2,1} =", besseljzero(mpf(1) / 2, 1), " (pi =", +pi, ")")
# j_{nu,1} > nu for a range of nu, and the 10.21.40 coefficient
for nu in [0.5, 1, 2, 5, 10, 50, 100, 1000]:
    j = jzero1(nu)
    print(f"nu={nu}: j={j:.6f}, j-nu={j-nu:.6f}, (j-nu)/nu^(1/3)={(j-nu)/nu**(1/3):.6f}")
sys.stdout.flush()

print("\n== Section 6 (jump function) ==")
c0 = 1 / (2 * sqrt(3 * pi))
print("1/(2 sqrt(3 pi)) =", c0)
g1 = (4 * pi / 3) * mpf('0.16288') * sqrt(2 * pi)
print("||g||_1 coefficient (4pi/3)*0.16288*sqrt(2pi) =", g1, " -> paper 1.72;  exact c0 version:",
      (4 * pi / 3) * c0 * sqrt(2 * pi))
wg_inf = mpf('0.16288') * (1 / sqrt(exp(1)) + 4 * pi / 3)
print("||wg||_inf coefficient =", wg_inf, " (paper 0.782)")
wg_1 = (4 * pi / 3) * mpf('0.16288') * (2 + (4 * pi / 3) * sqrt(2 * pi))
print("||wg||_1 coefficient =", wg_1, " (paper 8.53)")
v_inf = 2 * mpf('0.163') + mpf('1.72') / pi
print("|v| coefficient 2*0.163+1.72/pi =", v_inf, " (paper 0.88)")
zv = mpf('1.72') / pi + 2 * mpf('0.782') + mpf('8.53') / pi
print("|zeta v| coefficient =", zv, " (paper 4.9)")
u0 = findroot(lambda u: u * tan(u) - 1, 1.2)
print("max u/cosh u at u =", u0, " value", u0 / cosh(u0), " 2*max =", 2 * u0 / cosh(u0), " (paper < 1.3255)")
s1 = (mpf('1.3255') + 4 * pi / 3) / sqrt(2 * pi)
print("(S1) coefficient (1.3255+4pi/3)/sqrt(2pi) =", s1, " (paper <= 2.2)")
print("(S3): 4/sqrt(pi)+1.05 =", 4 / sqrt(pi) + mpf('1.05'), " (<= 5)")
print("|v| <= 0.88 e^{-3} at A=1:", mpf('0.88') * exp(-3), " (paper |S| <= |s|+1.05)")
print("slope of the piecewise linear chi: 1/(2pi/3-0.2) =", 1 / (2 * pi / 3 - mpf('0.2')))

print("\n== Section 7 (Theorem B) ==")
print("int_0^inf y erfc(y) dy =", quad(lambda y: y * erfc(y), [0, inf]))
print("6.4 = 1/(1-27/32) =", 1 / (1 - mpf(27) / 32))
# exact threshold for 4.04 log(lambda_n) <= 8.1 log n
for n in range(45, 56):
    lam = n * (n + 1)
    print(n, "4.04 log lam <= 8.1 log n:", 4.04 * log(lam) <= 8.1 * log(n), "  n log n =", n * log(n))
print("Theorem A conversion 17 log lam <= 35 log n at n = e^8 ~ 2981:", 17 * log(2981 * 2982) <= 35 * log(2981))

print("\n== Section 8 (Theorem B_k) ==")
print("27*1.0074/32 =", mpf(27) * mpf('1.0074') / 32)
print("1/0.15 =", 1 / mpf('0.15'))
for k in [1, 2, 3, 4]:
    s0 = (pi / 2) / sin(pi / (2 * k))
    print(f"k={k}: s0 = {s0}, k <= s0 <= pi k/2: {k <= s0 <= pi*k/2}")
# Remark 8.8: k = 2 bound and k = 3 maximum along [0,P_0]
print("M_1 bound 1 + 0.88 e^{-3} =", 1 + mpf('0.88') * exp(-3))
print("M_2 bound (2+0.88e^{-3})^2 =", (2 + mpf('0.88') * exp(-3)) ** 2, " 2.05^2 =", mpf('2.05') ** 2)
for k in [3, 4, 5]:
    s0 = (pi / 2) / sin(pi / (2 * k))
    best = (mpf(-10), None)
    N = 4000
    for i in range(N + 1):
        s = s0 * i / N
        z = s * mp.expjpi(mpf(1) / (2 * k))
        for l in range(k):
            w = z * mp.expjpi(-mpf(l) / k)
            val = 2 * (cosh(w.real) * cos(w.imag) - 1)
            if val > best[0]:
                best = (val, (s, l))
    print(f"k={k}: max over [0,P_0] and factors of 2(cosh x' cos y' - 1) = {best[0]} at |zeta|={best[1][0]}, l={best[1][1]}")
# cosh x cos x <= 1 on [0, pi/2]
mx = max(cosh(mpf(i) / 1000 * pi / 2) * cos(mpf(i) / 1000 * pi / 2) for i in range(1001))
print("max_{[0,pi/2]} cosh x cos x =", mx)

print("\n== Remark 8.7: k(c) ==")
a = 1.8557571
for c in [10, 30, 100, 300]:
    k = max(1, int(c - 3 * c ** (1 / 3)))
    while k > 1 and jzero1(k - 1) > c:
        k -= 1
    while jzero1(k) <= c:
        k += 1
    print(f"c={c}: k(c)={k}, c - a c^(1/3) = {c - a*c**(1/3):.3f}, ceil(c)={int(-(-c//1))}")
sys.stdout.flush()

print("\n== Section 10 ==")
print("a_n >= 1 - c^2/(6n^2): sin x >= x - x^3/6 (checked at x=1, 2, 3):",
      [sin(x) / x >= 1 - x**2 / 6 for x in [mpf(1), mpf(2), mpf(3)]])
print("tan t <= 2t on [0,1]: tan(1) =", tan(1), "<= 2")
print("Lambda_1(3.83) =", 2 * besselj(1, 3.83) / 3.83, "; rim background -2*3*Lambda_1(3.83) =",
      -6 * 2 * besselj(1, 3.83) / 3.83)
print("j_{1,1} - 3.83 =", besseljzero(1, 1) - mpf('3.83'))
print("(2.5/1.5)^2 =", (mpf('2.5') / mpf('1.5')) ** 2, "; 0.1018/0.0334 =", mpf('0.1018') / mpf('0.0334'))
A = mpf('1.5')
print("A=1.5: 0.88e^{-3A^2}/A =", mpf('0.88') * exp(-3 * A**2) / A, "; 4.9 e^{-3A^2}/A =", mpf('4.9') * exp(-3 * A**2) / A)

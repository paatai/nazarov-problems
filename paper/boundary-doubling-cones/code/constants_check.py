"""Numerical sanity checks of the explicit constants in main.tex.

No proof in the paper depends on this script; every inequality checked here
is also proved by hand in the paper.  Run with
    nice -n 10 python3 constants_check.py > constants_check_output.txt
Standard library only, single core.
"""

import math
import random
from fractions import Fraction

LOG2 = math.log(2.0)


def a_of_tau(t):
    """Height of the auxiliary centre in Proposition 4.3: a(t) = 8t/(1+2t)."""
    return 8.0 * t / (1.0 + 2.0 * t)


def kappa(a):
    """kappa(a) = log((2+a)/(1-a)) / log((4-a)/(2+a))."""
    return math.log((2.0 + a) / (1.0 - a)) / math.log((4.0 - a) / (2.0 + a))


def section(title):
    print()
    print("== " + title)


section("Proposition 4.3: one-scale constant")
print("a(1/64) =", Fraction(8, 64) / (1 + Fraction(2, 64)), "(exact; expected 4/33)")
n = 200000
worst = 0.0
worst_tau = None
violations = 0
for i in range(1, n):
    t = (i / n) / 64.0
    q = (kappa(a_of_tau(t)) - 1.0) / t
    if q > worst:
        worst, worst_tau = q, t
    if kappa(a_of_tau(t)) > 1.0 + 32.0 * t:
        violations += 1
print("grid of %d values of tau in (0,1/64)" % (n - 1))
print("max (kappa(a(tau))-1)/tau = %.6f at tau = %.6g" % (worst, worst_tau))
print("violations of kappa(a(tau)) <= 1 + 32 tau:", violations)
for t in (1e-4, 1e-6, 1e-8):
    print("tau = %g: (kappa(a(tau))-1)/tau = %.6f" % (t, (kappa(a_of_tau(t)) - 1.0) / t))
print("limit 18/log 2 = %.6f" % (18.0 / LOG2))
for t in (1e-4, 1e-6):
    print("centre height 16 tau (as in LMNN), tau = %g: (kappa(16 tau)-1)/tau = %.6f"
          % (t, (kappa(16.0 * t) - 1.0) / t))
print("limit 36/log 2 = %.6f" % (36.0 / LOG2))

section("Elementary bounds used for kappa(a) - 1 <= 3.99 a on [0, 4/33]")
amax = 4.0 / 33.0
print("95/58 =", 95 / 58, " (1/2 + 33/29 =", 0.5 + 33 / 29, ")")
print("97/128 =", 97 / 128, " (33/128 + 1/2 =", 33 / 128 + 0.5, ")")
den_lb = LOG2 - (97.0 / 128.0) * amax
print("log 2 - (97/128)(4/33) = %.7f" % den_lb)
coef = (95.0 / 58.0 + 97.0 / 128.0) / 0.6012
print("(95/58 + 97/128)/0.6012 = %.5f ; times 8 = %.4f" % (coef, 8 * coef))
bad = 0
m = 100000
for i in range(m + 1):
    a = amax * i / m
    num = math.log((2 + a) / (1 - a))
    dnm = math.log((4 - a) / (2 + a))
    if num > LOG2 + (95 / 58) * a + 1e-15 or dnm < LOG2 - (97 / 128) * a - 1e-15:
        bad += 1
    if kappa(a) - 1.0 > 3.99 * a + 1e-15:
        bad += 1
print("grid violations of the three inequalities:", bad)

section("Choice of sigma in the proof of Proposition 4.3")
bad = 0
for i in range(1, 2001):
    tp = (i / 2001.0) / 64.0
    for j in range(1, 201):
        a = a_of_tau(tp) + (0.125 - a_of_tau(tp)) * j / 201.0
        lo, hi = 4.0 - a, min(4.0, a / (2.0 * tp))
        if not lo < hi:
            bad += 1
        if not a + 1.0 / 32.0 + 4.0 < 8.0:
            bad += 1
print("cases with empty interval ((4-a), min(4, a/(2 tau'))) or B(x1,sigma) not in B(z_n,8rho):", bad)
print("48 tau' < 3/4 for tau' < 1/64:", 48.0 / 64.0 < 0.75 or 48.0 / 64.0 == 0.75)

section("Corollaries 4.5, 4.7 and Lemma 4.6")
print("32/log 2 = %.5f < 47" % (32.0 / LOG2))
print("47 * 4/3 = %.4f < 63" % (47.0 * 4.0 / 3.0))
print("17*sqrt(2) = %.4f < 25" % (17.0 * math.sqrt(2.0)))
print("under (H): 25 * 3R/100 = 0.75 R and R/4 + 0.75 R = R; 17 * R/100 + R/4 < R:", 17 / 100 + 1 / 4 < 1)

section("Corollary 4.8: closed forms of int_r^rho0 taubar(t) dt/t (rho0 = 1)")


def integral(f, r, steps=200000):
    # midpoint rule in s = log t on [log r, 0]
    lo = math.log(r)
    h = -lo / steps
    return sum(f(math.exp(lo + (k + 0.5) * h)) for k in range(steps)) * h


c, gam = 0.01, 0.5
for r in (1e-3, 1e-8):
    L = math.log(math.e / r)
    i1 = integral(lambda t: c, r)
    i2 = integral(lambda t: c / math.log(math.e / t), r)
    i3 = integral(lambda t: c * math.log(math.e / t) ** (-gam), r)
    print("r = %g: const %.8f vs %.8f; 1/log %.8f vs %.8f; log^-1/2 %.8f vs %.8f"
          % (r, i1, c * math.log(1 / r), i2, c * math.log(L), i3,
             c / (1 - gam) * (L ** (1 - gam) - 1)))

section("Theorem C: reflection across the graph")
random.seed(1)
worst = 0.0
for _ in range(100000):
    b = random.uniform(-50, 50)
    # DR = [[1, 0], [2b, -1]]; operator norm squared = largest eigenvalue of DR^T DR
    m11, m12, m22 = 1 + 4 * b * b, -2 * b, 1.0
    tr, det = m11 + m22, m11 * m22 - m12 * m12
    lam = 0.5 * (tr + math.sqrt(tr * tr - 4 * det))
    worst = max(worst, abs(lam - (abs(b) + math.sqrt(1 + b * b)) ** 2) / lam)
print("max relative error of |DR|^2 = (|b| + sqrt(1+b^2))^2 over 1e5 samples: %.2e" % worst)
print("det DR = -1 (orientation reversing, Jacobian 1)")
for L in (0.5, 1.0, 10.0):
    print("L = %g: K_L = (L + sqrt(1+L^2))^2 = %.6f" % (L, (L + math.sqrt(1 + L * L)) ** 2))

section("Ball inclusions in Sections 5 and 8")
print("Theorem A (ii): 1/4 + 1/8 + 17/512 = %.5f < 1" % (1 / 4 + 1 / 8 + 17 / 512))
print("Proposition 5.1 (B2b): 1 + 17/64 = %.5f < 2" % (1 + 17 / 64))
print("Proposition 5.1 (B2): |q_hat| + 2 r' <= 4 + 16 = 20 < 24")

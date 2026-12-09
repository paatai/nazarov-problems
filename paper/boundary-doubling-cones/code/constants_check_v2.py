"""Numerical sanity checks of the explicit constants added in Section 9 of main.tex.

No proof in the paper depends on this script; every inequality checked here
is also proved by hand in the paper.  Run with
    nice -n 10 python3 constants_check_v2.py > constants_check_v2_output.txt
Standard library only, single core.
"""

import math
import random
from fractions import Fraction

LOG2 = math.log(2.0)


def kappa(a):
    """kappa(a) = log((2+a)/(1-a)) / log((4-a)/(2+a))."""
    return math.log((2.0 + a) / (1.0 - a)) / math.log((4.0 - a) / (2.0 + a))


def section(title):
    print()
    print("== " + title)


section("Theorem E: the function kappa and the thresholds")
print("4*theta/(1+theta) at theta = 1/32:", Fraction(4, 32) / (1 + Fraction(1, 32)), "(exact; expected 4/33)")
print("4*theta/(1+theta) < 1 iff theta < 1/3:", Fraction(4, 3) / (1 + Fraction(1, 3)), "at theta = 1/3")
print("3.99 * 4 =", Fraction(399, 100) * 4, "(expected 15.96)")
n = 200000
worst = 0.0
increasing = True
prev = kappa(0.0)
for i in range(1, n + 1):
    a = (i / n) * (4.0 / 33.0)
    k = kappa(a)
    if k < prev:
        increasing = False
    prev = k
    worst = max(worst, (k - 1.0) / a)
print("max (kappa(a)-1)/a on (0, 4/33]: %.6f (claimed < 3.99)" % worst)
print("kappa increasing on [0, 4/33] (grid):", increasing)
print("kappa(0) =", kappa(0.0))
worst_t = 0.0
for i in range(1, n + 1):
    t = (i / n) / 32.0
    worst_t = max(worst_t, (kappa(4 * t / (1 + t)) - 1.0) / t)
print("max (kappa(4t/(1+t))-1)/t on (0, 1/32]: %.6f (claimed <= 15.96)" % worst_t)

section("Corollary 9.5: iteration constant")
print("3.99/log 2 = %.6f (claimed < 5.76)" % (3.99 / LOG2))

section("Lemma 9.7: C <= (8320/3969)(1+L^2) when beta_1 <= 1/64")
print("2 * 65/63 * 64/63 =", Fraction(2 * 65 * 64, 63 * 63), "= %.6f (claimed < 2.1)" % (2 * 65 * 64 / 63 ** 2))
print("63^2 =", 63 ** 2, "; (64L+1)^2 + 63^2 = 4096 L^2 + 128 L + 3970")
print("65^2 (1+L^2) - (4096 L^2 + 128 L + 3970) = 129 L^2 - 128 L + 255;"
      " discriminant = %d (negative)" % (128 ** 2 - 4 * 129 * 255))
random.seed(1)
worst = 0.0
for _ in range(200000):
    L = random.choice([random.uniform(0, 2), random.uniform(0, 50), 10 ** random.uniform(-3, 3)])
    b1 = random.uniform(0, 1.0 / 64)
    Lam = (L + b1) / (1 - b1)
    C = 2 * math.sqrt(1 + L * L) * math.sqrt(1 + Lam * Lam) / (1 - b1)
    worst = max(worst, C / (1 + L * L))
print("max C/(1+L^2) over 2e5 samples with beta_1 <= 1/64: %.6f (claimed <= %.6f)" % (worst, 8320 / 3969))

section("Theorem F: constants")
cF = Fraction(1596, 100) * Fraction(8320, 3969)
print("c_F = 15.96 * 8320/3969 = %.6f (claimed < 33.46)" % float(cF))
print("theta_max = 8320/(3969*68) = %.6f (claimed < 1/32 = %.6f)" % (8320 / (3969 * 68), 1 / 32))
print("beta_1 <= sqrt(1+L^2)/(68(1+L^2)) <= 1/68 = %.6f < 1/64 = %.6f" % (1 / 68, 1 / 64))
m = max((1 + L) / (1 + L * L) for L in [i / 10000 for i in range(0, 200001)])
print("max_L (1+L)/(1+L^2) = %.6f (exact (1+sqrt 2)/2 = %.6f)" % (m, (1 + math.sqrt(2)) / 2))
print("beta(1+Lambda) <= 64 (1+L)/(63*68*(1+L^2)) <= %.6f (claimed < 0.02)" % (64 * m / (63 * 68)))
print("34(1+L^2) >= c_F (1+L^2): 34 >= %.4f" % float(cF))

section("Corollary F.1: iteration constant")
print("c_F/log 2 = %.6f (claimed < 48.3 < 49)" % (float(cF) / LOG2))

section("Lemma 9.9: geometry")
for L in (0.0, 0.5, 1.0, 3.0, 10.0, 100.0):
    I = math.ceil(math.log2(10 * L + 46))
    rho1 = 2 ** (I - 1) - 2
    print("L = %6g: I = %2d, 2^I = %6d >= 10L+46 = %7.1f, rho_1 = %6d >= 5L+21 = %7.1f >= 21;"
          " sqrt(25+(5L+6)^2) = %.3f <= 5L+11 = %.1f"
          % (L, I, 2 ** I, 10 * L + 46, rho1, 5 * L + 21, math.sqrt(25 + (5 * L + 6) ** 2), 5 * L + 11))
print("(5L+11)^2 - 25 - (5L+6)^2 = 50L + 60 >= 0")

section("Theorem G: scale bookkeeping")
print("sigma_j / r_j = 32/2^I <= 32/46 = %.4f < 1" % (32 / 46))
print("2^I lambda < 2^I sigma_j / 4 = 4 r_{j+1} <= R/4 (r_{j+1} <= R/16)")
print("2^(I-2) lambda < 2^(I-2) sigma_j / 4 = r_{j+1}")
print("Lambda_eta = exp(5.76 I_eta), 5.76 >= 3.99/log 2")

section("Remark G.1 and examples")
print("8 * (1/66) =", Fraction(8, 66), "(= 4/33)")
print("G.4: sin(alpha) >= 2 alpha/pi on [0, pi/2]: min over grid of sin(a) - 2a/pi = %.3e"
      % min(math.sin(a) - 2 * a / math.pi for a in [i * (math.pi / 2) / 10000 for i in range(10001)]))
print("G.4: for 4t <= rho/2, angles to q' are <= arcsin(1/2) = %.4f; pair angles <= %.4f <= pi/2 = %.4f"
      % (math.asin(0.5), 2 * math.asin(0.5), math.pi / 2))

"""Checks of the explicit numerical constants used in the proofs of the paper (single-threaded, a few seconds).

Each line prints a computed value and the inequality that the paper uses; the script exits with an error if a check fails.
Section and statement numbers refer to the compiled paper. Monte Carlo lines are evidence only.
"""
import math
import sys

import numpy as np
from mpmath import mp, mpf, exp as mexp, euler, loggamma, zeta as mzeta, quad, expint, inf, log as mlog

mp.dps = 30
GAMMA = float(euler)
FAILED = []


def check(name, ok, detail):
    print(f"[{'ok' if ok else 'FAIL'}] {name}: {detail}")
    if not ok:
        FAILED.append(name)


def eps(L2):
    """theta(a)^2 - 1 with a = L^2/2, computed as 2s + s^2, s = theta(a) - 1, to avoid cancellation for large a."""
    a = mpf(L2) / 2
    s = 2 * sum(mexp(-a * j * j) for j in range(1, 81))
    return 2 * s + s * s


# Lemma 2.4: phi(x) = log Gamma(1+x) + gamma x satisfies 0 <= phi(x) <= zeta(2) x^2 on |x| <= 1/2.
xs = [x for x in np.linspace(-0.5, 0.5, 2001) if abs(x) > 1e-9]
ratios = [float((loggamma(1 + mpf(x)) + euler * x) / (mpf(x) ** 2)) for x in xs]
check("Lemma 2.4", min(ratios) >= 0 and max(ratios) <= math.pi ** 2 / 6,
      f"min phi/x^2 = {min(ratios):.4f} >= 0, max phi/x^2 = {max(ratios):.4f} <= zeta(2) = {math.pi ** 2 / 6:.4f}")

# Lemma 3.4(a): Gershgorin constant eps_L.
for L2 in (math.pi, 3.17, 3.2, 4.0, 9.0):
    print(f"       eps_L at L^2 = {L2:.5f}: {float(eps(L2)):.6f}")
lo, hi = mpf(3), mpf(4)
for _ in range(80):
    mid = (lo + hi) / 2
    lo, hi = (mid, hi) if eps(mid) > 1 else (lo, mid)
check("Lemma 3.4(a), L^2 = 3.17", float(eps(3.17)) < 1, f"eps = {float(eps(3.17)):.6f} < 1; threshold eps_L = 1 at L^2 = {float(hi):.7f}")
q = math.exp(-3.17 / 2)
tail3 = sum(math.exp(-1.585 * j * j) for j in range(3, 40))
theta_hand = 1 + 2 * (0.20495 + 0.20495 ** 4 + 1e-6)
check("Lemma 3.4(a), hand bound at L^2 = 3.17",
      q <= 0.20495 and tail3 <= 1e-6 and theta_hand <= 1.41344 and 1.41344 ** 2 - 1 < 0.9979,
      f"e^(-1.585) = {q:.7f}, sum_(j>=3) = {tail3:.2e}, theta <= {theta_hand:.6f}, 1.41344^2 - 1 = {1.41344 ** 2 - 1:.5f}")
worst = max(float(eps(2 * a) * mexp(a)) for a in np.linspace(4.5, 80, 800))
check("Lemma 3.4(a), eps_L <= 4.05 e^(-L^2/2) for L >= 3", worst <= 4.05, f"max over a = L^2/2 >= 4.5 of eps e^a = {worst:.5f}")
a = 4.5
analytic = 4 * (1 + 2 * math.exp(-3 * a)) + 4 * math.exp(-a) * (1 + 2 * math.exp(-3 * a)) ** 2
check("Lemma 3.4(a), analytic constant", analytic <= 4.0445, f"4(1+2e^(-3a)) + 4e^(-a)(1+2e^(-3a))^2 at a = 4.5: {analytic:.6f} <= 4.0445")
e3 = float(eps(9.0))
check("Lemma 3.4(a), eps_3", e3 <= 0.045, f"eps_3 = {e3:.6f} <= 0.045")
check("Remark 1.5 / Cor. 3.6", True, f"pi/3.17 = {math.pi / 3.17:.5f}; pi/threshold = {math.pi / float(hi):.5f}")

# Corollary 3.7.
check("Cor. 3.7, log((1+e)/(1-e)) <= 2.1 e", 2 / (1 - 0.045) <= 2.1, f"2/(1-0.045) = {2 / 0.955:.4f}")
check("Cor. 3.7, pi^2/24 <= 0.42", math.pi ** 2 / 24 <= 0.42, f"pi^2/24 = {math.pi ** 2 / 24:.5f}")
v = 4 * math.pi / 9 * (2.6 * 0.045 + 0.42)
check("Cor. 3.7(a)", v <= 0.75 and 6.75 / math.pi <= 2.2, f"(4pi/9)(2.6*0.045 + 0.42) = {v:.5f} <= 0.75; 6.75/pi = {6.75 / math.pi:.4f} <= 2.2")
check("Cor. 3.7(b)", 144 / 4.05 >= 35.5 and 10.4 * 3.36 <= 35.5,
      f"144/4.05 = {144 / 4.05:.3f} >= 35.5; 10.4*3.36 = {10.4 * 3.36:.3f} <= 35.5")
check("Cor. 3.7(b) / Remark 3.8", 3.36 * 9 <= 30.24, f"3.36*9 = {3.36 * 9:.2f}")
check("Cor. 3.7(b), L^2 = 9 near the top of the range", 2 * math.log(144 / 1.68 ** 2) < 9,
      f"2 log(144/1.68^2) = {2 * math.log(144 / 1.68 ** 2):.4f} < 9")

# Lemma 4.1 (Poisson tails) and the parameters.
check("Section 4.1, n0 <= 2.125 rho^2, 2 sqrt(n0) < 3 rho", 2 * math.sqrt(2.125) < 3 and 4 * 2.125 <= 9,
      f"2 sqrt(2.125) = {2 * math.sqrt(2.125):.4f} < 3; 4*2.125 = 8.5 <= 9")
check("Lemma 4.1(P1)", 27 / 8 >= 2, "27/8 >= 2")

# Lemma 4.3(a): E log|b + zeta| = -gamma/2 + (1/2) Ein(|b|^2), checked by quadrature against the radial formula.
for b2 in (0.0, 0.3, 1.0, 4.0):
    lhs = 0.5 * float(quad(lambda v: max(mlog(b2) if b2 > 0 else -inf, mlog(v)) * mexp(-v), [0, b2 if b2 > 0 else 1, inf]))
    rhs = -GAMMA / 2 + 0.5 * float(quad(lambda v: (1 - mexp(-v)) / v, [0, b2])) if b2 > 0 else -GAMMA / 2
    check(f"Lemma 4.3(a), |b|^2 = {b2}", abs(lhs - rhs) < 1e-12, f"(1/2)E max(log|b|^2, log E) = {lhs:.12f}, formula = {rhs:.12f}")

# Lemma 4.3(b): constants in the variance bound.
v1 = math.log(2) ** 2 + (4 / math.e) * (math.log(2) + 0.5) / 4
check("Lemma 4.3(b)", v1 <= 0.92 and abs(4 / math.e - max(y * math.exp(-y / 4) for y in np.linspace(0.01, 50, 100001))) < 1e-6,
      f"(log 2)^2 + (4/e)(log 2 + 1/2)/4 = {v1:.5f} <= 0.92; max_y y e^(-y/4) = 4/e = {4 / math.e:.5f}")
rng = np.random.default_rng(2026)
z = (rng.standard_normal(1_000_000) + 1j * rng.standard_normal(1_000_000)) / math.sqrt(2)
mc = [float(np.var(np.log(np.abs(b + z)))) for b in (0.0, 0.5, 1.0, 2.0, 5.0)]
check("Lemma 4.3(b), Monte Carlo (evidence)", max(mc) <= 2,
      "Var log|b+zeta| at |b| = 0, .5, 1, 2, 5: " + ", ".join(f"{x:.4f}" for x in mc) + f"  (pi^2/24 = {math.pi ** 2 / 24:.4f})")

# Proposition 4.4.
c1 = 1.5 * math.log(2) + GAMMA / 2
c2 = math.log(2) + GAMMA / 2
check("Prop. 4.4 (E1)", c1 <= 1.33, f"(3/2) log 2 + gamma/2 = {c1:.5f} <= 1.33")
check("Prop. 4.4 (E2)", c2 <= 0.99 and 0.99 * 7 <= 7 and 0.99 * 4 * math.pi <= 12.5,
      f"log 2 + gamma/2 = {c2:.5f} <= 0.99; 0.99*4*pi = {0.99 * 4 * math.pi:.4f} <= 12.5")
check("Prop. 4.4 (E3)", math.exp(-9 / 8) < 0.5 and 4 * math.sqrt(2) <= 6,
      f"e^(-9/8) = {math.exp(-9 / 8):.5f} < 1/2; 4 sqrt 2 = {4 * math.sqrt(2):.4f} <= 6")
for G in (0.1, 1.0, 10.0, 100.0, 1e4):
    ok = lambda n: G * (1 + n) * 32 * math.pi / 9 * math.exp(-9 * n / 8) <= 1 and 4 * G * G * (64 * math.pi / 9) ** 2 * math.exp(-9 * n / 8) <= 1
    n = 1
    while not all(ok(m) for m in range(n, n + 400)):
        n += 1
    print(f"       n_*(G) for G = {G:g}: {n}")

# Corollaries 4.5, 4.6.
check("Cor. 4.5", 2.68 + math.log(2) <= 3.4, f"2.68 + log 2 = {2.68 + math.log(2):.5f} <= 3.4")

# Proposition 4.8 and Corollary 4.9.
check("Prop. 4.8(ii)", 64 * math.pi / 9 <= 23 and 1 - math.exp(-0.2) <= 0.5,
      f"2*(32 pi/9) = {64 * math.pi / 9:.4f} <= 23; 1 - e^(-0.2) = {1 - math.exp(-0.2):.4f} <= 1/2")
check("Prop. 4.8(iii)", math.pi ** 4 * math.exp(0.2) / 24 <= 5, f"pi^4 e^0.2 / 24 = {math.pi ** 4 * math.exp(0.2) / 24:.5f} <= 5")
f = lambda a: a * (1 - a * a * math.exp(2 * a))
fp = lambda a: 1 - 3 * a * a * math.exp(2 * a) - 2 * a ** 3 * math.exp(2 * a)
check("Cor. 4.9", f(0.1) > 0.096 and min(fp(t) for t in np.linspace(0, 0.1, 1001)) > 0,
      f"f(0.1) = {f(0.1):.6f} > 0.096 = 2*0.04*1.2; min f' on [0, 0.1] = {min(fp(t) for t in np.linspace(0, 0.1, 1001)):.4f} > 0")
k = 8 / (1 - 0.01 * math.exp(0.2)) ** 2
check("Cor. 4.9, constant", k <= 8.21, f"8/(1 - 0.01 e^0.2)^2 = {k:.5f} <= 8.21")

# Corollary 1.4 and the comparison with Gaussian rates (consistency, Section 7).
sigma = math.sqrt(float(mzeta(3)) / (16 * math.pi))
print(f"       sigma = sqrt(zeta(3)/(16 pi)) = {sigma:.6f}; 8 sigma = {8 * sigma:.5f}")
check("Section 7, Gaussian rate below the tilt bound", 8 / float(mzeta(3)) <= 8.21,
      f"8/zeta(3) = {8 / float(mzeta(3)):.4f} <= 8.21 (uses ||Lap h||_2^2 >= pi eta^2 A_eta^2)")
check("Section 7, Gaussian rate above the Cor. 3.7(b) bound", math.pi / (3.36 * 9) <= 8 * math.pi / float(mzeta(3)) / math.pi,
      f"pi/(3.36*9) = {math.pi / (3.36 * 9):.4f} <= 8/zeta(3) = {8 / float(mzeta(3)):.4f} (uses ||Lap h||_2^2 <= pi R0^2 G^2)")

print("\nALL CHECKS PASSED" if not FAILED else f"\nFAILED: {FAILED}")
sys.exit(1 if FAILED else 0)

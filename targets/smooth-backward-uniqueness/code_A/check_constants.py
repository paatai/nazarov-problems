"""Checks of the numerical constants used in constructor_A.md, Theorem A (evidence for the arithmetic only)."""
import itertools
import math

from mpmath import mp, zeta

mp.dps = 30
Z = float(zeta(1.5))
print("zeta(3/2) =", Z)

# (1) Phi(theta)/theta = sum_{l>=2} l^3 theta^(l-2) <= 10 for theta <= 1/16
s = sum(l**3 * (1 / 16) ** (l - 2) for l in range(2, 400))
print("Phi(1/16)/(1/16) =", s, "<= 10:", s <= 10)

# (2) (k/(k-1))^(2k-1) <= 2 e^2 and (k/(k-1))^(2k-3) <= e^2 for k >= 2
e2 = math.e**2
print("max_k (k/(k-1))^(2k-1) =", max((k / (k - 1)) ** (2 * k - 1) for k in range(2, 10**5)), "<= 2e^2 =", 2 * e2)
print("max_k (k/(k-1))^(2k-3) =", max((k / (k - 1)) ** (2 * k - 3) for k in range(2, 10**5)), "<= e^2 =", e2)

# (3) final inequality of the induction step, gamma <= 1/4, Q >= 40, eta <= 1/8
g, Q, eta = 0.25, 40.0, 0.125
lhs = e2 * (2 * eta**2 + 32 * ((1 + g) ** 2 + eta**2) / Q**2)
print("induction step: lhs =", lhs, "<= (1-g)^2 =", (1 - g) ** 2, lhs <= (1 - g) ** 2)

# (4) composition sum: sum_{a in Comp(j,l)} a_max^{-2} prod_{others} a_i^{-3/2} <= l^3 zeta(3/2)^(l-1) j^{-2}
def comp_sum(j, l):
    tot = 0.0
    for cut in itertools.combinations(range(1, j), l - 1):
        parts = [b - a for a, b in zip((0,) + cut, cut + (j,))]
        i = max(range(l), key=lambda m: parts[m])
        tot += parts[i] ** -2.0 * math.prod(p**-1.5 for m, p in enumerate(parts) if m != i)
    return tot

worst = 0.0
for j in range(2, 23):
    for l in range(2, j + 1):
        worst = max(worst, comp_sum(j, l) / (l**3 * Z ** (l - 1) * j**-2.0))
print("max ratio comp_sum / bound over j<=22 =", worst, "(<= 1 required)")

# (5) Q formula: conditions theta <= min(1/16, rho/(80 C)) and Q >= 256 C^2 eps^2 K^2/((1-g)^2 rho^4)
K = (1 + g) / (1 - g)
ok = True
for eps in [1e-3, 0.1, 1, 10, 100]:
    for rho in [0.01, 1, 10]:
        for C in [0, 0.1, 1, 10, 1e3]:
            Qf = 40 + 12800 * Z**2 * K**2 * (eps / rho) ** 2 * (1 + C / rho) ** 2
            theta = math.sqrt(2) * Z * eps * K / (rho * math.sqrt(Qf))
            c1 = theta <= 1 / 16
            c2 = C == 0 or theta <= rho / (80 * C)
            c3 = Qf >= 256 * C**2 * eps**2 * K**2 / ((1 - g) ** 2 * rho**4)
            ok = ok and c1 and c2 and c3
print("Q formula satisfies (Q1)-(Q4) on the grid:", ok)

"""Certified checks of the numerical constants used in the paper (interval arithmetic, mpmath.iv, 120 bits).

Each line prints an enclosure [lo, hi] of a quantity and the inequality claimed in the paper; PASS means that the
whole enclosure satisfies the inequality.  The last block (marked "numerical") is a floating-point optimisation and
is not a certificate.  Section and statement numbers refer to the paper.
"""
import os

from fractions import Fraction as F

from mpmath import iv, mp, mpf

iv.prec = 120
mp.prec = 120
OUT = []


def pr(s):
    print(s)
    OUT.append(s)


def ends(v):
    return mp.make_mpf(v._mpi_[0]), mp.make_mpf(v._mpi_[1])


def check(name, val, rel, bound):
    lo, hi = ends(val if isinstance(val, type(iv.mpf(1))) else iv.mpf(val))
    blo, bhi = ends(iv.mpf(bound))
    ok = {"<=": hi <= blo, "<": hi < blo, ">=": lo >= bhi, ">": lo > bhi}[rel]
    pr(f"{'PASS' if ok else 'FAIL'}  {name:58s} in [{mp.nstr(lo, 13)}, {mp.nstr(hi, 13)}]  {rel} {bound}")
    return ok


pi = iv.pi
sqrtpi = iv.sqrt(pi)
one = iv.mpf(1)


def L(eps):
    s = iv.sqrt(iv.mpf(eps))
    return iv.log((1 + s) / (1 - s))


results = []
pr("Corollary 2.6 (factorization constants, W = 1, real |z| <= 1/2)")
results.append(check("|Re b|+|Im b|+|R'/R|: coefficient of m = 3sqrt(pi)/2+3pi+3/2", 3 * sqrtpi / 2 + 3 * pi + iv.mpf(1.5), "<=", "13.6"))
results.append(check("coefficient of Lambda = 3/(2sqrt(pi))+2+3/pi", 3 / (2 * sqrtpi) + 2 + 3 / pi, "<=", "3.81"))
results.append(check("|Re b|+|R'/R|: coefficient of m = 3sqrt(pi)/2+1", 3 * sqrtpi / 2 + 1, "<=", "3.66"))
results.append(check("coefficient of Lambda = 3/(2sqrt(pi))+2/pi", 3 / (2 * sqrtpi) + 2 / pi, "<=", "1.49"))

pr("\nTheorem 3.1 (local Remez-type bound)")
results.append(check("3sqrt(pi)+1", 3 * sqrtpi + 1, "<=", "6.32"))
results.append(check("3/(2sqrt(pi))+1/pi", 3 / (2 * sqrtpi) + 1 / pi, "<=", "1.17"))

pr("\nTheorem A (proof in Section 3) and (2.2)")
results.append(check("L(1/4)/(1/2) = 2 log 3  [< 8/3]", L(iv.mpf(1) / 4) * 2, "<=", "2.6666"))
br = iv.mpf(8) / 3 * (1 + 1 / (iv.mpf("0.52") * pi)) + iv.mpf("6.32") * iv.mpf("0.26") + iv.mpf("1.17")
results.append(check("(8/3)(1+1/(0.52 pi)) + 6.32*0.26 + 1.17", br, "<=", "7.12"))

pr("\nProposition 3.4 (constant 5.94): sigma = 1.1, omega = 2")
sig, om = iv.mpf("1.1"), iv.mpf(2)
g = iv.sqrt(2 * pi / om**2 + 5 / om + 2 / pi)
h = 1 / om**2 + 2 / (pi * om)
u = iv.mpf("0.5")
psi = (1 + om / pi) * L(sig * u**2) + (g / sig) * u + (h / (2 * sig**2)) * u**2 / (1 - u / (sig * om))
results.append(check("g/sigma", g / sig, "<=", "1.97243"))
results.append(check("h/(2 sigma^2)", h / (2 * sig**2), "<=", "0.234840"))
results.append(check("C = 2 Psi(1/2)", 2 * psi, "<=", "5.93702"))
results.append(check("C = 2 Psi(1/2)", 2 * psi, ">=", "5.93701"))

pr("\nLemma 6.1 and Proposition 6.3 (two clusters, one outlier)")
eta = mpf(1) / 16
a_mid = mp.asin(eta)
a_lo, a_hi = iv.mpf(a_mid - mpf(10) ** -30), iv.mpf(a_mid + mpf(10) ** -30)
assert iv.sin(a_lo).b < eta < iv.sin(a_hi).a
etap = iv.mpf([a_lo.a, a_hi.b])
results.append(check("eta' = arcsin(1/16)", etap, "<=", "0.06255"))
results.append(check("0.9 - 4 eta'/pi", iv.mpf("0.9") - 4 * etap / pi, ">=", "0.8203"))
results.append(check("4pi+1+8eta' (coefficient of n)", 4 * pi + 1 + 8 * etap, "<=", "14.07"))
results.append(check("3+2/pi (coefficient of sigma)", 3 + 2 / pi, "<=", "3.637"))
results.append(check("14.07/0.8203", iv.mpf("14.07") / iv.mpf("0.8203"), "<=", "17.16"))
results.append(check("3.637/0.8203", iv.mpf("3.637") / iv.mpf("0.8203"), "<=", "4.434"))

pr("\nLemma 6.4 (splitting lemma), eta' = sqrt(x)/(8 n_A n_B + 8), sqrt(x) <= 1/4")
d = 1 - 1 / (4 * pi)
results.append(check("1 - 1/(4pi)", d, ">=", "0.9204"))
results.append(check("(4pi+1)/(1-1/(4pi))  [< 16.3]", (4 * pi + 1) / d, "<=", "14.75"))
results.append(check("(3+2/pi)/(1-1/(4pi))  [< 4.4]", (3 + 2 / pi) / d, "<=", "3.96"))
results.append(check("(3+2/pi+1/(16pi))/(1-1/(4pi))  [< 4.6]", (3 + 2 / pi + 1 / (16 * pi)) / d, "<=", "3.98"))

pr("\nLemma 7.2 (relative freezing): e^{eps0}-1 <= eps0 e^{1/4} <= (4/3) eps0 for eps0 <= 1/4")
results.append(check("e^{1/4}  [< 4/3]", iv.exp(iv.mpf(1) / 4), "<=", "1.3333"))

pr("\nProposition 8.7 (exact rational arithmetic)")
for name, ok in [("1/3 + 1/5 = 8/15", F(1, 3) + F(1, 5) == F(8, 15)),
                 ("(2 sqrt(1.2 * 8/15))^2 = 1.6^2, i.e. 4 * 1.2 * 8/15 = 2.56", 4 * F(12, 10) * F(8, 15) == F(256, 100)),
                 ("0.8 + 1.6 = 2.4", F(8, 10) + F(16, 10) == F(24, 10)),
                 ("0.8 * 0.75 - 0.2 = 0.4", F(8, 10) * F(3, 4) - F(2, 10) == F(4, 10)),
                 ("3 pi/gamma = T/5 for T = 15 pi/gamma", F(3, 1) == F(15, 5)),
                 ("2.4 T M0 C2 <= 0.2 for gamma >= 180 pi C2 M0: 2.4 * 15/180 = 0.2", F(24, 10) * F(15, 180) == F(2, 10)),
                 ("C2 T <= 1/8 for gamma >= 120 pi C2: 15/120 = 1/8", F(15, 120) == F(1, 8)),
                 ("120^2 = 14400", 120**2 == 14400)]:
    pr(f"{'PASS' if ok else 'FAIL'}  {name}")
    results.append(ok)

pr("\nRemark 5.2 and Example 8.3")
results.append(check("1 + log 316", 1 + iv.log(iv.mpf(316)), "<=", "6.76"))
results.append(check("1/sin(1/2)", 1 / iv.sin(iv.mpf("0.5")), "<=", "2.09"))

pr(f"\nAll certified checks pass: {all(results)} ({sum(results)}/{len(results)})")

pr("\nNumerical (floating point, not a certificate): the limit as u -> 0 of the constant of Proposition 3.4,")
pr("min over sigma >= 1, omega > 0 of 2 sqrt(sigma)(1+omega/pi) + g(omega)/sigma")
mp.prec = 53
best = None
for i in range(1, 400):
    for j in range(1, 400):
        s_, w_ = 1 + i * 0.005, j * 0.02
        gg = mp.sqrt(2 * mp.pi / w_**2 + 5 / w_ + 2 / mp.pi)
        val = 2 * mp.sqrt(s_) * (1 + w_ / mp.pi) + gg / s_
        if best is None or val < best[0]:
            best = (val, s_, w_)
pr(f"  minimum on the grid: {mp.nstr(best[0], 6)} at sigma = {best[1]:.3f}, omega = {best[2]:.2f}")

with open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "constants.txt"), "w") as f:
    f.write("\n".join(OUT) + "\n")

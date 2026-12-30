# Curated by Paata Ivanisvili
# N203, hostile audit A. Second method for the constants of constructor_A.md, Sections 5 and 7:
# exact rational arithmetic (fractions), own bounds for pi, arctan, exp. No interval library is used.
from fractions import Fraction as F

def atan_small(x, terms=60):
    """(lower, upper) for arctan x, |x| <= 1/2, by the alternating series."""
    if x < 0:
        lo, hi = atan_small(-x, terms)
        return -hi, -lo
    s, pw = F(0), x
    for m in range(terms):
        s += (F(1) if m % 2 == 0 else F(-1)) * pw / (2 * m + 1)
        pw *= x * x
    nxt = pw / (2 * terms + 1)
    # an even number of terms gives a lower bound; the next term is positive
    assert terms % 2 == 0
    return rnd(s, 0), rnd(s + nxt, 1)

def rnd(x, up, bits=200):
    n = (x * 2**bits).__floor__()
    return F(n + (1 if up and F(n, 2**bits) != x else 0), 2**bits)

a5, a239 = atan_small(F(1, 5)), atan_small(F(1, 239))
PI = (16 * a5[0] - 4 * a239[1], 16 * a5[1] - 4 * a239[0])
AH = atan_small(F(1, 2))

def atan(x):
    if x < 0:
        lo, hi = atan(-x); return -hi, -lo
    if x > 1:
        lo, hi = atan(1 / x); return PI[0] / 2 - hi, PI[1] / 2 - lo
    if x > F(2, 5):
        lo, hi = atan_small((x - F(1, 2)) / (1 + x / 2)); return AH[0] + lo, AH[1] + hi
    return atan_small(x)

def exp_pos(x, terms=60):
    """(lower, upper) for e^x, 0 <= x <= 2."""
    s, t = F(0), F(1)
    for m in range(terms):
        s += t; t = t * x / (m + 1)
    return rnd(s, 0), rnd(s + 2 * t, 1)      # remainder <= t (1 + x/terms + ...) <= 2 t

def expneg(lo, hi):
    return 1 / exp_pos(hi)[1], 1 / exp_pos(lo)[0]

def show(name, iv): print("%-38s in [%.15f, %.15f]" % (name, float(iv[0]), float(iv[1])))
ok = lambda b: "OK" if b else "FAILED"

rho, wmax, cp, Tp, T = F(212, 100), F(20023, 10000), F(7150, 10000), F(579, 100), F(58, 10)
show("pi", PI)
e = expneg(PI[0] / rho, PI[1] / rho)
at = (atan(e[0])[0], atan(e[1])[1])
c = (1 - 4 * at[1] / PI[0], 1 - 4 * at[0] / PI[1])
show("c(2.12)", c)
print("  c' = 0.7150 <= c(2.12) - 0.0005 :", ok(cp <= c[0] - F(5, 10000)))
muW = ((atan(rho - wmax)[0] + atan(rho + wmax)[0]) / PI[1], (atan(rho - wmax)[1] + atan(rho + wmax)[1]) / PI[0])
show("mu(W), |w| = 2.0023 s_1", muW)
m = F(4615, 10000); print("  mu(W) >= 0.4615 :", ok(muW[0] >= m))
print("  2.002/0.9999 <= 2.0023 :", ok(F(2002, 1000) / F(9999, 10000) <= wmax), "; |w|<= 2.0023 s_1")
tail = 2 * F(1, 2) * (atan(1 / (2600 - wmax))[1] + atan(1 / (2600 + wmax))[1]) / PI[0]
print("  Cauchy tail outside 2600 s_1: %.9f <= 0.00025 :" % float(tail), ok(tail <= F(25, 100000)))

# phi(R) = m T' - (2m + c'/2) R + (2c'/T') R^2.  Own argument: phi is affine in mu(W) with slope T'-2R >= 0,
# so the smallest mass m = 0.4615 is the worst case for EVERY R in [0, T'/2]; no monotonicity of beta is needed.
phi = lambda R: m * Tp - (2 * m + cp / 2) * R + (2 * cp / Tp) * R * R
Rs = (2 * m + cp / 2) * Tp / (4 * cp)
print("  vertex R* = %.6f < T'/2 = %.6f :" % (float(Rs), float(Tp / 2)), ok(Rs < Tp / 2))
print("  min phi = %.9f (exact rational %s) > 1.002 :" % (float(phi(Rs)), phi(Rs)), ok(phi(Rs) > F(1002, 1000)))
assert all(phi(Tp / 2 * F(j, 5000)) >= phi(Rs) for j in range(5001))
print("  case R > T'/2: c'T'/4 = %.6f > 1.002 :" % float(cp * Tp / 4), ok(cp * Tp / 4 > F(1002, 1000)))
beta = m - (2 * m + cp / 2)**2 / (8 * cp)
print("  constructor's value T' beta(0.4615) equals min phi :", ok(Tp * beta == phi(Rs)))
# exponent: exact integer comparisons
print("  5.84^10000 < 2^25461  (log2 5.84 < 2.5461) :", ok(584**10000 < 2**25461 * 100**10000))
print("  5.84^1000 < 2^2546    (log2 5.84 + 0.001 < 2.547) :", ok(584**1000 < 2**2546 * 100**1000))
print("  4 rho0^2 < 1 with rho0 = 1/2.002 :", ok(4 * F(1000, 2002)**2 < 1), " value %.6f" % float(4 * F(1000, 2002)**2))
# the last display of the contour section with T = 5.8, mu = T + 0.04, E >= 100
print("  exponents: 0.01 + 0.005 - 5.84 = %.3f < -5.8 ; tail 0.02 - 20 = -19.98 < -5.8" % float(F(1, 100) + F(5, 1000) - F(584, 100)))
g = expneg(F(25, 1000) * 80, F(25, 1000) * 80)   # e^{-0.025*80} = e^{-2}
print("  e^{-0.025E} + e^{-(19.98-5.8)E} < 1 already for E >= 80 :", ok(g[1] + F(1, 1000) < 1))
# E-thresholds used in Section 5: 0.001E + log2 <= 0.002E  (E>=694); 8e^{-0.01E}<=1/2 (E>=278); e^{-0.01E}<=1/4 (E>=139)
import math
print("  thresholds for E: %.1f, %.1f, %.1f (all below 700)" % (math.log(2) / 0.001, math.log(16) / 0.01, math.log(4) / 0.01))

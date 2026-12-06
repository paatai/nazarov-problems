"""Arithmetic checks for the constants in the paper
"Analyticity in time and backward uniqueness for a degenerate evolution equation".

Every inequality checked here is also proved by hand in the paper; the script only confirms the arithmetic.
Section numbers refer to the paper. Run:

    python3 check_constants.py > check_constants_output.txt
"""
import itertools
import math

from mpmath import mp, mpf, zeta, e as E, sqrt as msqrt, factorial as mfact

mp.dps = 40


def report(label, value, ok):
    print(f"{label}: {value}   [{'OK' if ok else 'FAIL'}]")
    assert ok, label


print("== Constants used in the proof of Theorem A ==")

# zeta(3/2), the constant in Lemma 3.1 and in Q.
Z = zeta(mpf(3) / 2)
report("zeta(3/2)", mp.nstr(Z, 15), mpf("2.6123") < Z < mpf("2.6124"))

# Lemma 3.2: sum_{l>=2} l^3 x^(l-2) <= 10 for 0 <= x <= 1/16 (the sum is increasing in x).
x = mpf(1) / 16
closed = ((1 + 4 * x + x**2) / (1 - x) ** 4 - 1) / x
partial = sum(mpf(l) ** 3 * x ** (l - 2) for l in range(2, 600))
report("sum_{l>=2} l^3 16^-(l-2), closed form", mp.nstr(closed, 15), closed <= 10)
report("  the same sum, partial sum up to l=599", mp.nstr(partial, 15), abs(partial - closed) < mpf(10) ** -30)

# Section 3.4: (k/(k-1))^(2k-1) <= 8 (maximum at k=2) and (k/(k-1))^(2k-3) < e^2 for k >= 2.
v1 = [(mpf(k) / (k - 1)) ** (2 * k - 1) for k in range(2, 3001)]
v2 = [(mpf(k) / (k - 1)) ** (2 * k - 3) for k in range(2, 3001)]
report("max_{2<=k<=3000} (k/(k-1))^(2k-1), attained at k=2", mp.nstr(max(v1), 15), max(v1) == 8 and v1[0] == 8)
report("  (k/(k-1))^(2k-1) is decreasing for 2<=k<=3000", all(a > b for a, b in zip(v1, v1[1:])), all(a > b for a, b in zip(v1, v1[1:])))
report("  8 <= 2e^2", mp.nstr(2 * E**2, 10), 8 <= 2 * E**2)
report("max_{2<=k<=3000} (k/(k-1))^(2k-3)", mp.nstr(max(v2), 15), max(v2) < E**2)
report("  (k/(k-1))^(2k-3) is increasing for 2<=k<=3000", all(a < b for a, b in zip(v2, v2[1:])), all(a < b for a, b in zip(v2, v2[1:])))
print("  e^2 =", mp.nstr(E**2, 15))

# Section 3.4: final constant of the induction step at the worst case gamma=1/4, eta=1/8, Q=40.
g, eta, Q = mpf(1) / 4, mpf(1) / 8, mpf(40)
c = E**2 * (2 * eta**2 + 32 * ((1 + g) ** 2 + eta**2) / Q**2)
report("e^2 [2 eta^2 + 32((1+gamma)^2 + eta^2)/Q^2] at (gamma,eta,Q)=(1/4,1/8,40)", mp.nstr(c, 12), c < (1 - g) ** 2)
print("  (1-gamma)^2 =", mp.nstr((1 - g) ** 2, 12))

# Section 3.3: the second term in the bound for N needs Q >= 8 sqrt(2) K, and K <= 5/3, Q >= 40.
report("8 sqrt(2) * 5/3", mp.nstr(8 * msqrt(2) * mpf(5) / 3, 12), 8 * msqrt(2) * mpf(5) / 3 <= 40)

# Lemma 3.3: (Q4) follows from (Q3) because 12800 zeta^2 >= 256 (1-gamma)^-2 for gamma <= 1/4.
report("12800 zeta(3/2)^2", mp.nstr(12800 * Z**2, 12), 12800 * Z**2 >= mpf(256) * 16 / 9)
print("  256 * 16/9 =", mp.nstr(mpf(256) * 16 / 9, 12))
print("  (Q2) <=> Q >= 512 zeta^2 K^2 (eps/rho)^2 ;  (Q3) <=> Q >= 12800 zeta^2 K^2 eps^2 C^2/rho^4")

# Section 3.5: radius of analyticity; Q|h|/sigma <= (1/4)(160/159) <= 1/2 for |h| <= t/(4Q), Q >= 40.
r = mpf(1) / 4 * mpf(160) / 159
report("(1/4)(160/159)", mp.nstr(r, 12), r <= mpf(1) / 2)


# Lemma 3.1: S(j,l) <= l^3 zeta^(l-1) j^-2; exhaustive check of the ratio for 2 <= l <= j <= 22.
def comp_sum(j, l, p15, p2):
    tot = 0.0
    for cut in itertools.combinations(range(1, j), l - 1):
        parts = [b - a for a, b in zip((0,) + cut, cut + (j,))]
        m = max(parts)
        i = parts.index(m)
        prod = p2[m]
        for idx, p in enumerate(parts):
            if idx != i:
                prod *= p15[p]
        tot += prod
    return tot


J = 22
p15 = [0.0] + [p ** -1.5 for p in range(1, J + 1)]
p2 = [0.0] + [p ** -2.0 for p in range(1, J + 1)]
Zf = float(Z)
worst, arg = 0.0, None
for j in range(2, J + 1):
    for l in range(2, j + 1):
        ratio = comp_sum(j, l, p15, p2) / (l**3 * Zf ** (l - 1) * j**-2.0)
        if ratio > worst:
            worst, arg = ratio, (j, l)
report(f"max over 2<=l<=j<={J} of S(j,l)/(l^3 zeta^(l-1) j^-2)", f"{worst:.6f} at (j,l)={arg}", worst <= 1)

# Lemma 3.3 (sanity check on a grid): the formula for Q satisfies (Q1)-(Q4) for gamma in [0,1/4].
ok = True
for gam in [0.0, 0.1, 0.25]:
    K = (1 + gam) / (1 - gam)
    for eps in [1e-3, 0.1, 1.0, 10.0, 100.0]:
        for rho in [0.01, 1.0, 10.0]:
            for C in [0.0, 0.1, 1.0, 10.0, 1e3]:
                Qf = 40 + 12800 * Zf**2 * K**2 * (eps / rho) ** 2 * (1 + C / rho) ** 2
                theta = math.sqrt(2) * Zf * eps * K / (rho * math.sqrt(Qf))
                eta_f = 10 * theta * C / rho
                ok &= Qf >= 40
                ok &= theta <= 1 / 16
                ok &= eta_f <= 1 / 8
                ok &= Qf >= 256 * C**2 * eps**2 * K**2 / ((1 - gam) ** 2 * rho**4)
report("Q formula satisfies (Q1)-(Q4) on the grid", ok, ok)

print()
print("== Corollary C ==")
# ||D G~|| <= l0 + (2/r1) C rho^-2 (2 r1)^2 + 2 C rho^-2 (2 r1) = l0 + 12 C rho^-2 r1.
report("(2/r1)(2r1)^2 + 2(2r1) = 12 r1 at r1=1", 2 * 4 + 2 * 2, 2 * 4 + 2 * 2 == 12)
report("bilinear case: r1 = (1/4)/(12 ||B||) at ||B|| = 1", mp.nstr(mpf(1) / 4 / 12, 12), mpf(1) / 4 / 12 == mpf(1) / 48)

print()
print("== Remark 3.4 (sharpness) ==")
# k! <= e sqrt(k) (k/e)^k, hence (k/(e t))^k >= k! t^-k / (e sqrt(k)).
okf = all(mfact(k) <= E * msqrt(k) * (mpf(k) / E) ** k for k in range(1, 301))
report("k! <= e sqrt(k) (k/e)^k for 1<=k<=300", okf, okf)
print("  ratio of the bound of Theorem A (G=0: K=1, Q=40) to the lower bound (k/(e t))^k:")
for k in [1, 2, 5, 10, 20, 40]:
    ratio = msqrt(2) * mpf(40) ** (k - mpf(1) / 2) * mpf(k) ** (-mpf(3) / 2) * mfact(k) / (mpf(k) / E) ** k
    print(f"    k={k:3d}: ratio = {mp.nstr(ratio, 6)},  ratio^(1/k) = {mp.nstr(ratio ** (mpf(1) / k), 6)}")

print()
print("All checks passed.")

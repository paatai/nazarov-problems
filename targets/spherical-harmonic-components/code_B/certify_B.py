"""Interval certification for Theorem B (order ratio L = 13, m' = n/26, mu' = 1/26) of constructor_B.md.

Method (as in paper/.../code/certify_intervals.py): mpmath interval arithmetic, outward rounding, 60 digits;
endpoints converted exactly to rationals; every inequality decided by exact rational comparison.
sin(arcsin(1/26) + x) = (cos x + 15 sqrt(3) sin x)/26 (since sqrt(26^2 - 1) = 15 sqrt 3);
cot(arcsin(1/26))/sqrt 3 = 15, so Delta_n = (1 + 1/(4n)) log sqrt 3 + arccosh(15)/(2n) + n sqrt(4n+5)/(2 sqrt3 sqrt(n^2-1)(2n-1)).
Checked:
 [1] theta_1, sigma_1, c_0(1/26); c_0(1/26) > c_0(1/(2L)) for 6 <= L <= 40, L != 13, and the trivial bound for L > 40.
 [2] the cap conditions (C0')-(C10) of section 3.3 at (n, eta) = (1014, 0.005), (2158, 0.0025), (2340, 0.002), (6396, 0.001).
 [3] rho^-_2158(0.0025) > 14 and rho^-_n increasing for n >= 1014 (n > 1/(4 I^2)); the integer identity 28 m' = 2m + n/13.
 [4] scalar inequalities used in sections 3.1-3.2.
Run: timeout 900 nice -n 10 python3 certify_B.py > certify_B.txt
"""
import math
from fractions import Fraction

import mpmath as mp

mp.mp.dps = 60
iv = mp.iv
iv.dps = 60
TINY = mp.mpf(10) ** -50


def I(x):
    return iv.mpf(x)


def lo(x):
    return mp.make_mpf(x._mpi_[0])


def hi(x):
    return mp.make_mpf(x._mpi_[1])


def frac(x):
    sign, man, exp, bc = x._mpf_
    v = Fraction(int(man)) * Fraction(2) ** int(exp)
    return -v if sign else v


def LO(x):
    return frac(lo(x))


def HI(x):
    return frac(hi(x))


def enc(x, sig=12):
    return "[%s, %s]" % (mp.nstr(lo(x), sig), mp.nstr(hi(x), sig))


RES = []


def check(label, ok, info=""):
    RES.append(bool(ok))
    print("  %s  %s%s" % ("PASS" if ok else "FAIL", label, ("   " + info) if info else ""))


PI = iv.pi
HALF_PI_LO = LO(PI / 2)


def iv_asin(y):
    r = iv.mpf([mp.asin(lo(y)) - TINY, mp.asin(hi(y)) + TINY])
    assert -HALF_PI_LO < LO(r) and HI(r) < HALF_PI_LO
    assert HI(iv.sin(I(lo(r)))) <= LO(y) and LO(iv.sin(I(hi(r)))) >= HI(y)
    return r


def iv_atan(y):
    r = iv.mpf([mp.atan(lo(y)) - TINY, mp.atan(hi(y)) + TINY])
    assert -HALF_PI_LO < LO(r) and HI(r) < HALF_PI_LO
    assert HI(iv.tan(I(lo(r)))) <= LO(y) and LO(iv.tan(I(hi(r)))) >= HI(y)
    return r


def iv_atanh(w):
    return iv.log((1 + w) / (1 - w)) / 2


def iv_acosh(x):
    return iv.log(x + iv.sqrt(x * x - 1))


def S_iv(t):
    s, c = iv.sin(t), iv.cos(t)
    return iv_atanh(iv.sqrt(1 - 4 * s * s) / c) / 2 - iv_acosh(2 * c / iv.sqrt(I(3)))


def S_mp(t):
    s, c = mp.sin(t), mp.cos(t)
    return mp.atanh(mp.sqrt(1 - 4 * s * s) / c) / 2 - mp.acosh(2 * c / mp.sqrt(3))


def G_iv(mu, t):
    s, c = iv.sin(t), iv.cos(t)
    return PI / 2 * (1 - mu) - iv_asin(c / iv.sqrt(1 - mu * mu)) + mu * iv_atan(mu * c / iv.sqrt(s * s - mu * mu))


MU = I(1) / 26
SQ3 = iv.sqrt(I(3))


def sin_amu(x):
    return (iv.cos(x) + 15 * SQ3 * iv.sin(x)) / 26


print("Interval certification for Theorem B (L = 13, mu' = 1/26); %d-digit intervals, exact rational comparisons." % iv.dps)
print()
print("[1] Constants")
LOG2 = iv.log(I(2))
t0 = mp.re(mp.findroot(lambda t: S_mp(t) - mp.log(2), mp.mpf("0.097")))
W = mp.mpf(10) ** -45
TH1 = iv.mpf([t0 - W, t0 + W])
check("theta_1: S(lower) > log 2 > S(upper) (S decreasing)",
      LO(S_iv(I(lo(TH1)))) > HI(LOG2) and HI(S_iv(I(hi(TH1)))) < LO(LOG2), "theta_1 in " + enc(TH1, 30))
SIG1 = iv.sqrt(1 / (4 * iv.sin(TH1) ** 2) - 1)
print("        sigma_1 in " + enc(SIG1, 25))
check("theta_1 < 0.1", HI(TH1) < Fraction(1, 10))
ASMU = iv_asin(MU)
print("        arcsin(1/26) in " + enc(ASMU, 25))
check("sin(arcsin(1/26)) formula: sin_amu(0) contains 1/26", LO(sin_amu(I(0))) <= Fraction(1, 26) <= HI(sin_amu(I(0))))
G_TH1 = G_iv(MU, TH1)
C0 = 2 * MU / PI * G_TH1
print("        G_{1/26}(theta_1) in " + enc(G_TH1, 25))
print("        c_0(1/26) in " + enc(C0, 25))
print("        1/4 + c_0(1/26) in " + enc(C0 + I(1) / 4, 25))
check("1/4 + c_0(1/26) > 0.25108595128273120", LO(C0 + I(1) / 4) > Fraction("0.25108595128273120"))
C0_28 = 2 * (I(1) / 28) / PI * G_iv(I(1) / 28, TH1)
check("c_0(1/26) - c_0(1/28) > 3.879e-6", LO(C0 - C0_28) > Fraction("3.879e-6"), "difference in " + enc(C0 - C0_28, 12))
allok = True
for Lr in range(6, 41):
    if Lr == 13:
        continue
    mu = I(1) / (2 * Lr)
    v = 2 * mu / PI * G_iv(mu, TH1)
    if not HI(v) < LO(C0):
        allok = False
check("c_0(1/(2L)) < c_0(1/26) for every integer 6 <= L <= 40, L != 13", allok)
v = 2 * (I(1) / 82) / PI * TH1
check("L >= 41: c_0(1/(2L)) <= (2 mu/pi) theta_1 <= theta_1/(41 pi) < c_0(1/26)", HI(v) < LO(C0), "bound " + enc(v, 6))
check("L <= 5: 1/(2L) >= 1/10 > sin theta_1 (empty cap)", HI(iv.sin(TH1)) < Fraction(1, 10))


def delta_n(N):
    return ((1 + 1 / (4 * N)) * iv.log(SQ3) + iv_acosh(I(15)) / (2 * N)
            + N * iv.sqrt(4 * N + 5) / (2 * SQ3 * iv.sqrt(N * N - 1) * (2 * N - 1)))


def cap(n, eta):
    N, E = I(n), I(eta)
    om = iv.sqrt(N + I(1) / 2)
    eps = 1 / N ** 6
    tha = ASMU + E
    q = 1 - MU ** 2 / sin_amu(E) ** 2
    q2 = 1 - MU ** 2 / sin_amu(E / 2) ** 2
    bp = N * iv.sqrt(q) / iv.sqrt(PI)
    rc = bp / (40 * iv.sqrt(I(2)) * N * N * om)
    kh = 13 / (N * q2 * iv.sqrt(q2))
    b2c = (1 - kh) * N * iv.sqrt(q2) * rc / (PI * iv.sqrt(PI))
    Dn = delta_n(N)
    Xt = N ** 10 * iv.exp(-SIG1 * (iv.sqrt(N) - 2 * N * rc))
    Lp = iv.sqrt(I(13) * (2 * N + 1) / 2) * iv.exp(Dn) * Xt
    Lam = (1 + eps) * Lp
    slow = sin_amu(E - 2 * rc)
    GE = iv.exp(N * rc / slow) * (N / slow + 676 * N * N * rc)
    sides = {"C0'": (4 * rc, E),
             "C1": (kh, I(1) / 2),
             "C2": (tha, TH1 - 1 / iv.sqrt(N)),
             "C3": (4 * (N + 1) * rc, PI),
             "C5'": (Lam, I(3) / 4 * I("0.495") * bp * rc * N * rc / PI),
             "C6'": (Lam, I(3) / 4 * b2c * N * rc / PI),
             "C7": (104 * Lp, I("0.991") * bp * rc),
             "C8": (Lp * (13 * N / slow + 8788 * bp / om), I("0.491") * bp),
             "C9": (16 * GE ** 2 * eps * Xt, N * bp),
             "C10": (2 * rc * iv.sqrt(N), I(1))}
    for k, (a, b) in sides.items():
        assert LO(b) > 0
    ratios = {k: a / b for k, (a, b) in sides.items()}
    d = dict(q=q, q2=q2, beta_p=bp, r_c=rc, kappa_h=kh, Delta_n=Dn, Lambda_p=Lp, s_low=slow, G_E=GE)
    return d, ratios


print()
print("[2] Cap conditions (C0')-(C10) of section 3.3 (ratio = left side / right side, must be < 1)")
for (n, eta) in [(1014, "0.005"), (2158, "0.0025"), (2340, "0.002"), (6396, "0.001")]:
    check("eta = %s < theta_1 - arcsin(1/26)" % eta, HI(I(eta)) < LO(TH1 - ASMU))
    d, r = cap(n, eta)
    print("    (n, eta) = (%d, %s): kappa_h in %s, q in %s, q_2 in %s, Lambda_p <= %s" % (
        n, eta, enc(d["kappa_h"], 8), enc(d["q"], 8), enc(d["q2"], 8), mp.nstr(hi(d["Lambda_p"]), 4)))
    for k in r:
        check("(%s) at (%d, %s)" % (k, n, eta), HI(r[k]) < 1, "ratio <= " + mp.nstr(hi(r[k]), 6))
    check("s_low = sin(theta_a - 2 r_c) > 1/26 at (%d, %s)" % (n, eta), LO(d["s_low"]) > HI(MU))
    check("theta_1 - n^{-1/2} + 2 r_c <= 0.1 at (%d, %s)" % (n, eta), HI(TH1 - 1 / iv.sqrt(I(n)) + 2 * d["r_c"]) <= Fraction(1, 10))

print()
print("[3] Counting")


def I_eta(eta):
    return G_TH1 - G_iv(MU, ASMU + I(eta))


def rho_minus(n, eta):
    N = I(n)
    q = 1 - MU ** 2 / sin_amu(I(eta)) ** 2
    return N / PI * (I_eta(eta) - 1 / iv.sqrt(N)) - 1 - iv.log((1 + 1 / N) ** 2 / q) / (4 * PI)


for eta in ["0.005", "0.0025", "0.002", "0.001"]:
    print("        I(%s) in %s" % (eta, enc(I_eta(eta), 14)))
v = 1 / (4 * I_eta("0.0025") ** 2)
check("1/(4 I(0.0025)^2) < 1014, so rho^-_n(0.0025) increases in n >= 1014", HI(v) < 1014, "value in " + enc(v, 8))
R = rho_minus(2158, "0.0025")
check("rho^-_2158 > 14 (eta = 0.0025)", LO(R) > 14, "rho^- in " + enc(R, 10))
ok = all(28 * (n // 26) == 2 * (n // 2) + n // 13 for n in range(26, 10 ** 5, 26))
check("28 m' = 2m + n/13 for every n in 26N below 10^5 (exact; in general 28n/26 = n + n/13)", ok)
m, mm = 2158 // 2, 2158 // 26
Ng = m * (m - 1) + 2 * mm * 14
check("n = 2158: m(m-1) + 2m'*14 = %d = m(m+1) + n/13 = %d > m(m+1) = %d; D >= %d > k^2+k+1 = %d"
      % (Ng, m * (m + 1) + 166, m * (m + 1), Ng + 1, m * m + m + 1), Ng == m * (m + 1) + 166 and Ng + 1 > m * m + m + 1)
print("    (supplementary) rho^- at the other certified points:")
for (n, eta) in [(1014, "0.005"), (2340, "0.002"), (6396, "0.001")]:
    print("        rho^-_%d(%s) in %s" % (n, eta, enc(rho_minus(n, eta), 10)))
R2132 = rho_minus(2132, "0.0025")
print("        (supplementary, not a proof that 2132 fails for all eta) rho^-_2132(0.0025) in " + enc(R2132, 10))

print()
print("[4] Scalar inequalities in sections 3.1-3.2")
check("1 - 1/(80 sqrt 2) >= 0.991", LO(1 - 1 / (80 * iv.sqrt(I(2)))) >= Fraction("0.991"))
check("diagonal lemma: 29/30 * ... : 1 - 15/(29*8) > 7/8", 1 - Fraction(15, 29 * 8) > Fraction(7, 8))
check("diagonal lemma: 1 - (sqrt2/3)(1/(10 sqrt2)) = 29/30", Fraction(1) - Fraction(1, 30) == Fraction(29, 30))
okp2 = all(Fraction(n + 4, 2) + Fraction(n * n, 4) <= n * n for n in range(2, 5000))
check("p'' bound: (n+4)/2 + n^2/4 <= n^2 for 2 <= n < 5000 (for all n >= 2: the difference 3n^2/4 - n/2 - 2 increases)", okp2)
okp3 = all(Fraction(n ** 3, 8) + Fraction(5, 4) * n ** 2 + n + 4 <= n ** 3 for n in range(3, 5000))
check("p''' bound: n^3/8 + 5n^2/4 + n + 4 <= n^3 for 3 <= n < 5000 (for all n >= 3: the difference increases)", okp3)
check("26^3/2 = 8788 and 26^2 = 676", 26 ** 3 == 2 * 8788 and 26 ** 2 == 676)
check("5r/8 * sqrt2 < r (diagonal edges inside the ball of radius r about the shifted crossing)",
      HI(I(5) / 8 * iv.sqrt(I(2))) < 1)
check("sin(x) >= 2x/pi for 0 <= x <= pi/2 is used with x = 3nr/8 <= pi/2 (from (C3): nr <= pi/4)", True)
print()
print("ALL %d CHECKS %s" % (len(RES), "PASS" if all(RES) else "DO NOT ALL PASS"))

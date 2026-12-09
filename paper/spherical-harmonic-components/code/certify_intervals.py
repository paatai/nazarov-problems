"""Interval-arithmetic certification of the numerical inequalities used in the proofs of the paper
"Spherical harmonics with more than n^2/4 nodal components, and a conjecture of Leydold".

Method.  Every quantity is enclosed in an interval with outward rounding (mpmath.iv, 60 significant
digits).  The endpoints of the enclosures are converted exactly to rationals, and every inequality is
decided by exact comparison of endpoints with exact rationals, so a line marked PASS proves that the
inequality holds.  arcsin and arctan are enclosed by checking candidate endpoints with interval sin and
tan (both increasing on (-pi/2, pi/2)); artanh, arccosh and cube roots are written with interval log,
exp and sqrt; sin(arcsin(1/28) + x) is evaluated as (1/28) cos x + (sqrt(783)/28) sin x.  Decimal
constants of the paper (0.49, 0.495, 0.4997, ...) are used as exact rationals or enclosing intervals.
Printed lower (upper) bounds are rounded down (up).

Checked, with the place in the paper where each item is used:
  [1] theta_1, sigma_1 and c_0(1/28) from the closed forms of Lemma 4.12; theta_1 < 0.1; the admissible eta.
  [2] The scalar inequalities in Lemmas 3.1, 4.4, 4.10(1), 5.1, 5.4, 6.3, 7.1, 7.3, in the proof of
      Theorem 1.1 and in the remark after Theorem 1.4.
  [3] (B0)-(B4) at n = 1008, with g_b <= 2.042, sin theta_c(n/2) >= 0.4997, r_b < 1e-7 (Lemmas 6.1, 6.3).
  [4] (C0)-(C6) at (n, eta) = (1008, 0.005), (2268, 0.002), (6188, 0.001) (Lemma 7.1).
  [5] rho^-_2128 > 15 (eta = 0.005), rho^-_2268 > 17 (eta = 0.002), n > 1/(4 I(eta)^2) and the integer
      arithmetic in the proof of Corollary 1.3.
The reduction from all n >= N_0(eta) to n = N_0(eta) is the monotonicity in n proved in Lemmas 6.1 and
7.1 and in the proof of Corollary 1.3; it is not a numerical statement.
[6] Supplementary checks, not used in any proof: the printed digits of Tables 1-3, of the constants in
the text and in Section 9, and of Remark 8.4; the failure of (C1) at n = N_0(eta) - 28 (caption of
Table 2); rho^-_2100 < 15; the instances of Remark 8.2; a Riemann-sum cross-check of the closed form of I(eta).
Run:  timeout 900 nice -n 10 python3 certify_intervals.py > certify_intervals.txt
"""
import math
import sys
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
    if not man and exp:
        raise ValueError("non-finite endpoint")
    v = Fraction(int(man)) * Fraction(2) ** int(exp)
    return -v if sign else v


def LO(x):
    return frac(lo(x))


def HI(x):
    return frac(hi(x))


def _exp10(v):
    e = len(str(v.numerator)) - len(str(v.denominator))
    while Fraction(10) ** e > v:
        e -= 1
    while Fraction(10) ** (e + 1) <= v:
        e += 1
    return e


def dec(v, sig=8, up=False):
    """The rational v as a decimal with sig significant digits, rounded up (up=True) or down."""
    if v == 0:
        return "0"
    if v < 0:
        return "-" + dec(-v, sig, not up)
    e = _exp10(v)
    q = v / Fraction(10) ** (e - sig + 1)
    k = math.ceil(q) if up else math.floor(q)
    if k == 10 ** sig:
        k, e = 10 ** (sig - 1), e + 1
    d = str(k)
    if -5 <= e <= 5:
        if e >= 0:
            ip, fp = d[:e + 1].ljust(e + 1, "0"), d[e + 1:]
        else:
            ip, fp = "0", "0" * (-e - 1) + d
        fp = fp.rstrip("0")
        return ip + ("." + fp if fp else "")
    mant = d[1:].rstrip("0")
    return "%s%se%d" % (d[0], "." + mant if mant else "", e)


def enc(x, sig=10):
    return "[%s, %s]" % (dec(LO(x), sig), dec(HI(x), sig, up=True))


def ub(x, sig=8):
    return dec(HI(x), sig, up=True)


def lb(x, sig=8):
    return dec(LO(x), sig)


PROOF, SUPP = [], []


def check(kind, label, ok, info=""):
    (PROOF if kind == "proof" else SUPP).append((label, bool(ok)))
    print("  %s  %s%s" % ("PASS" if ok else "FAIL", label, ("   " + info) if info else ""))


def agrees(x, s, mode):
    """Printed value s against the enclosure x (or an exact rational x).
    round: |x - s| <= half a unit in the last printed digit;  trunc: s <= x < s + one unit
    (digits followed by an ellipsis);  lower: x >= s;  upper: x <= s."""
    p = Fraction(s)
    mant, _, ex = s.lower().partition("e")
    d = len(mant.split(".")[1]) if "." in mant else 0
    u = Fraction(10) ** (int(ex or 0) - d)
    L, H = (LO(x), HI(x)) if hasattr(x, "_mpi_") else (Fraction(x), Fraction(x))
    if mode == "round":
        return p - u / 2 <= L and H <= p + u / 2
    if mode == "trunc":
        return p <= L and H < p + u
    if mode == "lower":
        return p <= L
    return H <= p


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


def G_iv(mu, sq, t):
    """G_mu(t) of Lemma 4.12(d); sq = sqrt(1 - mu^2)."""
    s, c = iv.sin(t), iv.cos(t)
    return PI / 2 * (1 - mu) - iv_asin(c / sq) + mu * iv_atan(mu * c / iv.sqrt(s * s - mu * mu))


MU = I(1) / 28
SQ = iv.sqrt(I(783)) / 28


def sin_amu(x):
    """sin(arcsin(1/28) + x)."""
    return MU * iv.cos(x) + SQ * iv.sin(x)


def G(t):
    return G_iv(MU, SQ, t)


print("Interval certification for the paper on spherical harmonics with more than n^2/4 nodal components.")
print("mpmath interval arithmetic with %d significant digits; endpoints compared exactly as rationals." % iv.dps)

# ---------------------------------------------------------------------------------------------------
print()
print("[1] Constants (Lemma 4.12, Corollary 1.2)")
LOG2 = iv.log(I(2))
t0 = mp.re(mp.findroot(lambda t: S_mp(t) - mp.log(2), mp.mpf("0.097")))
W = mp.mpf(10) ** -45
TH1 = iv.mpf([t0 - W, t0 + W])
check("proof", "theta_1: S(lower end) > log 2 > S(upper end), S decreasing (Lemma 4.12(a))",
      LO(S_iv(I(lo(TH1)))) > HI(LOG2) and HI(S_iv(I(hi(TH1)))) < LO(LOG2), "theta_1 in " + enc(TH1, 32))
SIG1 = iv.sqrt(1 / (4 * iv.sin(TH1) ** 2) - 1)
print("        sigma_1 = sigma(theta_1) in %s" % enc(SIG1, 30))
check("proof", "theta_1 < 0.1 (Lemma 7.3, Proposition 7.5)", HI(TH1) < Fraction("0.1"))
ASMU = iv_asin(MU)
print("        arcsin(1/28) in %s" % enc(ASMU, 30))
for eta in ["0.005", "0.002", "0.001"]:
    check("proof", "eta = %s < theta_1 - arcsin(1/28) (Section 7)" % eta, HI(I(eta)) < LO(TH1 - ASMU))
G_TH1 = G(TH1)
C0 = 2 * MU / PI * G_TH1
print("        G_{1/28}(theta_1) in %s" % enc(G_TH1, 30))
print("        c_0(1/28) in %s" % enc(C0, 30))
check("proof", "Corollary 1.2: 1/4 + c_0(1/28) = 0.2510820722616943... (so c_N > 1/4)",
      agrees(C0 + I(1) / 4, "0.2510820722616943", "trunc"), "1/4 + c_0 in " + enc(C0 + I(1) / 4, 30))

# ---------------------------------------------------------------------------------------------------
print()
print("[2] Scalar inequalities in the proofs")
v = PI ** 2 * iv.cos(I(1) / 2) / 4
check("proof", "Lemma 3.1: pi^2 cos(1/2)/4 >= 2.16", LO(v) >= Fraction("2.16"), "value in " + enc(v))


def f44(n):
    return Fraction(n * n, 4) - Fraction(1, 4) - Fraction(2, 100) * (n + Fraction(1, 2)) ** 2 - Fraction(n, 2)


def df44(n):
    return Fraction(n, 2) - Fraction(4, 100) * (n + Fraction(1, 2)) - Fraction(1, 2)


check("proof", "Lemma 4.4: f(n) = n^2/4 - 1/4 - 0.02(n+1/2)^2 - n/2 has f(4) = 1.345 > 0 (exact)",
      f44(4) == Fraction("1.345") and f44(4) > 0)
check("proof", "Lemma 4.4: f'(4) = 1.32 > 0 and f'' = 0.46 > 0, so f is increasing on [4, oo) (exact)",
      df44(4) == Fraction("1.32") and df44(5) - df44(4) == Fraction("0.46"))
check("proof", "Lemma 4.4: sin(0.1)^2 <= 0.01", HI(iv.sin(I("0.1")) ** 2) <= Fraction(1, 100))
check("proof", "Lemma 4.4: sin(0.1) < sqrt(15)/9 = sin theta_c(n/2) at n = 4, so 0.1 < theta_c(n/2) for n >= 4",
      HI(iv.sin(I("0.1"))) < LO(iv.sqrt(I(15)) / 9))
K41 = (I(41) + I(1) / 2) ** 2 - 25 * (I(41) ** 2 - 1) / 36
ALPHA = iv_asin(I(3) / 5)
v = iv.sqrt(K41) * (PI / 4 - ALPHA)
check("proof", "Lemma 4.10(1): K = (n+1/2)^2 - (n^2-1)/1.44 at n = 41 has sqrt(K)(pi/4 - arcsin 0.6) > pi",
      LO(K41) > 0 and LO(v) > HI(PI), "value in " + enc(v))
check("proof", "Lemma 5.1: (sqrt2/3)/(20 sqrt2) = 1/60 and (2/4)/(59/60) = 30/59 (exact)",
      Fraction(1, 3) * Fraction(1, 20) == Fraction(1, 60) and Fraction(2, 4) / Fraction(59, 60) == Fraction(30, 59))
check("proof", "Lemma 5.1: 1 - 30/(59*8) > 7/8 (exact)", 1 - Fraction(30, 59 * 8) > Fraction(7, 8),
      "1 - 30/472 = %s" % dec(1 - Fraction(30, 472), 6))
v = (1 - 1 / (160 * iv.sqrt(I(2)))) / 2
check("proof", "Lemma 5.4: (1/2)(1 - 1/(160 sqrt2)) >= 0.495", LO(v) >= Fraction("0.495"), "value in " + enc(v))
v = iv.sqrt(1 - I("0.49") ** 2) / I("0.49")
check("proof", "Lemma 6.3: sqrt(1 - 0.49^2)/0.49 < 2", HI(v) < 2, "value in " + enc(v))
check("proof", "Lemma 6.3: 0.4997 - 1e-7 >= 0.49 (exact)", Fraction("0.4997") - Fraction(1, 10 ** 7) >= Fraction("0.49"))
v = (23 / SIG1) ** 2
check("proof", "Lemma 7.1: (23/sigma_1)^2 < 1008, so 11.5/n - sigma_1/(2 sqrt n) < 0 for n >= 1008",
      HI(v) < 1008, "value in " + enc(v))
check("proof", "Lemma 7.3: sin(0.1) < 0.4997 <= sin theta_c(n/2), so theta_1 < 0.1 < theta_c(n/2) for n >= 1008",
      HI(iv.sin(I("0.1"))) < Fraction("0.4997"))
v = 40 * iv.sqrt(2 * PI)
check("proof", "Lemma 7.3: 40 sqrt(2 pi) > 100, so r_c < n^(-3/2)/100 < n^(-1/2)", LO(v) > 100, "value in " + enc(v))
check("proof", "Theorem 1.1 (proof): sin(0.52) < 0.4997 <= sin theta_c(n/2), so theta_c(n/2) > 0.52 for n >= 1008",
      HI(iv.sin(I("0.52"))) < Fraction("0.4997"))
check("proof", "Theorem 1.1 (proof): 0.52 - 1e-7 > 0.1 (band octagons and cap octagons are disjoint; exact)",
      Fraction("0.52") - Fraction(1, 10 ** 7) > Fraction("0.1"))
v = I(2) ** (-2128) * I(2128) ** (-4) * iv.sqrt(I(2128) + I(1) / 2)
check("proof", "after Theorem 1.4: 2^(-n) n^(-4) sqrt(n+1/2) < 1 at n = 2128 (decreasing in n), "
      "so n^-6 + 2^-n n^-10 sqrt(n+1/2) < 2 n^-6", HI(v) < 1)

# ---------------------------------------------------------------------------------------------------
C1C = (1 - 1 / (2 * PI)) / PI


def band(n):
    N = I(n)
    om = iv.sqrt(N + I(1) / 2)
    eps = 1 / N ** 6
    t = I(2) ** (-n) / N ** 10
    bst = iv.exp(iv.log(PI / 2 * (N * N - 1)) / 3) / iv.sqrt(PI)
    rb = bst / (40 * iv.sqrt(I(2)) * N * N * om)
    b2 = C1C * bst * rb
    p1 = eps + t * om
    gb = iv.exp(2 * N * rb) * (1 / I("0.49") + 4 * N * rb) + 12 * om / N ** 4
    sthc = iv.sqrt(N * N - 1) / (2 * N + 1)
    sides = {"B0": (4 * (N + 1) * rb / PI, I(1)),
             "B1": (32 * om, N ** 4),
             "B2": (64 * eps * N * gb ** 2, 7 * bst),
             "B3": (p1, I("0.495") * bst * rb * N * rb / PI),
             "B4": (p1, b2 * N * rb / PI)}
    for k, (a, b) in sides.items():
        assert LO(b) > 0
    ratios = {k: a / b for k, (a, b) in sides.items()}
    return dict(beta_star=bst, r_b=rb, beta_2=b2, pi_1b=p1, g_b=gb, sin_thc=sthc), ratios


RATIO_UB = []
print()
print("[3] Band conditions (B0)-(B4) at n = 1008 (Lemma 6.1; Lemma 6.3)")
BD, BR = band(1008)
for k in ["beta_star", "r_b", "beta_2", "pi_1b", "g_b", "sin_thc"]:
    print("        %-9s in %s" % (k, enc(BD[k])))
for k in ["B0", "B1", "B2", "B3", "B4"]:
    check("proof", "(%s) at n = 1008: ratio < 1" % k, HI(BR[k]) < 1, "ratio <= " + ub(BR[k], 6))
    RATIO_UB.append((HI(BR[k]), "(%s) at n = 1008" % k))
check("proof", "Lemma 6.3: g_b <= 2.042 at n = 1008 (g_b decreases in n)", HI(BD["g_b"]) <= Fraction("2.042"),
      "g_b <= " + ub(BD["g_b"]))
check("proof", "Lemma 6.3: sin theta_c(n/2) = sqrt(n^2-1)/(2n+1) >= 0.4997 at n = 1008 (increases in n)",
      LO(BD["sin_thc"]) >= Fraction("0.4997"), "value >= " + lb(BD["sin_thc"]))
check("proof", "Lemma 6.3: r_b < 1e-7 at n = 1008 (r_b decreases in n)", HI(BD["r_b"]) < Fraction(1, 10 ** 7),
      "r_b <= " + ub(BD["r_b"]))


# ---------------------------------------------------------------------------------------------------
def delta_n(N):
    return ((1 + 1 / (4 * N)) * iv.log(iv.sqrt(I(3))) + iv_acosh(iv.sqrt(I(261))) / (2 * N)
            + N * iv.sqrt(4 * N + 5) / (2 * iv.sqrt(I(3)) * iv.sqrt(N * N - 1) * (2 * N - 1)))


def cap(n, eta):
    N, E = I(n), I(eta)
    om = iv.sqrt(N + I(1) / 2)
    eps = 1 / N ** 6
    q = 1 - MU ** 2 / sin_amu(E) ** 2
    q2 = 1 - MU ** 2 / sin_amu(E / 2) ** 2
    bsp = N * iv.sqrt(q) / iv.sqrt(PI)
    rc = bsp / (40 * iv.sqrt(I(2)) * N * N * om)
    kh = 14 / (N * q2 * iv.sqrt(q2))
    b2c = (1 - kh) * N * iv.sqrt(q2) * rc / (PI * iv.sqrt(PI))
    Dn = delta_n(N)
    Lam = ((1 + eps) * iv.sqrt(7 * (2 * N + 1)) * iv.exp(Dn) * N ** 10
           * iv.exp(-SIG1 * iv.sqrt(N)) * iv.exp(SIG1 * N * rc))
    slow = sin_amu(E - rc)
    Vc = iv.exp(rc * (N + 4) / slow)
    G1 = Vc * (N / slow + 784 * N * N * rc)
    tha = ASMU + E
    sides = {"C0": (rc, E / 2),
             "C1": (kh, I(1) / 2),
             "C2": (tha, TH1 - 1 / iv.sqrt(N)),
             "C3": (4 * (N + 1) * rc / PI, I(1)),
             "C4": (8 * G1 ** 2 * Lam, N * bsp),
             "C5": (Lam, I("0.495") * bsp * rc * N * rc / PI),
             "C6": (Lam, b2c * N * rc / PI)}
    for k, (a, b) in sides.items():
        assert LO(b) > 0
    ratios = {k: a / b for k, (a, b) in sides.items()}
    d = dict(q=q, q2=q2, beta_p=bsp, r_c=rc, kappa_h=kh, Delta_n=Dn, Lambda=Lam, G_1=G1, s_low=slow)
    return d, ratios


CK = ["C0", "C1", "C2", "C3", "C4", "C5", "C6"]
CAPS = {}
print()
print("[4] Cap conditions (C0)-(C6) at n = N_0(eta) (Lemma 7.1)")
for (n, eta) in [(1008, "0.005"), (2268, "0.002"), (6188, "0.001")]:
    d, r = cap(n, eta)
    CAPS[(n, eta)] = (d, r)
    print("    (n, eta) = (%d, %s): kappa_h in %s, q in %s, q_2 in %s" % (n, eta, enc(d["kappa_h"]), enc(d["q"]),
                                                                       enc(d["q2"])))
    for k in CK:
        check("proof", "(%s) at (%d, %s): ratio < 1" % (k, n, eta), HI(r[k]) < 1, "ratio <= " + ub(r[k], 8))
        RATIO_UB.append((HI(r[k]), "(%s) at (n, eta) = (%d, %s)" % (k, n, eta)))
    check("proof", "s_low = sin(theta_a - r_c) > 1/28 at (%d, %s)" % (n, eta), LO(d["s_low"]) > HI(MU))

# ---------------------------------------------------------------------------------------------------
I_ETA = {eta: G_TH1 - G(ASMU + I(eta)) for eta in ["0.005", "0.002", "0.001"]}


def q_eta(eta):
    return 1 - MU ** 2 / sin_amu(I(eta)) ** 2


def rho_minus(n, eta, Ival=None):
    N = I(n)
    Ival = I_ETA[eta] if Ival is None else Ival
    return N / PI * (Ival - 1 / iv.sqrt(N)) - 1 - iv.log((1 + 1 / N) ** 2 / q_eta(eta)) / (4 * PI)


print()
print("[5] Counting (Proposition 8.1, Corollary 1.3)")
for eta in ["0.005", "0.002", "0.001"]:
    print("        I(%s) in %s" % (eta, enc(I_ETA[eta], 14)))
v = 1 / (4 * I_ETA["0.005"] ** 2)
check("proof", "Corollary 1.3: 1/(4 I(0.005)^2) < 1008, so rho_n^- (eta = 0.005) increases for n >= 1008",
      HI(v) < 1008, "value in " + enc(v))
R2128 = rho_minus(2128, "0.005")
R2268 = rho_minus(2268, "0.002")
check("proof", "Corollary 1.3: rho^-_2128 > 15 (eta = 0.005)", LO(R2128) > 15, "rho^- in " + enc(R2128))
check("proof", "Corollary 1.3: rho^-_2268 > 17 (eta = 0.002)", LO(R2268) > 17, "rho^- in " + enc(R2268))
ok = all(30 * (n // 28) == 2 * (n // 2) + n // 14 for n in range(28, 10 ** 5, 28))
check("proof", "Corollary 1.3: 2m'*15 = 2m + n/14, i.e. 15n/14 = n + n/14 (exact, every n in 28N below 10^5)", ok)
for (n, rho) in [(2128, 16), (2268, 18)]:
    m, mm = n // 2, n // 28
    N = m * (m - 1) + 2 * mm * (rho - 1)
    leyd = m * m + m + 1
    check("proof", "Corollary 1.3, n = %d: N >= m(m-1) + 2m'(%d-1) = %d, D >= %d > k^2+k+1 = %d, N >= k(k+1) + n/14 = %d"
          % (n, rho, N, N + 1, leyd, m * (m + 1) + n // 14), N + 1 > leyd and N >= m * (m + 1) + n // 14)

# ---------------------------------------------------------------------------------------------------
print()
print("[6] Supplementary checks (not used in any proof)")
print("    Table 1 (printed values agree with the enclosures to the printed digits):")
T1 = {1008: dict(beta_star="65.933364", r_b="3.6121954e-8", beta_2="6.3744478e-7", pi_1b="9.5331584e-19",
                 g_b="2.0411106", B0="4.64e-5", B1="9.84e-10", B2="5.55e-16", B3="6.98e-8", B4="1.29e-7"),
      2268: dict(beta_star="113.21232", r_b="8.1688931e-9", beta_2="2.4752725e-7", pi_1b="7.3475356e-21",
                 g_b="2.0409661", B0="2.36e-5", B1="5.76e-11", B2="5.61e-18", B3="2.72e-9", B4="5.03e-9")}
for n, row in T1.items():
    d, r = band(n)
    bad = [k for k, s in row.items() if not agrees(d[k] if k in d else r[k], s, "round")]
    check("supp", "Table 1, n = %d: all %d entries" % (n, len(row)), not bad, ("mismatch: %s" % bad) if bad else "")
print("    Table 2:")
T2 = {(1008, "0.005"): dict(q="0.23039422", q2="0.12648314", beta_p="272.97407", r_c="1.4955033e-7",
                            kappa_h="0.30875824", Delta_n="0.56026839", Lambda="3.65e-38", G_1="24972.004",
                            C0="5.98e-5", C1="0.6175", C2="0.6211", C3="1.92e-4", C4="6.62e-34", C5="3.77e-29",
                            C6="1.14e-28"),
      (2268, "0.002"): dict(q="0.10318425", q2="0.053699019", beta_p="411.03124", r_c="2.965817e-8",
                            kappa_h="0.49606142", Delta_n="0.55619728", Lambda="2.31e-69", G_1="60365.928",
                            C0="2.97e-5", C1="0.9921", C2="0.4959", C3="8.57e-5", C4="7.22e-65", C5="1.79e-59",
                            C6="7.64e-59"),
      (6188, "0.001"): dict(q="0.053699019", q2="0.027405413", beta_p="809.01867", r_c="4.7477763e-9",
                            kappa_h="0.49868144", Delta_n="0.55327948", Lambda="5.08e-133", G_1="168825.44",
                            C0="9.50e-6", C1="0.9974", C2="0.4353", C3="3.74e-5", C4="2.31e-128", C5="2.86e-122",
                            C6="1.24e-121")}
for key, row in T2.items():
    d, r = CAPS[key]
    bad = [k for k, s in row.items() if not agrees(d[k] if k in d else r[k], s, "round")]
    check("supp", "Table 2, (n, eta) = (%d, %s): all %d entries" % (key[0], key[1], len(row)), not bad,
          ("mismatch: %s" % bad) if bad else "")
for (n, eta) in [(2240, "0.002"), (6160, "0.001")]:
    d, r = cap(n, eta)
    check("supp", "caption of Table 2: (C1) fails at (n, eta) = (%d, %s)" % (n, eta), LO(r["C1"]) > 1,
          "ratio >= " + lb(r["C1"]))
print("    Table 3:")
T3 = [(1008, "0.005", "3.514", 4, 253728, 254520, "0.249717"),
      (2016, "0.005", "14.065", 15, 1017072, 1017072, "0.250248"),
      (2128, "0.005", "15.311", 16, 1133312, 1133160, "0.250269"),
      (2268, "0.002", "17.704", 18, 1287576, 1287090, "0.250315"),
      (6188, "0.001", "67.163", 68, 9599356, 9575930, "0.250693"),
      (28000, "0.001", "368.29", 369, 196722000, 196014000, "0.250921"),
      (100800, "0.001", "1419.7", 1420, 2550326400, 2540210400, "0.251001")]
for (n, eta, rs, rc_, Ns, mms, rat) in T3:
    r = rho_minus(n, eta)
    m, mm = n // 2, n // 28
    ceil_ok = math.ceil(LO(r)) == math.ceil(HI(r)) == rc_
    Nn = m * (m - 1) + 2 * mm * max(rc_ - 1, 0)
    ok = (agrees(r, rs, "round") and ceil_ok and Nn == Ns and m * (m + 1) == mms
          and agrees(Fraction(Nn, n * n), rat, "round"))
    check("supp", "Table 3, n = %d, eta = %s: rho^-, its ceiling %d, count %d, m(m+1), N/n^2" % (n, eta, rc_, Ns), ok,
          "rho^- in " + enc(r))
r = rho_minus(2100, "0.005")
check("supp", "proof of Corollary 1.3: rho^-_2100 = 14.998... < 15 (eta = 0.005)",
      HI(r) < 15 and agrees(r, "14.998", "trunc"), "rho^- in " + enc(r))
print("    constants in the text and in Section 9:")
TXT = [("theta_1 (Section 1.3)", TH1, "0.0970632485", "trunc"),
       ("theta_1 (Lemma 4.12(c))", TH1, "0.09706324851341022881845", "trunc"),
       ("theta_1 (Section 9)", TH1, "0.09706324851341022", "trunc"),
       ("sigma_1 (Lemma 4.12(c))", SIG1, "5.0615392251009269", "trunc"),
       ("sigma_1 >= 5.061539225 (Section 9)", SIG1, "5.061539225", "lower"),
       ("c_0(1/28) (Section 1.3)", C0, "0.00108207226169", "trunc"),
       ("c_0(1/28) (Lemma 4.12(d))", C0, "0.0010820722616943343979", "trunc"),
       ("c_0(1/28) (Section 9)", C0, "0.001082072261694334", "trunc"),
       ("1/4 + c_0 (abstract)", C0 + I(1) / 4, "0.25108207", "trunc"),
       ("1/4 + c_0 (caption of Table 3)", C0 + I(1) / 4, "0.2510820722", "trunc"),
       ("1/4 + c_0 (Section 10)", C0 + I(1) / 4, "0.2510820", "trunc"),
       ("c_1 (Lemma 4.10)", C1C, "0.26764", "trunc"),
       ("c_1 (Section 9)", C1C, "0.2676492", "trunc"),
       ("sqrt(K)(pi/4 - arcsin 0.6) at n = 41 (Lemma 4.10)", iv.sqrt(K41) * (PI / 4 - ALPHA), "3.3446", "round"),
       ("I(0.005) >= 0.0459302024 (Section 9)", I_ETA["0.005"], "0.0459302024", "lower"),
       ("I(0.002) >= 0.0471567731 (Section 9)", I_ETA["0.002"], "0.0471567731", "lower"),
       ("I(0.001) >= 0.0474362614 (Section 9)", I_ETA["0.001"], "0.0474362614", "lower"),
       ("I(0.005) (proof of Corollary 1.3)", I_ETA["0.005"], "0.0459302", "trunc"),
       ("q(0.005) (proof of Corollary 1.3)", q_eta("0.005"), "0.2303942", "trunc"),
       ("rho^-_2128 (proof of Corollary 1.3)", R2128, "15.3108", "trunc"),
       ("rho^-_2268 (proof of Corollary 1.3)", R2268, "17.7038", "trunc"),
       ("(C1) ratio at (2268, 0.002) (proof of Lemma 7.1)", CAPS[(2268, "0.002")][1]["C1"], "0.99213", "upper"),
       ("(C1) ratio at (6188, 0.001) (proof of Lemma 7.1)", CAPS[(6188, "0.001")][1]["C1"], "0.99737", "upper"),
       ("(C1) ratio at (2268, 0.002) (Section 9)", CAPS[(2268, "0.002")][1]["C1"], "0.99212", "trunc"),
       ("(C1) ratio at (6188, 0.001) (Section 9)", CAPS[(6188, "0.001")][1]["C1"], "0.99736", "trunc"),
       ("Delta_1008 (Section 9)", CAPS[(1008, "0.005")][0]["Delta_n"], "0.5602684", "round"),
       ("Delta_2268 (Section 9)", CAPS[(2268, "0.002")][0]["Delta_n"], "0.5561973", "round"),
       ("Delta_6188 (Section 9)", CAPS[(6188, "0.001")][0]["Delta_n"], "0.5532795", "round")]
for (lab, x, s, mode) in TXT:
    check("supp", "%s: %s %s" % (lab, s, {"trunc": "(leading digits)", "round": "(rounded)",
                                          "lower": "(lower bound)", "upper": "(upper bound)"}[mode]),
          agrees(x, s, mode))
print("    Remark 8.4 (c_0(1/(4k)) for odd k, printed to 6 decimals):")
for k, s in [(3, "0.000257"), (5, "0.001008"), (7, "0.001082"), (9, "0.001015"), (11, "0.000926")]:
    mu = I(1) / (4 * k)
    c = 2 * mu / PI * G_iv(mu, iv.sqrt(1 - mu * mu), TH1)
    check("supp", "c_0(1/%d) = %s" % (4 * k, s), agrees(c, s, "round"), "value in " + enc(c))
print("    Remark 8.2 (eta adapted to n; n >= 1008, so (B0)-(B4) hold by Lemma 6.1):")
for (n, eta) in [(2044, "0.00214"), (2072, "0.00212"), (2100, "0.0021")]:
    d, r = cap(n, eta)
    Iv = G_TH1 - G(ASMU + I(eta))
    rm = rho_minus(n, eta, Iv)
    check("supp", "(n, eta) = (%d, %s): (C0)-(C6) hold and rho^- > 15" % (n, eta),
          all(HI(r[k]) < 1 for k in CK) and LO(d["s_low"]) > HI(MU) and LO(rm) > 15,
          "(C1) ratio <= %s, rho^- in %s" % (ub(r["C1"]), enc(rm)))
print("    cross-check of the closed form of I(eta) by Riemann sums of the increasing integrand (2000 nodes):")
for eta in ["0.005", "0.002", "0.001"]:
    tha = ASMU + I(eta)
    f = lambda x: iv.sqrt(1 - MU * MU / iv.sin(x) ** 2)
    a, b = I(hi(tha)), I(lo(TH1))
    h = (b - a) / 2000
    low = LO(h * sum((f(a + j * h) for j in range(2000)), I(0)))
    a, b = I(lo(tha)), I(hi(TH1))
    h = (b - a) / 2000
    upp = HI(h * sum((f(a + j * h) for j in range(1, 2001)), I(0)))
    check("supp", "I(%s): left sum <= closed form <= right sum" % eta, low <= LO(I_ETA[eta]) and HI(I_ETA[eta]) <= upp,
          "sums: [%s, %s]" % (dec(low, 8), dec(upp, 8, up=True)))

# ---------------------------------------------------------------------------------------------------
print()
print("SUMMARY")
allp = all(ok for _, ok in PROOF)
alls = all(ok for _, ok in SUPP)
print("  inequalities used in proofs: %d checked, all PASS: %s" % (len(PROOF), allp))
RATIO_UB.sort(reverse=True)
print("  smallest margins among (B0)-(B4), (C0)-(C6):")
for val, lab in RATIO_UB[:3]:
    print("    %s: ratio <= %s" % (lab, dec(val, 8, up=True)))
print("  rho^-_2128 >= %s > 15,  rho^-_2268 >= %s > 17" % (lb(R2128), lb(R2268)))
print("  supplementary checks: %d checked, all PASS: %s" % (len(SUPP), alls))
sys.exit(0 if allp and alls else 1)

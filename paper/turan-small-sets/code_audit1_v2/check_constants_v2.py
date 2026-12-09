"""Paper auditor 1, version 2: numerical constants of Section 9 of main.tex (54e61e30).

Each check prints PASS/FAIL.  mpmath with 50 digits; grid checks over (s, Lambda) where a
claimed inequality involves ceilings/floors.  Also checks the regrouping of the sparse-cluster
example of Section 12 (frequencies jD and jD+Lambda) against the hypotheses of Proposition 8.7
(s_0 = 1) and Theorem 9.9.
Usage: python3 check_constants_v2.py
"""
import mpmath as mp
import random
from fractions import Fraction as Fr

mp.mp.dps = 50
pi = mp.pi
results = []


def check(name, ok, detail=""):
    results.append(bool(ok))
    print(f"{'PASS' if ok else 'FAIL'}  {name}  {detail}")


# Lemma 9.1 (G)
c = mp.mpf(1) / 10
check("L9.1  c^2/(1+c^2) = 1/101", mp.almosteq(c**2 / (1 + c**2), mp.mpf(1) / 101, 1e-45))
worst = mp.mpf(0)
for i in range(0, 1001):
    b2 = mp.mpf(i) / 1000  # |beta|^2
    mu = (-(1 - c**2) + mp.sqrt((1 - c**2) ** 2 + 4 * c**2 * b2)) / 2
    worst = max(worst, mu / (2 * mu + 1 - c**2))
check("L9.1  max_{|beta|<=1} mu/(2mu+1-c^2) = 1/101 (grid)", mp.almosteq(worst, mp.mpf(1) / 101, 1e-40), f"{mp.nstr(worst, 12)}")

# constants before Lemma 9.4
check("3/log 2 < 4.33", 3 / mp.log(2) < mp.mpf("4.33"), mp.nstr(3 / mp.log(2), 8))
check("4.33*6.72 + 1 <= 31", mp.mpf("4.33") * mp.mpf("6.72") + 1 <= 31, mp.nstr(mp.mpf("4.33") * mp.mpf("6.72") + 1, 8))
check("4.33*5.56 + 2/pi <= 31", mp.mpf("4.33") * mp.mpf("5.56") + 2 / pi <= 31, mp.nstr(mp.mpf("4.33") * mp.mpf("5.56") + 2 / pi, 8))
bad = 0
worst_ratio = 0
for s in range(1, 201):
    for L10 in range(0, 2001, 7):
        Lam = mp.mpf(L10) / 10
        Na = s - 1 + 2 * Lam / pi
        Ka = mp.mpf("6.72") * (s - 1) + mp.mpf("5.56") * Lam
        ell = int(mp.ceil(3 * Ka / mp.log(2))) + 12
        d = ell + int(mp.floor(Na))
        r = d / (s + Lam + 1)
        worst_ratio = max(worst_ratio, r)
        if d > 31 * (s + Lam + 1) or Ka + 1 > 7 * (s + Lam + 1):
            bad += 1
check("d <= 31(s+Lam+1) and K_a+1 <= 7(s+Lam+1) on grid s<=200, Lam<=200", bad == 0, f"max d/(s+Lam+1) = {mp.nstr(worst_ratio, 6)}")

# Lemma 9.4 (AP)
check("sqrt(pi/2) <= 1.2534", mp.sqrt(pi / 2) <= mp.mpf("1.2534"), mp.nstr(mp.sqrt(pi / 2), 8))
check("sqrt(pi/2)*4/pi <= 1.5958", mp.sqrt(pi / 2) * 4 / pi <= mp.mpf("1.5958"), mp.nstr(mp.sqrt(pi / 2) * 4 / pi, 8))
check("3pi/2 + 1/4 <= 4.9625", 3 * pi / 2 + mp.mpf(1) / 4 <= mp.mpf("4.9625"), mp.nstr(3 * pi / 2 + mp.mpf(1) / 4, 8))
check("2 + 1/pi <= 2.3184", 2 + 1 / pi <= mp.mpf("2.3184"), mp.nstr(2 + 1 / pi, 8))
cs = mp.mpf("1.2534") + mp.mpf("4.9625") + mp.mpf("0.5")
cl = 1 + mp.mpf("1.5958") + mp.mpf("2.3184") + 2 / pi
check("(s-1): 1.2534+4.9625+1/2 <= 6.716 <= 6.72", cs <= mp.mpf("6.716") <= mp.mpf("6.72"), mp.nstr(cs, 8))
check("Lam: 1+1.5958+2.3184+2/pi <= 5.551 <= 5.56", cl <= mp.mpf("5.551") <= mp.mpf("5.56"), mp.nstr(cl, 8))
okid = True
for s in range(1, 30):
    for Lam in [mp.mpf(0), mp.mpf("0.7"), mp.mpf(3), mp.mpf(50)]:
        Na = s - 1 + 2 * Lam / pi
        Sa = mp.mpf(s - 1) / 4 + Lam / pi
        lhs = pi * (s - 1 + Na) * Sa
        rhs = pi / 2 * (s - 1 + Lam / pi) * (s - 1 + 4 * Lam / pi)
        okid &= mp.almosteq(lhs, rhs, 1e-40)
        okid &= mp.sqrt(lhs) <= mp.sqrt(pi / 2) * (s - 1 + 4 * Lam / pi) + mp.mpf(10) ** -40
        imb = Lam + pi / 2 * (2 * (s - 1) + Na) + Sa
        okid &= imb <= mp.mpf("4.9625") * (s - 1) + mp.mpf("2.3184") * Lam + mp.mpf(10) ** -40
check("(iv) identity and (v) bound on a grid", okid)
ystar = 2 / mp.log(2) - 2
mx = (ystar + 2) * mp.power(2, -ystar / 2)
check("max_{y>=0} (y+2)2^{-y/2} < 2.13", mx < mp.mpf("2.13"), f"max at y={mp.nstr(ystar, 6)}: {mp.nstr(mx, 8)}")
check("2.13/32 < 1/10 and 2^-6 < 1/10", mp.mpf("2.13") / 32 < mp.mpf("0.1") and mp.mpf(2) ** -6 < mp.mpf("0.1"))
oktail = all(mp.almosteq(mp.nsum(lambda k: k * mp.power(2, 1 - k), [l + 1, mp.inf]), 2 * (l + 2) * mp.power(2, -l), 1e-30)
             for l in [12, 13, 40, 100])
check("sum_{k>l} k 2^{1-k} = 2(l+2)2^{-l}", oktail)
okexp = True
for Ka in [mp.mpf(0), mp.mpf(1), mp.mpf("6.72"), mp.mpf(100), mp.mpf(1000)]:
    ell = int(mp.ceil(3 * Ka / mp.log(2))) + 12
    okexp &= mp.exp(3 * Ka / 2) * mp.power(2, -ell) <= mp.power(2, -mp.mpf(ell) / 2 - 6)
check("e^{3K_a/2}2^{-l} <= 2^{-l/2-6} for l = ceil(3K_a/log2)+12", okexp)

# Theorem 9.2 (VW)
CW = 2 * pi
CV = 31 * mp.mpf("1.01") * (20 * CW + mp.mpf("0.5"))
check("C_V = 31*1.01*(20C_W+1/2) >= 7 for C_W >= 2pi", CV >= 7, f"C_V >= {mp.nstr(CV, 6)}")
eps = mp.mpf("0.1")
check("(1-2eps)/(1+eps) >= 1/2", (1 - 2 * eps) / (1 + eps) >= mp.mpf("0.5"), mp.nstr((1 - 2 * eps) / (1 + eps), 6))
check("N4 caveat: D_1 = 128 pi C_V (s+Lam+1) > 10^6 (s+Lam+1)", 128 * pi * CV > 10**6, mp.nstr(128 * pi * CV, 6))

# Theorem 9.6 (P) and Corollary 9.7
check("T <= 2pi/D_1 <= 1/64 (C_V >= 1)", 2 * pi / (128 * pi) <= mp.mpf(1) / 64)
check("irregular measure 4C_V(s+Lam+1)*2pi/D_1 = 1/16", mp.almosteq(4 * 2 * pi / (128 * pi), mp.mpf(1) / 16, 1e-45))
check("8x/(64(n-1)) <= x/8 for n >= 2", mp.mpf(8) / 64 <= mp.mpf(1) / 8)
okc = True
for cc in [mp.mpf(1), mp.mpf("0.5"), mp.mpf("0.01")]:
    for kap in [mp.mpf("0.01"), mp.mpf(1), mp.mpf(10)]:
        K1 = 256 * pi * 1 * (2 + kap) / cc
        okc &= 32 * pi / cc + mp.mpf(1) / 8 <= K1
check("32pi/c + 1/8 <= K_1 = 256 pi C_V (2+kappa)/c (C_V >= 1)", okc)
okD = True
for s in range(1, 50):
    for kap in [Fr(1, 100), Fr(1), Fr(10)]:
        # common factor 128 pi C_V >= 128 pi divided out; exact rational arithmetic
        okD &= (1 + kap) * s + 1 <= (2 + kap) * s
        for m in [1, 2, 7, 100]:
            okD &= (m - 1) * (2 + kap) * s + kap * s / 128 <= (2 + kap) * m * s
check("D_1 <= 128 pi C_V(2+kappa)s and (m-1)D_1 + kappa s <= 128 pi C_V (2+kappa) m s", okD)
x = mp.mpf(1) / 32 * (1 - mp.mpf(10) ** -30)
check("x < 1/32 => sqrt(8x) < 1/2; K x < 1/8 => (Kx)^{1/3} < 1/2", mp.sqrt(8 * x) < mp.mpf("0.5") and mp.cbrt(mp.mpf(1) / 8) <= mp.mpf("0.5"))

# Lemma 9.8 (MV) and Theorem 9.9
v = mp.sqrt(mp.mpf("0.8")) - mp.sqrt(mp.mpf(8) / 15) * mp.mpf(1) / 16 * mp.exp(mp.mpf(1) / 16)
check("sqrt(0.8) - sqrt(8/15)(1/16)e^{1/16} >= 0.8458", v >= mp.mpf("0.8458"), mp.nstr(v, 8))
check("0.8458^2 >= 0.7153", mp.mpf("0.8458") ** 2 >= mp.mpf("0.7153"), mp.nstr(mp.mpf("0.8458") ** 2, 8))
check("0.7153 e^{-1/8} >= 0.63", mp.mpf("0.7153") * mp.exp(-mp.mpf(1) / 8) >= mp.mpf("0.63"), mp.nstr(mp.mpf("0.7153") * mp.exp(-mp.mpf(1) / 8), 8))
check("3pi/gamma = T/5 and 1/3+1/5 = 8/15 (T = 15pi/gamma)", mp.almosteq(3 * pi, 15 * pi / 5, 1e-45) and mp.almosteq(mp.mpf(1) / 3 + mp.mpf(1) / 5, mp.mpf(8) / 15, 1e-45))
check("T = 15pi/gamma <= 15pi/(3840 pi) = 1/256", mp.almosteq(15 * pi / (3840 * pi), mp.mpf(1) / 256, 1e-45))
check("16 C_V(s+w+1) * 15pi/gamma_1 = 1/16", mp.almosteq(16 * 15 * pi / (3840 * pi), mp.mpf(1) / 16, 1e-45))
check("sqrt(0.63/4) >= 0.39 and 1/0.39 < 2.6", mp.sqrt(mp.mpf("0.63") / 4) >= mp.mpf("0.39") and 1 / mp.mpf("0.39") < mp.mpf("2.6"),
      f"{mp.nstr(mp.sqrt(mp.mpf('0.63') / 4), 6)}, {mp.nstr(1 / mp.mpf('0.39'), 6)}")
check("15 pi kappa'' * 8 = 120 pi kappa''; x < 1/(960 pi kappa'') => 120 pi kappa'' x < 1/8", mp.almosteq(120 * pi / (960 * pi), mp.mpf(1) / 8, 1e-45))
okG = True
for s in range(1, 40):
    for kap in [mp.mpf("0.01"), mp.mpf(1), mp.mpf(10)]:
        for kp in [mp.mpf("0.1"), mp.mpf(1), mp.mpf(7)]:
            for k in [1, 2, 5, 1000]:
                lhs = kp * (k - 1) * 3840 * pi * ((1 + kap) * s + 1) + kap * s
                okG &= lhs <= (3840 * pi * kp * (2 + kap) + kap) * k * s
check("Cor 9.10(b): kappa'(k-1)gamma_1 + kappa s <= (3840 pi C_V kappa'(2+kappa)+kappa) k s (C_V >= 1)", okG)

# Section 12, sparse-cluster example: frequencies jD and jD+Lam (all h_j nonzero), Lam < D < C Lam.
random.seed(1)
delta = 1 / (2 * 3840 * float(pi) * float(CV))
Lstar = 6 * 3840 * float(pi) * float(CV)
okS = True
cases = {"P8.7": 0, "T9.9": 0, "ThmA": 0}
for _ in range(20000):
    C = random.choice([1.5, 3.0, 10.0])
    Lam = 10 ** random.uniform(-1, 9)
    D = Lam * (1 + 10 ** random.uniform(-12, 0) * (C - 1))
    m = random.randint(1, 500)
    n = 2 * m
    spread = (m - 1) * D + Lam
    if D - Lam >= delta * Lam:
        gam = min(Lam, D - Lam)
        okS &= spread <= (C / delta) * (n - 1) * gam
        cases["P8.7"] += 1
    elif Lam >= Lstar:
        w, gam = D - Lam, Lam
        okS &= gam >= 3840 * float(pi) * float(CV) * (2 + w + 1) and spread <= 2 * (n - 1) * gam
        cases["T9.9"] += 1
    else:
        okS &= spread <= 2 * Lstar * (n - 1)
        cases["ThmA"] += 1
check("sparse-cluster example regrouped: hypotheses of Prop 8.7 (s_0=1), Thm 9.9 (s=2, kappa''=2) or Thm A hold", okS, str(cases))

print(f"\n{sum(results)}/{len(results)} PASS")

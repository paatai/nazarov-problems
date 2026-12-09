"""Paper audit 2, version 2: interval-arithmetic check of every explicit constant
in Section 7 (Theorems F, G, 7.13, Lemmas 7.6-7.8, 7.11, Propositions 7.9, 7.12,
Corollaries H and 7.15) and Section 10.2 (Proposition 10.3, Lemma 10.4) of
paper/chemotaxis-bound/main.tex (md5 4ce1ea32dbc62d7b2949cef80911dda9), plus the
constant in the proof proposed for Remark 7.4(b).

Every quantity is enclosed in an mpmath interval (iv, 40 digits); a check passes
only if the whole enclosure satisfies the stated inequality.  Where the paper
asserts a bound for all gamma >= gamma_min, the monotonicity argument is given in
the comment and the check is made at gamma_min.
"""
from mpmath import iv, mp

iv.dps = 40
mp.dps = 40

I = iv.mpf
pi = iv.pi
e = iv.e
sqrt, exp, log = iv.sqrt, iv.exp, iv.log
r1 = 1 / sqrt(2)

results = []


def check(name, value, rel, bound, note=""):
    v = I(value)
    lo, hi = mp.mpf(v.a), mp.mpf(v.b)
    b = I(bound)
    blo, bhi = mp.mpf(b.a), mp.mpf(b.b)
    if rel == "<=":
        ok = hi <= blo
    elif rel == "<":
        ok = hi < blo
    elif rel == ">=":
        ok = lo >= bhi
    elif rel == ">":
        ok = lo > bhi
    else:
        raise ValueError(rel)
    mid = (lo + hi) / 2
    results.append((ok, name, mid, rel, bound, note))


# ---------------------------------------------------------------- Theorem F
check("Thm F: 8/r1^2", 8 / r1**2, "<=", "16.000000001", "= 16 exactly")
check("Thm F: 8/r1^2", 8 / r1**2, ">=", "15.999999999")
check("Thm F: 4/r1 = 4 sqrt2", 4 / r1 - 4 * sqrt(2), "<=", "1e-30")
check("Rem 7.4(c): 64+8 sqrt2", 64 + 8 * sqrt(2), "<=", 76)
# (16+4s2 a)(64+8s2 a) <= (40+8.5a)^2 for a>=0: difference has positive coefficients
check("Thm G: RHS-LHS const coeff 1600-1024", I(1600) - 1024, ">", 0)
check("Thm G: RHS-LHS a-coeff 680-384 sqrt2", 680 - 384 * sqrt(2), ">", 0)
check("Thm G: RHS-LHS a^2-coeff 72.25-64", I("72.25") - 64, ">", 0)

# ---------------------------------------------------------------- Lemma 7.6
check("L7.6 Step4: psi_35(1/2)=(2/sqrt pi)e^{-1/4+1/70}", 2 / sqrt(pi) * exp(-I(1) / 4 + I(1) / 70), "<=", "0.8915")
check("L7.6 Step4: limit (2/sqrt pi)e^{-1/4}", 2 / sqrt(pi) * exp(-I(1) / 4), "<=", "0.8789")
d1 = 1 - r1
check("L7.6 Step5: (1-log2)/16", (1 - log(2)) / 16, "<=", "0.01918")
check("L7.6 Step5: d^2/2, d=1-r1", d1**2 / 2, ">=", "0.04289")
check("L7.6 Step5: 1/70 <= d^2/6", d1**2 / 6 - I(1) / 70, ">=", 0)
check("L7.6 Step5: e^{1/4+1/70}", exp(I(1) / 4 + I(1) / 70), "<=", "1.31")
check("L7.6 Step5: 1.31 d 2^{3/2}/(2 sqrt pi)", I("1.31") * d1 * 2 * sqrt(2) / (2 * sqrt(pi)), "<=", "0.307")
check("L7.6 Step5: 0.04289-0.01918 >= 0.0237", I("0.04289") - I("0.01918"), ">=", "0.0237")
check("L7.6 Step5: max_g g^{1/2}e^{-0.0237g}=(2*0.0237e)^{-1/2}", 1 / sqrt(2 * I("0.0237") * e), "<=", "2.786")
check("L7.6 Step5: 0.307*2.786", I("0.307") * I("2.786"), "<=", "0.86")

# ---------------------------------------------------------------- Lemma 7.7
check("L7.7: (1+r1)/2 >= 0.8535", (1 + r1) / 2, ">=", "0.8535")
check("L7.7: zeta_c sqrt(2pi) kappa^{3/2}/e^{1/k} = 2 sqrt2 sqrt(2pi)", 2 * sqrt(2) * sqrt(2 * pi), "<=", "7.1")
check("L7.7: log(4 sqrt2) >= 1.73", log(4 * sqrt(2)), ">=", "1.73")
check("L7.7: 4(1-r1) <= 1.18", 4 * (1 - r1), "<=", "1.18")
check("L7.7: 1/0.8535 <= 1.172", 1 / I("0.8535"), "<=", "1.172")
# gamma*(7.1 e^{1/k} k^{-3/2} + 1.18/(g-8) - 1.73/(0.8535 g)) is decreasing in g (each term), so check at g=100
g = I(100)
kap = g * (1 + r1) / 2
rest = g * (I("7.1") * exp(1 / kap) / kap ** I("1.5") + I("1.18") / (g - 8) - I("1.73") / (I("0.8535") * g))
check("L7.7: gamma*remainder at gamma=100 (decreasing)", rest, "<=", "0.17")
check("L7.7: 1.172 log100 + 0.17 <= 1.5 log100", I("1.5") * log(g) - I("1.172") * log(g) - I("0.17"), ">=", 0)

# ---------------------------------------------------------------- Lemma 7.8
check("L7.8: sqrt(1/(16 pi))", sqrt(1 / (16 * pi)), "<=", "0.14105")
mu = g / 8
delta0 = 1 / (sqrt(2) * (mu - 1) * sqrt(mu - 2))
check("L7.8: delta0*gamma^{3/2} at 100 (paper: 18.976)", delta0 * g ** I("1.5"), "<=", "18.976")
check("L7.8: delta0*gamma^{3/2} at 100 > 18.975", delta0 * g ** I("1.5"), ">", "18.975")
check("L7.8: delta0*gamma^{3/2} at 100 <= 19", delta0 * g ** I("1.5"), "<=", 19)
check("L7.8: limit 8^{3/2}/sqrt2 = 16", I(8) ** I("1.5") / sqrt(2), "<=", "16.0000000001")
check("L7.8: Chebyshev needs mu>=4 (gamma>=32): mu-2-2 at gamma=32 (exact)", I(32) / 8 - 2 - 2, ">=", 0)

# ---------------------------------------------------------------- Proposition 7.9
t0 = 1 / (2 * g)
check("P7.9: 1.35/(1/2-t0) <= 2.73", I("1.35") / (I("0.5") - t0), "<=", "2.73")
check("P7.9: sqrt2*2.73 <= 3.9", sqrt(2) * I("2.73"), "<=", "3.9")
# (sqrt2+3.9 log g)/g^{1/4} has negative derivative iff sqrt2+3.9 log g > 15.6, i.e. g > 38
check("P7.9: (sqrt2+3.9 log100)/100^{1/4} (decreasing for g>38)", (sqrt(2) + I("3.9") * log(g)) / g ** I("0.25"), "<=", "6.2")
check("P7.9 (g3): 1.35/(1/4-t0) <= 5.52", I("1.35") / (I("0.25") - t0), "<=", "5.52")
check("P7.9 (g3): 2*5.52 <= 11.1", 2 * I("5.52"), "<=", "11.1")
check("P7.9: delta0 at 100 <= 0.019", delta0, "<=", "0.019")
check("P7.9: 1-3/8-delta0 >= 0.606", 1 - I(3) / 8 - delta0, ">=", "0.606")
check("P7.9: (2/0.606)*0.14105*2 <= 0.94", 2 / I("0.606") * I("0.14105") * 2, "<=", "0.94")
check("P7.9: 3.6 sqrt19 <= 15.7", I("3.6") * sqrt(19), "<=", "15.7")
check("P7.9: lambda=1/(1.88 sqrt100) <= 1/8", 1 / (I("1.88") * sqrt(g)), "<=", "0.125")
check("P7.9: 2 sqrt1.88 <= 2.75", 2 * sqrt(I("1.88")), "<=", "2.75")
check("P7.9: log100/sqrt100 <= 0.461 (decreasing for g>e^2)", log(g) / sqrt(g), "<=", "0.461")
check("P7.9: 11.1*0.461/sqrt1.88 <= 3.74", I("11.1") * I("0.461") / sqrt(I("1.88")), "<=", "3.74")
check("P7.9: 2.75+15.7+3.74 <= 22.2", I("2.75") + I("15.7") + I("3.74"), "<=", "22.2")
check("P7.9: 2 sqrt0.9 <= 1.9", 2 * sqrt(I("0.9")), "<=", "1.9")
check("P7.9: 1/(0.9*100) <= 1/2 (bathtub fits in [0,1/2])", 1 / (I("0.9") * g), "<=", "0.5")

# ---------------------------------------------------------------- Theorem G
check("Thm G: 8.5*25", I("8.5") * 25, "<=", "212.5")
check("Thm G: 640 pi/(2 pi)", 640 * pi / (2 * pi), "<=", "320.0000000001")
check("Thm G: 76/(2pi) <= 320", I(76) / (2 * pi), "<=", 320)
check("Thm G: 40/(2pi) <= 320", I(40) / (2 * pi), "<=", 320)
check("Thm G: 212.5/(2pi) <= 34", I("212.5") / (2 * pi), "<=", 34)
check("Thm G uncond.: (40+8.5 sqrt2)/(2pi) <= 320", (40 + I("8.5") * sqrt(2)) / (2 * pi), "<=", 320)
check("Thm G uncond.: 8.5*1.9/(2pi) <= 2.6", I("8.5") * I("1.9") / (2 * pi), "<=", "2.6")

# ---------------------------------------------------------------- Lemma 7.11 / Proposition 7.12
check("L7.11: (2^{3/2}/sqrt pi)e^{-1/4+1/200} < 1.25 (paper: 1.249013)", 2 * sqrt(2) / sqrt(pi) * exp(-I(1) / 4 + I(1) / 200), "<", "1.25")
check("L7.11: = 1.249013...", 2 * sqrt(2) / sqrt(pi) * exp(-I(1) / 4 + I(1) / 200), ">", "1.249012")
check("L7.11: d=1-r1-0.1 >= 0.19", 1 - r1 - I("0.1"), ">=", "0.19")
check("L7.11: t0=0.005 <= 0.19^2/6", I("0.19") ** 2 / 6 - I("0.005"), ">=", 0)
check("P7.12: 1.25*1.5/(1/2-t0)*sqrt2 <= 5.4", I("1.25") * I("1.5") / (I("0.5") - t0) * sqrt(2), "<=", "5.4")
check("P7.12: 5 sqrt(19) <= 21.8", 5 * sqrt(19), "<=", "21.8")
check("P7.12: 2*1.25*1.5/(1/4-t0) <= 15.4", 2 * I("1.25") * I("1.5") / (I("0.25") - t0), "<=", "15.4")
check("P7.12: 15.4*0.461/sqrt1.88 <= 5.2", I("15.4") * I("0.461") / sqrt(I("1.88")), "<=", "5.2")
check("P7.12: 2.75+21.8+5.2 <= 30", I("2.75") + I("21.8") + I("5.2"), "<=", 30)
# case a<r0<=1: (sqrt2 + 5.4 e^{K^2/2} log g)/g^{1/4} <= (sqrt2/g^{1/4} + 5.4 log g/g^{1/4}) e^{K^2/2}; log g/g^{1/4} decreasing for g>e^4
check("P7.12: sqrt2/100^{1/4}+5.4 log100/100^{1/4} <= 30", sqrt(2) / g ** I("0.25") + I("5.4") * log(g) / g ** I("0.25"), "<=", 30)

# ---------------------------------------------------------------- Theorem 7.13
check("T7.13: 4 sqrt2 * 30 <= 170", 4 * sqrt(2) * 30, "<=", 170)
check("T7.13: 4 sqrt2 <= 170 (r0=r term)", 4 * sqrt(2), "<=", 170)
check("T7.13: 16/(2pi) <= 3", I(16) / (2 * pi), "<=", 3)
check("T7.13: 170/(2pi) <= 28", I(170) / (2 * pi), "<=", 28)
check("T7.13 K=2: 320+3e^2 <= 342.2", 320 + 3 * exp(I(2)), "<=", "342.2")
check("T7.13 K=2: 34+28e^4 <= 1562.8 (paper: 1562.748)", 34 + 28 * exp(I(4)), "<=", "1562.8")
check("T7.13 K=2: 34+28e^4 > 1562.74", 34 + 28 * exp(I(4)), ">", "1562.74")

# ---------------------------------------------------------------- Corollary H (gamma >= 4e20; all bounds decrease in gamma)
G = I("4e20")
check("Cor H: K gamma^{-1/2} <= 0.1 with K=2", 2 / sqrt(G), "<=", "0.1")
check("Cor H: layer area/gamma^{-1/2} = pi(4 r1 + 4 gamma^{-1/2})", pi * (4 * r1 + 4 / sqrt(G)), "<=", "8.89")
check("Cor H: layer mass (342.2+1562.8 g^{1/4})*8.89 g^{-1/2}", (I("342.2") + I("1562.8") * G ** I("0.25")) * I("8.89") / sqrt(G), "<=", "0.0983")
check("Cor H: strip area coeff 2 pi r1 * 7 sqrt12", 2 * pi * r1 * 7 * sqrt(12), "<=", "107.8")
check("Cor H: 0.331-0.0983 >= 0.232", I("0.331") - I("0.0983"), ">=", "0.232")
check("Cor H: 0.232/107.8 >= 2e-3", I("0.232") / I("107.8"), ">=", "0.002")
mup = I("0.4267") * G * (2 / sqrt(G)) - sqrt(2)
check("Cor H: mu' = 0.8534 gamma^{1/2} - sqrt2 >= 1.7e10", mup, ">=", "1.7e10")
check("Cor H: 1.2 gamma^{-1/2} >= 0.6/mu'", I("1.2") / sqrt(G) - I("0.6") / mup, ">=", 0)
check("Cor H: mu' rho+'/2 >= 0.8532", mup * (2 / sqrt(G)) / 2, ">=", "0.8532")
check("Cor H: e^{-0.8532} <= 0.4261", exp(-I("0.8532")), "<=", "0.4261")
check("Cor H: 0.4261+0.066563+2e^{-57}+e^{-320}/2 <= 0.4927", I("0.4261") + I("0.066563") + 2 * exp(-I(57)) + exp(-I(320)) / 2, "<=", "0.4927")
check("Cor H: (1-0.34723)(1-0.4927) >= 0.3311", (1 - I("0.34723")) * (1 - I("0.4927")), ">=", "0.3311")
check("Cor H: w = 12 T g^{-1/2} <= 12*10^{-4}: 10^4*w-12 (exact)", I(12) - 12, "<=", 0)

# ---------------------------------------------------------------- Corollary 7.15
check("C7.15: 320/100^{1/4}+34 <= 135.2", 320 / g ** I("0.25") + 34, "<=", "135.2")
check("C7.15: log(pi/2)+2 log135.2 <= 10.3 (paper: 10.26509)", log(pi / 2) + 2 * log(I("135.2")), "<=", "10.3")

# ---------------------------------------------------------------- Proposition 10.3 (gamma >= 100; bounds decrease in gamma)
check("P10.3: 2(2 sqrt(g/8)+pi^{-1/2})/sqrt g <= 1.53", 2 * (2 * sqrt(g / 8) + 1 / sqrt(pi)) / sqrt(g), "<=", "1.53")
check("P10.3: 2(1+sqrt(2/pi)/sqrt g) <= 2.16", 2 * (1 + sqrt(2 / pi) / sqrt(g)), "<=", "2.16")
check("P10.3: 2 mu^{1/2}(2/mu)^{1/2} = sqrt(gamma) (2 sqrt(2mu)=sqrt g)", 2 * sqrt(2 * mu) - sqrt(g), "<=", "1e-30")
C2 = 1 / (2 * sqrt(2 * pi))
check("P10.3: C2=(2 sqrt(2pi))^{-1} = 0.19947..", C2, "<=", "0.19948")
check("P10.3: 1.53 C2 <= 0.43", I("1.53") * C2, "<=", "0.43")
check("P10.3: 2.16*0.197 <= 0.43 (paper's C_F <= 0.43)", I("2.16") * I("0.197"), "<=", "0.43")
check("P10.3: C2/sqrt2 = 1/(4 sqrt pi) <= 0.14105", C2 / sqrt(2), "<=", "0.14105")
check("Sec 10.2 text: 0.19946 < C2 (the printed 0.1995 is not)", C2 - I("0.19946"), ">", 0)
check("Sec 10.2 text: printed 0.1995 > C2 (rounding slip)", I("0.1995") - C2, ">", 0)

# ---------------------------------------------------------------- Lemma 10.4
check("L10.4: (1+r1)/4 >= 0.4267", (1 + r1) / 4, ">=", "0.4267")
check("L10.4: 1/(0.4267 r1) <= 3.32", 1 / (I("0.4267") * r1), "<=", "3.32")
am = (1 + r1) / 2
check("L10.4: |H'((1+r1)/2)|/gamma = (2a-1/a)/4 >= 0.1338", (2 * am - 1 / am) / 4, ">=", "0.1338")
check("L10.4: 0.8535*0.1338 >= 0.114", I("0.8535") * I("0.1338"), ">=", "0.114")
check("L10.4: 1/8 >= 0.114 (a >= 1.87 branch)", I(1) / 8, ">=", "0.114")
check("L10.4: 1/0.114 <= 9", 1 / I("0.114"), "<=", 9)

# ---------------------------------------------------------------- Remark 7.4(b), proposed proof of the small-u lower bound
pN = I(mp.erf(1 / mp.sqrt(2)))  # P(|N|<1) at 40 digits; the 1e-30 margin covers its rounding
check("Rem 7.4(b): P(|N|<1)=erf(1/sqrt2) > 0.68", pN - I("1e-30"), ">", "0.68")
check("Rem 7.4(b): 0.68^2/2 >= 0.23", I("0.68") ** 2 / 2, ">=", "0.23")
check("Rem 7.4(b): sharp constant 1/sqrt(4 pi) = 0.2821 > 0.23", 1 / sqrt(4 * pi), ">", "0.23")
check("Rem 7.4(b): e^{H(0)}/m((0,inf)) < 4 since m((0,r1]) = e^{H(0)} r1^2/2", 1 / (r1**2 / 2), "<=", "4.0000000001")
check("Rem 7.4(d): (r1 sqrt(4 pi))^{-1} = 0.3989 ('0.40')", 1 / (r1 * sqrt(4 * pi)), "<=", "0.399")

if __name__ == "__main__":
    nfail = 0
    for ok, name, mid, rel, bound, note in results:
        flag = "ok  " if ok else "FAIL"
        nfail += (not ok)
        print(f"{flag} {name}: value {mp.nstr(mid, 9)} {rel} {bound} {note}")
    print(f"\n{len(results)} checks, {nfail} failures")

"""Numerical inequalities of the paper that are not covered by verify_constants.py (40-digit arithmetic).

Section 4: the m-independent forms of (4.1), (4.6), (4.7); the corrected inequality sqrt(0.99) > 0.994; the
           threshold on the Berry-Esseen constant in Lemma 4.4(iii).
Section 5: the explicit constant C' = 1e-4 in Corollary 5.1 for all K >= 2, and the threshold log2 K > 1.9e7 for
           its right-hand side to be positive.
Section 6: every constant of the stopping-time construction (Lemma 6.2, Theorem 6.3, Corollary 6.4).
Usage: python3 verify_constants_extra.py
"""
from mpmath import mp, mpf, sqrt, exp, log, e, findroot

mp.dps = 40
ok = True


def check(name, cond, *vals):
    global ok
    ok &= bool(cond)
    print(("OK  " if cond else "FAIL"), name, *[mp.nstr(v, 12) for v in vals])


C0 = mpf("0.7975")
eta = mpf(1) / 100

print("# Section 4: m-independent forms")
# (4.1): T <= (16/7) s_1^3 + 324 s_1^2 <= (23/7) s_1^3 < 4 s_1^3 = 5e8 * 2^(6m), and 5e8 <= 2^29
check("(4.1) 324 <= s_1 (s_1 >= 2000)", 324 <= 2000)
check("(4.1) 16/7 + 1 < 4", mpf(16) / 7 + 1 < 4)
check("(4.1) 4 * 500^3 = 5e8 <= 2^29", 4 * 500 ** 3 == 5 * 10 ** 8 and 5 * 10 ** 8 <= 2 ** 29, mpf(2) ** 29)
# (4.6)
check("(4.6) sqrt(0.99) > 0.994", sqrt(mpf("0.99")) > mpf("0.994"), sqrt(mpf("0.99")))
check("(4.6) [audit fix] sqrt(0.99) < 0.99499, so only > 0.994 may be claimed", sqrt(mpf("0.99")) < mpf("0.99499"))
check("(4.6) L/4 = 81 s_1^2 = 2.025e7*16^m and n_m^2 = 1e12*16^m: ratio <= 2.025e-5",
      81 * 500 ** 2 == 2025 * 10 ** 4 and mpf(2025 * 10 ** 4) / 10 ** 12 <= mpf("2.025e-5"))
check("(4.6) sqrt(1 + 1/15 + 2.025e-5) < 1.033", sqrt(1 + mpf(1) / 15 + mpf("2.025e-5")) < mpf("1.033"),
      sqrt(1 + mpf(1) / 15 + mpf("2.025e-5")))
# (4.7): sqrt L = 9000*4^m, n_k >= n_m = 1e6*4^m
check("(4.7) 9000/(0.994e6) < 0.0091", mpf(9000) / mpf("0.994e6") < mpf("0.0091"), mpf(9000) / mpf("0.994e6"))
check("(4.7) 1 + 0.0091 = 1.0091", 1 + mpf("0.0091") == mpf("1.0091"))
# Lemma 4.3, Step 1: sqrt L >= 36000 and x = 2/sqrt L <= 1/2
check("Lemma 4.3 sqrt L = 9000*4^m >= 36000", 9000 * 4 >= 36000)
# Lemma 4.4(iii): the argument needs 0.984375*(0.003084 - 2 C0/1989.9) > 1/450
c_star = findroot(lambda c: mpf("0.984375") * (mpf("0.003084") - 2 * c / mpf("1989.9")) - mpf(1) / 450, mpf("0.8"))
check("Lemma 4.4(iii) works for C0 < c*, c* > 0.822 > 0.7975", c_star > mpf("0.822") and c_star > C0, c_star)
check("Lemma 4.4(iii) would fail with C0 = 1 (so 'any C0 <= 1' is not claimed)",
      mpf("0.984375") * (mpf("0.003084") - 2 / mpf("1989.9")) < mpf(1) / 450)
check("Lemma 4.4(ii) eps + eta = 0.11, 0.91 - 0.11 = 0.8", mpf("0.1") + eta == mpf("0.11"))
check("Lemma 4.4(iii) 0.91 + 0.99 = 1.9 and eps*n_{k+1} = 0.025 n_k", mpf("0.1") / 4 == mpf("0.025"))

print("# Corollary 5.1: C(K) >= 6.1e-6 ln ln K - 1e-4 for all K >= 2")
check("main regime: 7.5e-5*((lnlnK - 1.5794)/12.22 - 1) >= 6.1e-6 lnlnK - 1e-4 (coefficients)",
      mpf("7.5e-5") / mpf("12.22") >= mpf("6.1e-6") and mpf("7.5e-5") * (2 / mpf("12.22") + 1) <= mpf("1e-4"))
check("ln 7 + ln ln 2 <= 1.58", log(7) + log(log(2)) <= mpf("1.58"), log(7) + log(log(2)))
check("min_{m>1} sqrt(m)/ln m = e/2 (at m = e^2); (e/2) ln 450 >= ln 2", e / 2 * log(450) >= log(2), e / 2 * log(450))
# small-K regimes: log2 K < 245, or m < 450^2 (then K < 2^(6*450^2 + 29))
check("log2 K < 245: 6.1e-6 ln(245 ln 2) < 1e-4", mpf("6.1e-6") * log(245 * log(2)) < mpf("1e-4"),
      mpf("6.1e-6") * log(245 * log(2)))
check("m < 450^2: 6.1e-6 ln((6*450^2 + 29) ln 2) < 1e-4",
      mpf("6.1e-6") * log((6 * 450 ** 2 + 29) * log(2)) < mpf("1e-4"), mpf("6.1e-6") * log((6 * 450 ** 2 + 29) * log(2)))
check("m >= log2(K)/7 when log2 K >= 245: (x-35)/6 >= x/7 at x = 245", (245 - 35) / mpf(6) >= mpf(245) / 7)
y0 = mpf("1e-4") / mpf("6.1e-6")
check("Theorem C(iii): 6.1e-6 y - 1e-4 > 0 only for y = ln ln K > 1e-4/6.1e-6 = 16.39..., and there it is below "
      "(3/344) y - 0.03 (the difference has positive slope 3/344 - 6.1e-6 and is positive at y0)",
      mpf(3) / 344 - mpf("6.1e-6") > 0
      and (mpf(3) / 344 * y0 - mpf("0.03")) - (mpf("6.1e-6") * y0 - mpf("1e-4")) > 0,
      y0, mpf(3) / 344 * y0 - mpf("0.03"))
thr = exp(mpf("1e-4") / mpf("6.1e-6")) / log(2)
check("remark after Cor 5.1: 6.1e-6 ln ln K - 1e-4 > 0 iff log2 K > exp(1e-4/6.1e-6)/ln 2, which is > 1.9e7",
      thr > mpf("1.9e7") and mpf("6.1e-6") * log(mpf("1.9e7") * log(2)) - mpf("1e-4") < 0, thr)

print("# Section 6: stopping-time construction")
check("W_k/W_{k-1} = 8(3k+1)/(3k-2) > 8 (k = 2..10^4)", all(8 * mpf(3 * k + 1) / (3 * k - 2) > 8 for k in range(2, 10 ** 4)))
check("sum_{q<=k} W_q <= (8/7) W_k: 1/(1 - 1/8) = 8/7", 1 / (1 - mpf(1) / 8) == mpf(8) / 7)
check("Lemma 6.2: (3/2)r 2^r - r = r + r(3*2^(r-1) - 2) (r = 4..60)",
      all(r + r * (3 * 2 ** (r - 1) - 2) == 3 * r * 2 ** r // 2 - r for r in range(4, 61)))
check("Lemma 6.2: e^-1 - e^(-3/2 + 2/16) > 0.115 > 1/10", exp(-1) - exp(-mpf(3) / 2 + mpf(2) / 16) > mpf("0.115"),
      exp(-1) - exp(-mpf(11) / 8))
check("Lemma 6.2: (8/7)/8 = 1/7, Markov 2/7, 5/7 >= 1/2", (mpf(8) / 7) / 8 == mpf(1) / 7 and mpf(5) / 7 >= mpf(1) / 2)
check("Lemma 6.2: 1/2 * 1/10 * 1/2 = 1/40", mpf(1) / 2 * mpf(1) / 10 * mpf(1) / 2 == mpf(1) / 40)
check("Thm 6.3: P(tau > N - 2W_n) <= (8/7)/10 = 8/70 < 0.115", mpf(8) / 70 < mpf("0.115"), mpf(8) / 70)
check("Thm 6.3: (16/15)*80 <= 86", mpf(16) / 15 * 80 <= 86, mpf(16) / 15 * 80)
check("Thm 6.3: e^-3 < 0.05", exp(-3) < mpf("0.05"), exp(-3))
check("Thm 6.3: 1 - 0.115 - 0.05 > 3/4", 1 - mpf("0.115") - mpf("0.05") > mpf(3) / 4)
check("Cor 6.4: 25(3K+1) <= 2^(K+5) for K = 3..2000", all(25 * (3 * K + 1) <= 2 ** (K + 5) for K in range(3, 2001)))
check("Cor 6.4: 24(3K+1)8^K + 1 <= 25(3K+1)8^K (K = 1..2000)",
      all(24 * (3 * K + 1) * 8 ** K + 1 <= 25 * (3 * K + 1) * 8 ** K for K in range(1, 2001)))
check("Cor 6.4: 4*4 + 5 <= 21", 4 * 4 + 5 <= 21)
check("Cor 6.4: (3/344)(ln ln 2 + ln 21) <= 0.0234", mpf(3) / 344 * (log(log(2)) + log(21)) <= mpf("0.0234"),
      mpf(3) / 344 * (log(log(2)) + log(21)))
check("Cor 6.4: (3/344) ln(21 ln 2) < 0.0234 <= 0.03", mpf(3) / 344 * log(21 * log(2)) < mpf("0.0234"),
      mpf(3) / 344 * log(21 * log(2)))
print("ALL OK" if ok else "SOME CHECK FAILED")

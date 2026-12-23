# Curated by Paata Ivanisvili
# Audit A5: the numerical inequalities of constructor_A_part5.md, Lemma 5.1, Lemma 5.2 and Section 6 (exact or in logarithms).
# Evidence for the constants only; the monotonicity in d is discussed in the report.
from mpmath import mp, mpf, log, exp, sqrt, floor
mp.dps = 400                                        # d is as large as e^700

ok = True


def check(name, cond):
    global ok
    if not cond:
        ok = False
        print("FAILS:", name)


# Lemma 5.1 and 5.2 for d with log d >= 200 (for smaller d the interval 1/(2d) <= p <= log d/(400 d) is empty)
for L in (200, 201, 210, 250, 300, 400, 700):
    d = floor(exp(mpf(L))) + 1
    lo, hi = 1 / (2 * d), log(d) / (400 * d)
    check("interval not empty", lo <= hi)
    for t in (0, mpf(1) / 3, mpf(1) / 2, 1):
        p = lo + (hi - lo) * t
        m = floor(1 / (16 * p))
        check("2 d^(3/4) <= m <= d/8", 2 * d ** mpf("0.75") <= m <= d / 8)
        check("m + 1 <= d", m + 1 <= d)
        check("mean of X <= m/16", m * (m - 1) * p <= m / 16)
        check("|W| <= 41 d", 20 * (2 * d + 1) <= 41 * d)
        check("(1-p)^(41d) >= e^(-82dp)", 41 * d * log(1 - p) >= -82 * d * p)
        check("e^(-82dp) >= d^(-1/4)", -82 * d * p >= -log(d) / 4)
        # log of the two terms of the bound against log(exp(-d^(1/2)))
        check("e^(-m/11) <= exp(-d^(1/2))", m / 11 >= sqrt(d))
        check("exp(-d^(-1/4) m/2) <= exp(-d^(1/2))", d ** mpf("-0.25") * m / 2 >= sqrt(d))
    check("(2d)^20 * 2 exp(-d^(1/2)) <= 1/2", 20 * log(2 * d) + log(mpf(4)) <= sqrt(d))
check("(e/4)^(1/4) <= e^(-1/11)", (1 - log(mpf(4))) / 4 <= -mpf(1) / 11)

# the conditions "d large" alone (without the condition that the interval is not empty)
def cond(d):
    d = mpf(d)
    return 25 * d ** mpf("0.25") >= 2 * log(d) + 1 and 2 * d ** mpf("0.75") / 11 >= sqrt(d) and 20 * log(2 * d) + log(mpf(4)) <= sqrt(d) and d >= 20


lo, hi = 1000, 10 ** 6
while hi - lo > 1:
    mid = (lo + hi) // 2
    if cond(mid):
        hi = mid
    else:
        lo = mid
print("all conditions 'd large' hold from about d =", hi, "on; the interval for p is empty for log d < 200")

# Lemma 5.2: 19 J + 20 >= 4M - 9 gives J >= M/5 for M >= 150
check("J >= M/5", all(mpf(4 * M - 29) / 19 >= mpf(M) / 5 for M in range(150, 5000)))
# Section 6: shares of the boxes in V_M
check("6.3: 1/20 < 1/16 and 24/400 < 1/16", mpf(1) / 20 < mpf(1) / 16 and mpf(24) / 400 < mpf(1) / 16)
check("6.3: 1 - 1/8 - 1/16 - 1/16 = 3/4 and (3/4)/17^d > 1/(2*17^d)", 1 - mpf(1) / 8 - mpf(2) / 16 == mpf(3) / 4)
print("all inequalities hold:", ok)

# Report A5, Section 4: explicit p_1(d) = 1 - 80^(-25)/(2d+1). With t = ((2d+1)(1-p))^(1/25) = 1/80 the bound is t^25 + sum_{l>=4} l^2 8^l t^(l-1).
t = mpf(1) / 80
S = t ** 25 + sum(mpf(l) ** 2 * mpf(8) ** l * t ** (l - 1) for l in range(4, 400))
print("Section 4 of the report: probability that no path of full sites exists <=", mp.nstr(S, 5))
check("bound < 1/2", S < mpf(1) / 2)
# comparison with q_0(d) of saw-maximal-paths-4, Lemma 6.1 (D_1 >= 4): log q_0 <= -17^d (d + 2 + d log 3) < log(80^(-25)/(2d+1)) for d = 2,...,60
check("q_0(d) < 1 - p_1(d)", all(-mpf(17) ** e * (e + 2 + e * log(mpf(3))) < -25 * log(mpf(80)) - log(mpf(2 * e + 1)) for e in range(2, 61)))
print("all checks, with the report's Section 4:", ok)

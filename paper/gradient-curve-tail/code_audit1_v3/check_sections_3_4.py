"""Curated by Paata Ivanisvili

Paper audit 1 of version 3 of gradient-curve-tail: recomputation of the numerical
constants of Sections 3 and 4 of main.tex (md5 d6537d533ce24d67ba5a1feead8220f8).
code/check_spiral.py covers Section 5 only.  Needs mpmath.  Running time: seconds.
"""
import random
from mpmath import mp, mpf, mpc, sqrt, log, exp, pi, e, nsum, inf, factorial, floor

mp.dps = 40
random.seed(3)
failed = 0


def check(name, ok, value=""):
    global failed
    failed += not ok
    print(f"{'ok  ' if ok else 'FAIL'} {name}  {value}")


s = lambda x: mp.nstr(x, 8)

print("Section 3")
c0 = 6 / pi**2
A = nsum(lambda i: (1 + i) ** 4 * exp(-2 * i), [0, inf]) / (2 * c0**2)
check("Lemma 3.3: sum (1+i)^4 e^{-2i}/(2 c_0^2) <= 8", A <= 8, s(A))
check("Lemma 3.3: sum x_i^{1/2} = 1", abs(c0 * mp.zeta(2) - 1) < mpf(10) ** -30)
B = 16 * exp(8) + exp(4)
check("Prop 1.6: 16 e^8 + e^4 < 5e4", B < 50000, s(B))
m = min(50000 * mpf(R) ** 3 * exp(-4 * mpf(R)) for R in [1 + mpf(i) / 1000 for i in range(1001)])
check("Prop 1.6: right side > 1 on [1,2]", m > 1, "min " + s(m))
worst = mpf(0)
for R in [2 + mpf(i) / 50 for i in range(500)] + [mpf(12) * mpf("1.3") ** i for i in range(16)]:
    r, M = R - 1, log(R)
    tot, k = mpf(0), 0
    while True:
        u = M + k
        t = exp(-2 * (u - r) ** 2 / u)
        tot += t
        if u > 2 * r and t < mpf(10) ** -20:
            break
        k += 1
    worst = max(worst, tot / (2 * R))
check("Prop 1.6: sum over k <= 2R", worst <= 1, "max ratio " + s(worst))

print("Section 4.1-4.6")
check("1/sqrt(32) < 1/5", 1 / sqrt(32) < mpf(1) / 5)
check("sum (1+j)^{-2}/4 < 3/4", mp.zeta(2) / 4 < mpf(3) / 4)
check("2^{3 log R} >= R^2", 3 * log(2) > 2, s(3 * log(2)))
check("Lemma 4.1: 1 + (5/4) sqrt(10) <= 5 and 5 sqrt(10) <= 16", 1 + mpf(5) / 4 * sqrt(10) <= 5 and 5 * sqrt(10) <= 16, s(5 * sqrt(10)))
check("Lemma 4.2: 2^{-100 log R} <= R^{-69}", 100 * log(2) >= 69, s(100 * log(2)))
check("Vitali: 5/16 < 1/3", mpf(5) / 16 < mpf(1) / 3)
check("Section 4.6: 1 - 1/32 - 1/100 >= 1/2", 1 - mpf(1) / 32 - mpf(1) / 100 >= mpf(1) / 2)
check("Lemma 4.6: 1/10 - 1/100 >= 1/12", mpf(9) / 100 >= mpf(1) / 12)
check("Lemma 4.6: 1 + 1.01*24 <= 26, 2*26*24*16 <= 2e4 < (3/4)*3e4", 1 + mpf("1.01") * 24 <= 26 and 2 * 26 * 24 * 16 <= 20000 < 22500, 2 * 26 * 24 * 16)
check("Lemma 4.6: log(11/9) <= 1/2", log(mpf(11) / 9) <= mpf(1) / 2, s(log(mpf(11) / 9)))

print("Section 4.7")
lo, hi, kap, tiny = 1 + mpf(9) / 11, 1 + mpf(11) / 9, mpf(1) / 200, mpf(10) ** -12
check("(Hessian) d_yy U_q in [-2.3,-1.75], |d_xy U_q| <= 0.03, norm <= 2.3",
      -hi - kap * hi - tiny >= mpf("-2.3") and -lo + kap * hi + tiny <= mpf("-1.75") and kap * hi + tiny <= mpf("0.03") and hi * (1 + kap) + tiny <= mpf("2.3"),
      f"[{s(-hi*(1+kap))}, {s(-lo+kap*hi)}], {s(kap*hi)}")
check("|g'| <= 0.02, 1.75/2 >= 0.87", mpf("0.03") / mpf("1.75") <= mpf("0.02") and mpf("1.75") / 2 >= mpf("0.87"), s(mpf("0.03") / mpf("1.75")))
check("0.68 <= |dx'/dx| <= 1.01", (1 - mpf("0.02")) / sqrt(2) >= mpf("0.68") and sqrt(1 + mpf("0.02") ** 2) <= mpf("1.01"), s((1 - mpf("0.02")) / sqrt(2)))
check("trough length (2 pi/3)/1.01 >= 2", 2 * pi / 3 / mpf("1.01") >= 2, s(2 * pi / 3 / mpf("1.01")))
check("e/10^4 <= e^{-8}, e^{2 omega r} = R^{1/50} with 1/50 < 1/40", e / 10**4 <= exp(-8))
check("exponents: eps^2 R^{1/20}/eps <= R^{-1/5+1/20}, eps R^{1/40} <= R^{-1/5+1/40}", -mpf(1) / 5 + mpf(1) / 20 < 0 and -mpf(1) / 5 + mpf(1) / 40 < 0)
bad = 0
for _ in range(20000):
    # phase omega x' moves monotonically with speed in [0.68,1.01]*omega; worst speed 0.68
    length = random.uniform(1, 400)
    start = random.uniform(0, 2 * 3.141592653589793)
    P = 2 * 3.141592653589793
    end = start + 0.68 * length
    # complete components of {cos <= -1/2} = [2 pi/3, 4 pi/3] + 2 pi Z inside (start, end)
    n0 = -2
    cnt = sum(1 for n in range(n0, int(end / P) + 2) if P / 3 + n * P > start and 2 * P / 3 + n * P < end)
    bad += cnt < length / 10 - 4
check("number of complete troughs >= omega|I|/10 - 4 (20000 random cases)", bad == 0)

print("Section 4.9")
check("covariance exponent 1/576 + 1/12 - 1/2 <= -1/4", mpf(1) / 576 + mpf(1) / 12 - mpf(1) / 2 <= -mpf(1) / 4, s(mpf(1) / 576 + mpf(1) / 12 - mpf(1) / 2))
mp.dps = 60
worst = mpf("-inf")
for k in (1, 2, 3, 5, 9):
    for kk in (1, 2, 4, 9):
        d = 12 * (sqrt(k) + sqrt(kk)) * mp.expjpi(mpf(random.random()))
        for l in range(k):
            for ll in range(kk):
                c = sum((-mp.conj(d)) ** (l - q) / factorial(l - q) * d ** (ll - q) / factorial(ll - q) / factorial(q) for q in range(min(l, ll) + 1))
                c = abs(c) * sqrt(factorial(l) * factorial(ll)) * exp(-abs(d) ** 2 / 2)
                worst = max(worst, log(c) + abs(d) ** 2 / 4)
mp.dps = 40
check("Lemma 4.10: exact covariances <= e^{-|d|^2/4} at the minimal distance", worst <= 0, "max log ratio " + s(worst))
check("log 15 < 2.71", log(15) < mpf("2.71"), s(log(15)))
m = min(log(abs((1 - S * mp.conj(T)) / (S - T))) for S in [mpf(i) / 240 * mp.expjpi(mpf(a) / 12) for i in (0, 5, 10, 15, 20) for a in range(24)] for T in [mpf(1) / 6 + mpf(i) / 60 for i in range(21)])
check("Green function >= 0.57 for |zeta| <= rho/2, rho <= |w'| <= 3 rho", m > mpf("0.57") and log((1 + mpf(1) / 24) / (mpf(7) / 12)) > mpf("0.57"), "min on grid " + s(m))
check("0.57/2.71 >= 1/5", mpf("0.57") / mpf("2.71") >= mpf(1) / 5, s(mpf("0.57") / mpf("2.71")))
check("(4.32): 1/5 - 19/400 > 1/10", mpf(1) / 5 - mpf(19) / 400 > mpf(1) / 10, s(mpf(1) / 5 - mpf(19) / 400))
check("e^2/2 + 1 < 67 and 9 e^2 < 67", e**2 / 2 + 1 < 67 and 9 * e**2 < 67, s(9 * e**2))
check("Blaschke factor 6e/(9e^2-1) < 1/e", 6 * e / (9 * e**2 - 1) < 1 / e, s(6 * e / (9 * e**2 - 1)))
m = min(mpf(2) ** j / (1 + j) ** 4 for j in range(200))
check("Section 4.10: min_j 2^j (1+j)^{-4} > 0", m > 0, s(m))

print("failed:", failed)

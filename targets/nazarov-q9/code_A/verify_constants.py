"""Check every numerical inequality used in constructor_A.md §3-§4 (high-precision floats).

Usage: python3 verify_constants.py
"""
from mpmath import mp, mpf, sqrt, exp, log, pi, binomial, floor

mp.dps = 40
phi = lambda x: exp(-x * x / 2) / sqrt(2 * pi)
ok = True


def check(name, cond, *vals):
    global ok
    ok &= bool(cond)
    print(("OK  " if cond else "FAIL"), name, *[mp.nstr(v, 10) for v in vals])


C0 = mpf("0.7975")
eta, eps = mpf(1) / 100, mpf(1) / 10

for m in [1, 2, 3, 10, 50]:
    s = [1000 * 2 ** (2 * m - k) for k in range(1, m + 1)]
    n = [x * x for x in s]
    L = (18 * s[0]) ** 2
    T = sum(2 * x ** 3 for x in s) + L
    check(f"m={m} (3.0) T+1 <= 2^(6m+29)", T + 1 <= 2 ** (6 * m + 29))
    check(f"m={m} 100 | n_k, L even", all(x % 100 == 0 for x in n) and L % 2 == 0)
    for k in range(m):
        tail = sum(mpf(n[kk]) ** 2 for kk in range(k + 1, m))
        Vlo = n[k] * (n[k] - eta * n[k]) + tail          # V'_j at i = eta n_k (smallest)
        Vhi = mpf(n[k]) ** 2 + tail + mpf(L) / 4           # V_j at i = 0 (largest)
        check(f"m={m} k={k+1} (3.4) sqrt V' >= 0.994 n_k", sqrt(Vlo) >= mpf("0.994") * n[k])
        check(f"m={m} k={k+1} (3.4) sqrt V <= 1.033 n_k", sqrt(Vhi) <= mpf("1.033") * n[k], sqrt(Vhi) / n[k])
        check(f"m={m} k={k+1} (3.5) sqrt L / sqrt V' < 0.0091", sqrt(L) / sqrt(Vlo) < mpf("0.0091"))
        check(f"m={m} k={k+1} 0.91 n_k <= sqrt(V_j)", mpf("0.91") * n[k] <= sqrt(Vlo))
        check(f"m={m} k={k+1} u_k <= sqrt(L)/9", 2 * s[k] <= sqrt(L) / 9)
    check(f"m={m} s_m >= 2000", s[-1] >= 2000)

# Lemma 3.1 Step 1
check("binomial: e^{-1-2/36000}/sqrt2 >= 0.26", exp(-1 - mpf(2) / 36000) / sqrt(2) >= mpf("0.26"))
# exact binomial local bound at a moderate even L (sanity; the proof is for all even L with sqrt L >= 50.4)
for Lt in [2500, 10000, 40000]:
    nn = Lt // 2
    worst = min(binomial(Lt, v) / mpf(2) ** Lt for v in range(int(nn - sqrt(Lt) / 2), int(nn + sqrt(Lt) / 2) + 1)
                if abs(v - nn) <= sqrt(Lt) / 2)
    check(f"binomial exact L={Lt}: min Pr*sqrtL >= 0.25", worst * sqrt(Lt) >= mpf("0.25"), worst * sqrt(Lt))
# Lemma 3.1 Step 3
check("phi(1.0091) >= 0.2397", phi(mpf("1.0091")) >= mpf("0.2397"), phi(mpf("1.0091")))
check("0.7975/9 <= 0.0887", C0 / 9 <= mpf("0.0887"))
check("(0.2397-0.0887)/4 >= 0.0377", (mpf("0.2397") - mpf("0.0887")) / 4 >= mpf("0.0377"))
check("0.0377 >= 1/32", mpf("0.0377") >= mpf(1) / 32)
check("C0<=1 suffices: (0.2397-1/9)/4 > 1/32", (mpf("0.2397") - mpf(1) / 9) / 4 > mpf(1) / 32)
# Lemma 3.2
check("(i) 32*1.033 <= 33.06", 32 * mpf("1.033") <= mpf("33.06"))
check("(i) 0.01/33.06 > 3.02e-4 >= gamma", mpf("0.01") / mpf("33.06") > mpf("3.02e-4"))
check("(ii) eta/0.64 = 0.015625", eta / mpf("0.64") == mpf("0.015625"))
cen = mpf("1.9") / sqrt(mpf("0.99"))
hw = mpf("0.025") / sqrt(mpf("0.99"))
check("(iii) centre < 1.909574", cen < mpf("1.909574"), cen)
check("(iii) half-width in (0.025125, 0.025126)", mpf("0.025125") < hw < mpf("0.025126"), hw)
check("(iii) farthest < 1.9347", cen + hw < mpf("1.9347"), cen + hw)
check("(iii) phi(1.9347) >= 0.061392", phi(mpf("1.9347")) >= mpf("0.061392"), phi(mpf("1.9347")))
check("(iii) mass > 0.003084", 2 * mpf("0.025125") * mpf("0.061392") > mpf("0.003084"))
check("(iii) sqrt(0.99)*2000 >= 1989.9", sqrt(mpf("0.99")) * 2000 >= mpf("1989.9"))
check("(iii) 2*C0/1989.9 < 0.000802", 2 * C0 / mpf("1989.9") < mpf("0.000802"))
check("(iii) 0.003084-0.000802 >= 0.002282", mpf("0.003084") - mpf("0.000802") >= mpf("0.002282"))
check("(iii) 0.984375*0.002282 > 0.002246 > 1/450",
      mpf("0.984375") * mpf("0.002282") > mpf("0.002246") > mpf(1) / 450)
# exact Gaussian mass of the worst window (for information)
lo, hi = cen - hw, cen + hw
from mpmath import ncdf
print("info: exact worst Gaussian window mass", mp.nstr(ncdf(hi) - ncdf(lo), 8))
# Corollary 4.1
check("2 ln 450 <= 12.22", 2 * log(450) <= mpf("12.22"))
check("ln m >= lnlnK - (ln 7 + ln ln 2) with ln 7 + ln ln 2 <= 2", log(7) + log(log(2)) <= 2, log(7) + log(log(2)))
check("sqrt(m) ln450 / ln m >= ln 2 for m in [2, 1e12]",
      all(sqrt(mm) * log(450) / log(mm) >= log(2) for mm in [2, 3, 5, 10, 100, 10 ** 6, 10 ** 12]))
check("7.5e-5/12.22 >= 6.1e-6", mpf("7.5e-5") / mpf("12.22") >= mpf("6.1e-6"))
check("7.5e-5*2/12.22 + 7.5e-5 <= 1e-4", mpf("7.5e-5") * 2 / mpf("12.22") + mpf("7.5e-5") <= mpf("1e-4"))
print("ALL OK" if ok else "SOME CHECK FAILED")

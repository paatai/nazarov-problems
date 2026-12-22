# Curated by Paata Ivanisvili
"""Audit 1.  All remaining numerical and algebraic claims of the paper, recomputed (exact where possible, mpmath otherwise)."""
from fractions import Fraction as Fr
import itertools, math, random
from mpmath import mp, mpf, hyp1f1, findroot, pi, sqrt, log, e, quad, exp, erf, gamma

mp.dps = 40
ok = lambda name, cond: print(("ok   " if cond else "FAIL ") + name)

# ---- s_alpha
N = lambda al, x: hyp1f1(-mpf(al) / 2, mpf(1) / 2, x * x / 2)


def s(al):
    """smallest positive zero, by scanning"""
    x, h = mpf(0), mpf(1) / 200
    while N(al, x + h) > 0:
        x += h
    return findroot(lambda t: N(al, t), (x, x + h), solver="anderson", tol=1e-30)


s4, s6, s3 = s(4), s(6), s(3)
ok("s_2 = 1", abs(s(2) - 1) < 1e-25)
ok("s_4 = sqrt(3-sqrt 6) = 0.741...  (%s)" % mp.nstr(s4, 12), abs(s4 - sqrt(3 - sqrt(6))) < 1e-25 and 0.741 < s4 < 0.742)
ok("1F1 at alpha=4 is 1-2x^2+x^4/3", abs(N(4, mpf("0.37")) - (1 - 2 * mpf("0.37") ** 2 + mpf("0.37") ** 4 / 3)) < 1e-30)
x = mpf("0.37")
ok("1F1 at alpha=6 is 1-3x^2+x^4-x^6/15", abs(N(6, x) - (1 - 3 * x ** 2 + x ** 4 - x ** 6 / 15)) < 1e-30)
x = 2 / pi
ok("value at 2/pi is %s < 0, so s_6 = %s < 2/pi = %s" % (mp.nstr(1 - 3 * x ** 2 + x ** 4 - x ** 6 / 15, 6), mp.nstr(s6, 8), mp.nstr(x, 8)), s6 < x)
sigma = (sqrt(e) * quad(lambda t: exp(-t * t / 2), [0, 1]) - 1) / 2
ok("sigma = %s" % mp.nstr(sigma, 12), abs(sigma - mpf("0.2053430673212239988")) < 1e-15)
for d in (mpf("1e-3"), mpf("1e-4")):
    p = 2 - d
    print("     (1-s_{p'})/(2-p) at 2-p=%s: %s" % (mp.nstr(d, 2), mp.nstr((1 - s(p / (p - 1))) / d, 10)))

# ---- Remark 7.2
ok("s_4^{6/5} = %s < 0.70;  (2/pi)^{2/5} = %s > 0.83" % (mp.nstr(s4 ** mpf("1.2"), 6), mp.nstr((2 / pi) ** mpf("0.4"), 6)),
   s4 ** mpf("1.2") < mpf("0.70") and (2 / pi) ** mpf("0.4") > mpf("0.83"))
bad = 0
for k in range(1, 400):
    p = 1 + mpf(k) / 1200
    pp = p / (p - 1)
    if pp > 60:
        continue
    b = (2 / pi) ** (4 - 3 * p)
    if not (b > (2 / pi) ** p and b > s(pp) ** p):
        bad += 1
ok("Remark 7.2: (2/pi)^{4-3p} > max((2/pi)^p, s_{p'}^p) on a grid of (1,4/3]", bad == 0)

# ---- Hermite constants of Section 6.2
ok("H_2'(1)^{1-3/2} = 2^{-1/2};  H_3'(sqrt 3)^{1-4/3} = 6^{-1/3}", abs(mpf(2) ** (1 - mpf(3) / 2) - 1 / sqrt(2)) < 1e-30 and abs((3 * mpf(3) - 3) ** (1 - mpf(4) / 3) - mpf(6) ** (-mpf(1) / 3)) < 1e-30)

# ---- Section 8 constants
dmax = mpf("1e-3")
Cst = 2 + pi / 2
ok("1.9991/0.9991 = %s < 2.001" % mp.nstr(mpf("1.9991") / mpf("0.9991"), 10), mpf("1.9991") / mpf("0.9991") < mpf("2.001"))
ok("(1+d/2)(1+d)^2 <= 1+4d on (0,1/4]", all((1 + d / 2) * (1 + d) ** 2 <= 1 + 4 * d for d in [mpf(k) / 4000 for k in range(1, 1001)]))
ok("(1+d/2)(1-3.4d) >= 1-4d on (0,1/4]", all((1 + d / 2) * (1 - mpf("3.4") * d) >= 1 - 4 * d for d in [mpf(k) / 4000 for k in range(1, 1001)]))
ok("-1-log 2 > -1.7", -1 - log(2) > mpf("-1.7"))
ok("4(1+9 sqrt 2) = %s <= 55" % mp.nstr(4 * (1 + 9 * sqrt(2)), 8), 4 * (1 + 9 * sqrt(2)) <= 55)
ok("(2+9 sqrt 2)/4 = %s <= 3.69" % mp.nstr((2 + 9 * sqrt(2)) / 4, 8), (2 + 9 * sqrt(2)) / 4 <= mpf("3.69"))
ok("256/225 = %s <= 1.14" % mp.nstr(mpf(256) / 225, 8), mpf(256) / 225 <= mpf("1.14"))
ok("3/4*2.001^2*3.69 = %s < 11.1" % mp.nstr(mpf(3) / 4 * mpf("2.001") ** 2 * mpf("3.69"), 8), mpf(3) / 4 * mpf("2.001") ** 2 * mpf("3.69") < mpf("11.1"))
ok("1/55 - 0.0123 = %s > 0 and 1/55 > 0.0181" % mp.nstr(mpf(1) / 55 - mpf("0.0123"), 6), mpf(1) / 55 > mpf("0.0181"))
br = lambda d: (1 - 4 * d) * d ** d - mpf(1) / 3 - (1 + 4 * d) * Cst ** d / 2
ok("second bracket at 1e-3: %s > 0.15; d^d = %s > 0.9931; C_*^d = %s < 1.0013" % (mp.nstr(br(dmax), 8), mp.nstr(dmax ** dmax, 8), mp.nstr(Cst ** dmax, 8)),
   br(dmax) > mpf("0.15") and dmax ** dmax > mpf("0.9931") and Cst ** dmax < mpf("1.0013"))
ok("printed lower bound 0.996*0.9931-0.3334-0.5*1.004*1.0013 = %s > 0.15" % mp.nstr(mpf("0.996") * mpf("0.9931") - mpf("0.3334") - mpf("0.502") * mpf("1.0013"), 8),
   mpf("0.996") * mpf("0.9931") - mpf("0.3334") - mpf("0.502") * mpf("1.0013") > mpf("0.15"))
ok("C_*^d/2 <= 1 for d<=1e-3 (case s=0)", Cst ** dmax / 2 <= 1)

# ---- Section 9.1, exact
F = Fr
g = {(1, 1): F(19, 20), (-1, -1): F(19, 20), (1, -1): F(1), (-1, 1): F(-1)}
pts = list(g)
hat = {S: sum(g[x] * math.prod(x[i] for i in S) for x in pts) / 4 for S in ((), (0,), (1,), (0, 1))}
ok("9.1 coefficients 19/40, 1/2, -1/2, 19/40", hat == {(): F(19, 40), (0,): F(1, 2), (1,): F(-1, 2), (0, 1): F(19, 40)})
val = {}
for x in pts:
    h = [sum(hat[S] * math.prod(x[i] for i in S) / len(S) for S in hat if j in S) for j in (0, 1)]
    val[x] = hat[()] ** 2 + sum(t * t for t in h)
ok("9.1 values " + str({x: str(v * 6400) for x, v in val.items()}), val == {(1, 1): F(5366, 6400), (-1, -1): F(5366, 6400), (1, -1): F(2326, 6400), (-1, 1): F(8406, 6400)})
L6, R6 = sum(v ** 3 for v in val.values()) / 4, sum(abs(v) ** 6 for v in g.values()) / 4
ok("9.1 left = %s = %.6f, right = %s = %.6f" % (L6, float(L6), R6, float(R6)), L6 == F(28611750787, 32768000000) and R6 == F(111045881, 128000000) and L6 > R6)
weak = hat[()] ** 6 + sum((v - hat[()] ** 2) ** 3 for v in val.values()) / 4
ok("9.1 left side of (1.5) with q=6: %.6f" % float(weak), abs(float(weak) - 0.4490) < 1e-4)

# ---- Section 9.2 / Proposition 1.3
ok("q/(q-1) <= 1.1122 for q >= 9.92: %.6f" % (9.92 / 8.92), F(992, 892) <= F(11122, 10000))
ok("q1=6 -> 6/5, q1=8 -> 8/7, q=4 -> 4/3", (F(6, 5), F(8, 7), F(4, 3)) == (F(6) / 5, F(8) / 7, F(4) / 3))

# ---- counts in 3.3/3.4
allv = [n for n in itertools.product(range(7), repeat=7) if 1 <= sum(n) <= 6]
ok("1715 non-zero vectors with sum <= 6; 792 with n_4 >= 1", len(allv) == 1715 and sum(1 for n in allv if n[6] >= 1) == 792)
ok("35 points (3.8)", sum(1 for a in range(1, 7) for b in range(1, 7) for c in range(7) if a + b + c <= 6) == 35)

# ---- 6.2: beta(q-4,5) integral positive etc. (7.1) scaling check
for q in (4.5, 6, 9.3):
    B = quad(lambda w: (1 - w) ** 4 * w ** (q - 5), [0, 1])
    t, c = mpf("1.7"), pi / 2
    I = quad(lambda l: (t - c * l) ** 4 * l ** (q - 5), [0, t / c])
    ok("(7.x) scaling q=%s" % q, abs(I - c ** (-(q - 4)) * t ** q * B) < 1e-10)

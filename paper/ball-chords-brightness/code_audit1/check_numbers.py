# Curated by Paata Ivanisvili
"""Paper audit 1: all numerical statements in Sections 3, 5, 6 and 7 of main.tex, in interval arithmetic
(mpmath iv, 40 digits). Independent of the scripts in code/. Every line prints "ok" or "FAILS"."""
from fractions import Fraction as Fr
from math import comb, factorial
import mpmath as mp
from mpmath import iv, mpf
iv.dps = 40; mp.mp.dps = 40
I = lambda s: iv.mpf(str(s))
lo = lambda v: v.a; hi = lambda v: v.b
allok = True
def ok(name, cond, *v):
    global allok; allok &= bool(cond)
    print("ok   " if cond else "FAILS", name, *[mp.nstr(mpf(w.mid) if hasattr(w, "mid") else w, 9) for w in v])
L2 = iv.log(I(2)); PI = iv.pi
g = {2: 2 * L2, 3: I(3) / 2, 4: I(2) / 3 * (1 + 2 * L2), 5: I(5) / 3}

print("== gamma_n: numerical integration")
for n in g:
    V = lambda t: mp.quad(lambda s: mp.sin(s) ** (n - 1), [0, t])
    num = n * mp.quad(lambda t: V(t) / mp.sin(t) ** (n - 1) if t > 1e-12 else t / n, [0, mp.pi / 8, mp.pi / 4, mp.pi / 2])
    ok("gamma_%d" % n, abs(num - mpf(g[n].mid)) < 1e-15, num)
for n in (2, 3, 4):
    ok("gamma_n <= (2 log 2/3)(n+1), n=%d" % n, lo(2 * L2 / 3 * (n + 1) - g[n]) > -1e-35)

print("== Lemma 5.2")
k0 = lambda n, e: 1 / (2 * iv.exp(n * g[n] * e) - 1)
Y = lambda n, e: I(n * n * (n + 1)) / 4 * e / (1 - e) * iv.exp(I(n + 1) / 2 * e + I(n + 1) / 4 * e * e - n * g[n] * e)
et = {n: L2 / (n * g[n]) for n in g}
ok("Y_5(eta_5) = 2.20...", 2.20 < lo(Y(5, et[5])) and hi(Y(5, et[5])) < 2.21, Y(5, et[5]))
ok("Y_4(eta_4) = 1.62...", 1.62 < lo(Y(4, et[4])) and hi(Y(4, et[4])) < 1.63, Y(4, et[4]))
ok("eta_3 = 0.154...", 0.154 < lo(et[3]) and hi(et[3]) < 0.155, et[3])
a1, a2 = (1 + k0(3, I("0.2"))) ** 2, Y(3, et[3]); ok("n=3 line 1", lo(a1) >= 1.575 and lo(a2) >= 1.141 and 1.575 * 1.141 > 1.79 > 16 / 9, a1, a2)
a1, a2 = (1 + k0(3, I("0.27"))) ** 2, Y(3, I("0.2")); ok("n=3 line 2", lo(a1) >= 1.378 and lo(a2) >= 1.420 and 1.378 * 1.420 > 1.95, a1, a2)
ok("n=3 line 3", lo(Y(3, I("0.27"))) > 1.82, Y(3, I("0.27")))
ok("n=4: n gamma_n = 6.36...", 6.36 < lo(4 * g[4]) and hi(4 * g[4]) < 6.37, 4 * g[4])
h = lambda e: 1 / (e * (1 - e)) + 3 * e - mpf(16) / 3
e0 = mp.findroot(mp.diff if False else (lambda e: mp.diff(h, e)), mpf("0.41"))
ok("n=5: minimum of (log Y)' = 0.030... near 0.412; h is convex", 0.030 < h(e0) < 0.031 and abs(e0 - 0.412) < 1e-3, e0, h(e0))
s = lambda e: e / (1 - e) * (1 + k0(2, e)); Y2 = lambda e: s(e) * (1 + s(e)) * (2 + s(e)) * (3 + s(e)) * k0(2, e)
ok("n=2: k_0(1/4)=1/3, s(1/4)=4/9", abs(mpf(k0(2, I("0.25")).mid) - mpf(1) / 3) < 1e-30 and abs(mpf(s(I("0.25")).mid) - mpf(4) / 9) < 1e-30)
ok("n=2: Y(1/4)=1.80..., Y(0.35)=2.52...", 1.80 < lo(Y2(I("0.25"))) < 1.81 and 2.52 < lo(Y2(I("0.35"))) < 2.53, Y2(I("0.25")), Y2(I("0.35")))
ok("n=2: s'/s > 3.07, bracket >= 1.61, product", lo(4 - iv.log(I(16)) / 3) > 3.07 and 1 + 4 / 13 + 2 / 11 + 4 / 31 >= 1.61 and lo(I("3.07") * I("1.61") - 4 * iv.log(I(16)) / 3) > 0)
ok("n=2: (M-2)k > 0.357, sum > 3", lo(I(124) / 81 * k0(2, I("0.35"))) > 0.357 and lo(2 * iv.sqrt(I("1.80")) + I("0.357")) > 3, I(124) / 81 * k0(2, I("0.35")))

print("== Lemma 5.2, conclusion (5.2) tested directly on a grid of eta and kappa (floating point)")
G = {n: mpf(g[n].mid) for n in g}
def gam(n): return G[n] if n in G else n * mp.quad(lambda t: mp.quad(lambda s: mp.sin(s) ** (n - 1), [0, t]) / mp.sin(t) ** (n - 1) if t > 1e-10 else t / n, [0, mp.pi / 4, mp.pi / 2])
import numpy as np
for n in (2, 3, 4, 5, 6, 7, 10, 20):
    gn = float(gam(n)); worst = 9e9
    for e in np.linspace(1e-4, n / (n + 1), 1500):                      # (n+1) q >= 1
        kk = 1 / (2 * np.exp(n * gn * e) - 1); k1 = kk if n <= 5 else max(kk, 1 / n)
        s1 = e * (1 + k1) / (1 - e); M = sum((1 + s1) ** j for j in range(1, n + 1)); ka = np.linspace(k1, 1, 400)
        worst = min(worst, ((M - n) * k1 * (1 + ka) / ka + M * ka * (1 + ka) + 2 * (n + 1) / n * k1 * ka - 2 * (n + 1) / n).min())
    ok("n=%d: min of P - 2(n+1)/n over the grid" % n, worst > 0, mpf(worst))

print("== (5.7): coefficients")
table = {2: ("3 10 13 16 19", "2 5.6 7.7 7.2 5"), 3: ("6 28 45 66 91 120", "3 13.5 30.4 45.6 51.3 46.2"),
         4: ("10 60 115 196 308 456 645", "4 25.5 81 171.8 273.4 348 369"),
         5: ("15 110 245 476 840 1380 2145 3190 4576", "5 41.7 173.7 482.3 1004.7 1674.5 2325.7 2768.7 2884.1")}
for n, (l, r) in table.items():
    l, r = [int(v) for v in l.split()], r.split()
    left = lambda j: comb(n + 1, 2) if j == 2 else comb(n + j - 1, j) + n * comb(n + j - 2, j - 1)
    right = lambda j: n * (n * g[n]) ** (j - 2) / factorial(j - 2)
    c1 = all(left(j + 2) == v for j, v in enumerate(l)); c2 = all(hi(right(j + 2)) <= mpf(v) + mpf(10) ** -30 for j, v in enumerate(r))
    sharp = ["%s (exact %.4f)" % (v, float(right(j + 2).mid)) for j, v in enumerate(r) if float(v) - float(right(j + 2).mid) > 0.1]
    neg = [j for j in range(2, 80) if hi(right(j)) >= left(j)]
    ok("n=%d: left exact %s, right are upper bounds %s, negative differences %s; not the nearest upper roundings: %s" % (n, c1, c2, neg, sharp), c1 and c2 and neg == ([5, 6, 7, 8] if n == 5 else []))
F = lambda s: Fr(str(s))
G1 = lambda e: F(6.3) * e ** 3 + F(164.7) * e ** 4 + F(294.5) * e ** 5 + F(180.7) * e ** 6
G1q = lambda e: F(6.3) + 2 * F(164.7) * e + 3 * F(294.5) * e ** 2 + 4 * F(180.7) * e ** 3
e = F(0.6)
ok("n=5, eta<=0.6", G1(e) / e < 91 and (91 - F(68.3)) ** 2 < 4 * 10 * F(71.3), mpf(float(G1(e) / e)))
ok("n=5, eta>=0.6", G1(e) / e ** 2 < 151 and F(71.3) + 421 * e ** 5 + 1691 * e ** 6 > 182 and G1q(e) < 680 and 5 * 421 * e ** 4 + 6 * 1691 * e ** 5 > 1060)
ok("n=5: differences used", 110 - F(41.7) == F(68.3) and 245 - F(173.7) == F(71.3) and F(482.3) - 476 == F(6.3) and F(1004.7) - 840 == F(164.7) and F(1674.5) - 1380 == F(294.5) and F(2325.7) - 2145 == F(180.7) and 3190 - F(2768.7) >= 421 and 4576 - F(2884.1) >= 1691)

print("== Section 5.4")
beta = lambda j: iv.pi ** (I(j) / 2) / iv.mpf(mp.gamma(mpf(j) / 2 + 1))
ok("Lemma 5.3(a)", hi(1 + 2 * iv.sqrt(I(1) / 4 + 4 / PI ** 2)) < 2.62)
for n, (A, B) in {2: (9, 60), 3: (64, 380), 4: (625, 6000), 5: (7776, 100000)}.items():
    r0 = I(1) / (5 if n < 5 else 6); left = I("0.84") ** (I(n) / 2) * (2 - (5 * r0 / 2) ** n); right = 1 + beta(n - 1) / beta(n) * I(2) ** (I(n - 1) / n) * r0
    f = lambda Q: (Q - 1 - n) * iv.exp(-g[n] * (n - 1 + I(Q) / (n + 1) ** (n + 1))); d = I("0.62") if n == 2 else I(2)
    ok("n=%d: Lemma 5.3(b), f_n at the ends, larger Q, last inequality" % n, lo(left - right) > 0 and min(lo(f(A)), lo(f(B))) > hi(d) and lo(r0 ** n * (B - 1 - n) - d) > 0 and lo(I(n + 1) ** n / 2 * d - (1 + I(1) / n) ** 2) > 0, left, right, f(A), f(B), r0 ** n * (B - 1 - n))

print("== Lemma 6.1 and Section 6.2")
Th = lambda r: (2 - r) ** 2 + 4 / PI * r * (2 - r); rs = I("0.2189")
ok("(c): difference at r_* = 0.0002..., Theta(r_*) < 3.669", 0.0002 < lo(4 * (1 - (rs / 2) ** (I(2) / 3)) ** 3 - Th(rs) / 2) < 0.0003 and hi(Th(rs)) < 3.669, 4 * (1 - (rs / 2) ** (I(2) / 3)) ** 3 - Th(rs) / 2, Th(rs))
ok("(c): derivatives", hi(-4 * (1 - (rs / 2) ** (I(2) / 3)) ** 2 * (rs / 2) ** (-I(1) / 3)) < -4.9 and hi(2 - rs - 2 / PI * (2 - 2 * rs)) < 0.8)
J = lambda m: (1 - iv.exp(-(m - 1) * L2)) / (m - 1)
Lam = lambda c: 1 - 2 * J(2 * c) + J(4 * c) + c / 2 * (1 - J(4 * c))
v0 = 4 * (2 * L2 ** 2 - 4 * L2 + 2) + 2 * (2 * L2 - 1); v1 = Lam(I(2) / 3) * 9 / 4
ok("(d): 1.5258..., 0.83147..., line above the chord", 1.5258 < lo(v0) and hi(v0) < 1.5259 and 0.83147 < lo(v1) and hi(v1) < 0.83148 and hi(v1) < 0.832, v0, v1)
E = I("0.549")
ok("6.2: constants", hi(1 - 1 / iv.sqrt(I("4.9"))) < 0.549 and lo(1 / (2 * I(4) ** E - 1)) > 0.304 and hi((3 * E - 1) / (4 * E)) < 0.296)

print("== Section 6.3: table")
q = lambda Q: 1 / iv.sqrt(I(Q)); c = lambda Q: 1 - q(Q) if mpf(Q) <= 9 else I(1) / 2 + I(Q) / 54
Qs = -27 * iv.log(2 * rs) / L2
ok("Q_* = 32.17..., 27/(2 log 2) = 19.4...", 32.17 < lo(Qs) and hi(Qs) < 32.18 and 19.4 < lo(27 / (2 * L2)) < 19.5, Qs)
aQ = lambda Q: I(4) ** (-c(Q)) if mpf(Q) < 32.17 else rs
R = lambda Q: (2 - aQ(Q)) ** 3 * ((2 - 3 * q(Q)) * (1 - aQ(Q)) - q(Q) * aQ(Q) ** 2 / 4)
sec = lambda Q, m: (2 - aQ(Q)) ** 4 * (3 * m - 2 + q(Q) * aQ(Q)) / (4 * m ** 3)
ok("J(4.9, a_4.9) > 0 (needed for: R is increasing)", lo(R("4.9")) > 0, R("4.9"))
ok("(ii)", max(a * (2 - a) ** 3 * (1 + 0.452 * a) for a in np.linspace(0, 1, 100001)) < 2.0999 and lo(2 * I("4.9") * aQ("4.9") ** 2) > 2.14 and hi(q("4.9")) < 0.452 and 27 / 16 * 2.21 / 2.197 < 1.7 and hi(q("10.5")) < 0.31 and lo(2 * I("10.5") * aQ("10.5") ** 2) > 3 and lo(2 * Qs * rs ** 2) > 3)
rows = [("4.9", "7", "1", "2.1432", "1.8997", "2.7412", "2.6672"), ("7", "9", "1", "2.4952", "2.4311", "3.0443", "2.7391"), ("9", "10.5", "1", "2.8348", "2.7657", "3.2871", "2.7844"),
        ("10.5", "20", "1.3", "6.7275", "4.5581", "3.1052", "3.0757"), ("20", "28", "1.3", "7.3046", "5.8570", "3.5352", "3.3225"), ("28", "36", "1.3", "6.7743", "6.6088", "3.6488", "3.5666"),
        ("36", "45", "1.3", "7.5797", "6.8430", "3.9008", "3.6688"), ("45", None, "1.3", "9.4746", "8.8268", "4.3320", "3.6688")]
for Q0, Q1, m, tL, tR, tT, tU in rows:
    m = I(m); cand = [I(Q0) * aQ(Q0) ** 2] + ([I(Q1) * aQ(Q1) ** 2] if Q1 else [])
    if Q1 and mpf(Q0) < 32.17 < mpf(Q1): cand.append(Qs * rs ** 2)
    first = min(cand, key=lambda v: mpf(v.a)); tail = (2 - rs) ** 4 * (3 * m - 2) / (4 * m ** 3)
    second = tail if mpf(Q0) > 32.18 else (sec(Q0, m) if Q1 and mpf(Q1) < 32.17 else min(sec(Q0, m), tail, key=lambda v: mpf(v.a)))
    Lb = 2 * m ** 3 * first; Rb = R(Q1) if Q1 else (2 - rs) ** 3 * 2 * (1 - rs); T = first + second
    U = min(hi(2 + 2 * Lam(c(Q1))), hi(Th(rs))) if Q1 else hi(Th(rs))
    ok("line %s-%s" % (Q0, Q1), lo(Lb) >= mpf(tL) and hi(Rb) <= mpf(tR) and lo(T) >= mpf(tT) and U <= mpf(tU) and mpf(tL) > mpf(tR) and mpf(tT) > mpf(tU), Lb, Rb, T, U)

print("== Remark 7.1: lambda_n, and chords in R^4")
for n in (2, 3, 4, 6, 8):
    V = lambda t: mp.quad(lambda s: mp.sin(s) ** (n - 1), [0, t])
    lam = n * mp.quad(lambda t: V(t) ** 2 / mp.sin(t) ** (n - 1) if t > 1e-10 else mpf(0), [0, mp.pi / 4, mp.pi / 2]) / V(mp.pi / 2)
    ok("lambda_%d < 1" % n, lam < 1, lam)
    if n == 3: ok("chords in R^4: upper coefficient lambda_3*9 exceeds the lower one 6", lam * 9 > 6, lam * 9)
print("ALL OK" if allok else "SOME FAILED")

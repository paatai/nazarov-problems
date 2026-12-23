# Curated by Paata Ivanisvili
"""Paper audit 1, optional extension (optional.diff): Theorem 1.2 for d = 7 without the additional hypothesis, and
Theorem 1.4 for all k with lambda_{d-1} (d-k) < k+1. Interval arithmetic (mpmath iv), and grid tests in floating point."""
from math import comb, factorial
import mpmath as mp, numpy as np
from mpmath import iv, mpf
iv.dps = 40; mp.mp.dps = 30
I = lambda s: iv.mpf(str(s)); lo = lambda v: v.a; hi = lambda v: v.b
allok = True
def ok(name, cond, *v):
    global allok; allok &= bool(cond)
    print("ok   " if cond else "FAILS", name, *[mp.nstr(mpf(w.mid) if hasattr(w, "mid") else mpf(w), 9) for w in v])
L2 = iv.log(I(2)); g6 = (9 + 12 * L2) / 10; l6 = 12 * L2 / 5 - I(47) / 50
def gl(n):
    V = lambda t: mp.quad(lambda s: mp.sin(s) ** (n - 1), [0, t]); H = V(mp.pi / 2); eps = mpf(10) ** -5
    return n * mp.quad(lambda t: V(t) / mp.sin(t) ** (n - 1), [eps, mp.pi / 4, mp.pi / 2]) + eps ** 2 / 2, n * mp.quad(lambda t: V(t) ** 2 / mp.sin(t) ** (n - 1), [eps, mp.pi / 4, mp.pi / 2]) / H
g, l = gl(6); ok("gamma_6 = (9+12 log 2)/10, lambda_6 = 12 log 2/5 - 47/50", abs(g - mpf(g6.mid)) < 1e-9 and abs(l - mpf(l6.mid)) < 1e-9, g6, l6)
A = 6 * g6; L = I("4.3416"); beta = I("6.049")
ok("6 lambda_6 < 4.3416, 10.3906 < 6 gamma_6 < 10.3907, 6.049 < 6 gamma_6 - 4.3416", hi(6 * l6) < lo(L) and lo(A) > 10.3906 and hi(A) < 10.3907 and lo(A - L) > hi(beta), 6 * l6, A)

print("== Lemma 5.2 for n = 6, Case 2")
e6 = L2 / A; u = lambda e: iv.log(e / (1 - e)) - (A - I("3.5")) * e
ok("eta_6 = 0.0667..., u(eta_6) > -3.1, u(1/2) > -3.4454", 0.0667 < lo(e6) < 0.0668 and lo(u(e6)) > -3.1 and lo(u(I("0.5"))) > -3.4454, e6, u(e6), u(I("0.5")))
r = (1 + iv.sqrt(1 - 4 / (A - I("3.5")))) / 2                                  # larger critical point
ok("second critical point 0.823..., u there > -4.135", 0.823 < lo(r) < 0.824 and lo(u(r)) > -4.135, r, u(r))
ok("63 exp(-3.4454) > 2, 63 exp(-4.135+7/16) > 1.56 > (7/6)^2", lo(63 * iv.exp(I("-3.4454"))) > 2 and lo(63 * iv.exp(I("-4.135") + I(7) / 16)) > 1.56 > 49 / 36)

print("== final inequality for n = 6")
Af = mpf("10.3907")
left = lambda j: mpf(21) if j == 2 else comb(j + 5, 5) + mpf("4.3416") * comb(j + 4, 5)
right = lambda j: mpf("4.3416") * Af ** (j - 2) / factorial(j - 2)
neg = [j for j in range(2, 90) if left(j) <= right(j)]
print("     differences j=2..12:", [mp.nstr(left(j) - right(j), 7) for j in range(2, 13)])
ok("negative differences exactly for j = 5..10", neg == [5, 6, 7, 8, 9, 10])
P = [mpf("16.6"), mpf(102), mpf("134.7")]; N = [13, 553, 1585, 2864, 3676, 2937]
ok("rounded coefficients; left side increasing, right side decreasing from j = 12 on", all(left(j + 1) > left(j) for j in range(2, 89)) and all(right(j + 1) < right(j) for j in range(12, 89)) and all(left(j + 2) - right(j + 2) >= P[j] for j in range(3)) and all(right(j + 5) - left(j + 5) <= N[j] for j in range(6)))
n4 = sum(N[j] * mpf("0.4") ** (j + 2) for j in range(6)); ok("range 0<eta<=0.4: N(0.4)/0.4 < 127.3, discriminant < 0", n4 < 127.3 and (mpf("127.3") - 102) ** 2 < 4 * mpf("16.6") * mpf("134.7"), n4)
T1 = lambda e: L2 * e * (1 - e) ** 6 * iv.exp(A * e); T4 = lambda e: (1 - e) ** 6 * (1 + 6 * e - e * iv.exp(beta * e) / 2)
st = ((A - 7) + iv.sqrt((A - 7) ** 2 + 4 * A)) / (2 * A)
ok("T_1: maximum at 0.513..., value < 0.980; T_1(0.45) < 0.927; T_4(0.4) < 0.054; T_4(0.45) < 0.008", 0.513 < lo(st) < 0.514 and hi(T1(st)) < 0.980 and hi(T1(I("0.45"))) < 0.927 and hi(T4(I("0.4"))) < 0.054 and hi(T4(I("0.45"))) < 0.008, st, T1(st), T1(I("0.45")), T4(I("0.4")), T4(I("0.45")))
ok("1+6 eta - eta exp(6.049 eta)/2 is decreasing for eta >= 0.4", hi(6 - (1 + beta * I("0.4")) * iv.exp(beta * I("0.4")) / 2) < 0)
e = np.linspace(1e-3, 0.999, 200001); a6, L6 = float(A.mid), 6 * float(l6.mid)
d = ((1 - e) ** -6 - 1 - 6 * e) * np.exp(-a6 * e) - e * np.log(2 - np.exp(-L6 * e))
ok("grid test of exp(-6 gamma_6 eta)(Q-1-6 eta) > eta log(2-exp(-6 lambda_6 eta)); minimum of the difference/eta^2", (d > 0).all(), (d / e ** 2).min(), e[(d / e ** 2).argmin()])

print("== (n+1)q < 1, n = 6")
f6 = lambda Q: (Q - 7) * iv.exp(-g6 * (5 + I(Q) / 7 ** 7))
ok("f_6 at 7^6 and at 2.4*10^6", lo(f6(7 ** 6)) > 15.9 and lo(f6(2400000)) > 2.67, f6(7 ** 6), f6(2400000))
b5, b6 = 8 * iv.pi ** 2 / 15, iv.pi ** 3 / 6
lft = I("0.84") ** 3 * (2 - I("0.25") ** 6); rgt = 1 + b5 / b6 * I(2) ** (I(5) / 6) / 10
ok("Lemma 5.3(b) for n = 6: r_0 > 1/10", lo(lft - rgt) > 0, lft, rgt); ok("larger Q", mpf(2399993) / 10 ** 6 > 2)

print("== condition (5.2) for n = 6, k_1 = k_0: grid test")
w = 9e9
for x in np.linspace(1e-4, 6 / 7, 4000):
    k = 1 / (2 * np.exp(a6 * x) - 1); s = x * (1 + k) / (1 - x); M = ((1 + s) ** np.arange(1, 7)).sum(); ka = np.linspace(k, 1, 600)
    w = min(w, ((M - 6) * k * (1 + ka) / ka + M * ka * (1 + ka) + 7 / 3 * k * ka).min() - 7 / 3)
ok("minimum of P - 7/3", w > 0, w)

print("== Theorem 1.4: integers k with lambda_{d-1}(d-k) < k+1")
for n in range(2, 13):
    lam = gl(n)[1]; ks = [p for p in range(1, n + 1) if lam * (n + 1 - p) < p + 1]
    print("     d=%2d lambda=%.6f  smallest k = %d   (d-1)/2 = %.1f" % (n + 1, lam, ks[0], n / 2))
ok("lambda_5 = 35/48, so d = 6, k = 2: 4*35/48 < 3", abs(gl(5)[1] - mpf(35) / 48) < 1e-9 and 4 * 35 < 3 * 48)
print("ALL OK" if allok else "SOME FAILED")

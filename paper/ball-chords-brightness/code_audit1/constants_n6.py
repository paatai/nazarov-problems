"""Curated by Paata Ivanisvili
Numerical constants for n = 6 in Sections 3 and 5 (interval arithmetic). Every line prints the statement, "ok" or "FAILS", and the values."""
from math import comb, factorial
from mpmath import iv, mp, mpf, quad, sin, pi, nstr
iv.dps = mp.dps = 30
I = lambda s: iv.mpf(str(s)); L2 = iv.log(I(2)); g = (9 + 12 * L2) / 10; lam = 12 * L2 / 5 - I(47) / 50; A = 6 * g
def say(name, cond, *v): print("ok   " if cond else "FAILS", name, *[nstr(mpf(x.mid) if hasattr(x, "mid") else mpf(x), 9) for x in v])
V = lambda t: quad(lambda s: sin(s) ** 5, [0, t]); e0 = mpf(10) ** -5
say("gamma_6, lambda_6", abs(6 * quad(lambda t: V(t) / sin(t) ** 5, [e0, pi / 4, pi / 2]) + e0 ** 2 / 2 - mpf(g.mid)) < 1e-9 and abs(6 * quad(lambda t: V(t) ** 2 / sin(t) ** 5, [e0, pi / 4, pi / 2]) / V(pi / 2) - mpf(lam.mid)) < 1e-9, g, lam)
say("10.3906 < 6 gamma_6 < 10.3907, 6 lambda_6 < 4.3416, 6 gamma_6 - 4.3416 > 6.049", A.a > 10.3906 and A.b < 10.3907 and (6 * lam).b < 4.3416 and (A - I("4.3416")).a > 6.049, A, 6 * lam)
u = lambda e: iv.log(e / (1 - e)) - (A - I("3.5")) * e; c = [(1 + s * iv.sqrt(1 - 4 / (A - I("3.5")))) / 2 for s in (-1, 1)]; e6 = L2 / A
say("Lemma 5.2: critical points of u, eta_6, u(eta_6), u(1/2), u at the second critical point", u(e6).a > -3.4454 and u(I("0.5")).a > -3.4454 and u(c[1]).a > -4.135, c[0], c[1], e6, u(e6), u(I("0.5")), u(c[1]))
say("lower bounds of Y_6", (63 * iv.exp(I("-3.4454"))).a > 2 and (63 * iv.exp(I("-4.135") + I(7) / 16)).a > 1.56)
l = lambda j: mpf(21) if j == 2 else comb(j + 5, 5) + mpf("4.3416") * comb(j + 4, 5); r = lambda j: mpf("4.3416") * mpf("10.3907") ** (j - 2) / factorial(j - 2)
P, N = [mpf("16.6"), 102, mpf("134.7")], [13, 553, 1585, 2864, 3676, 2937]
say("Section 5.3: signs and rounded coefficients", [j for j in range(2, 90) if l(j) <= r(j)] == [5, 6, 7, 8, 9, 10] and all(l(j + 2) - r(j + 2) >= P[j] for j in range(3)) and all(r(j + 5) - l(j + 5) <= N[j] for j in range(6)))
G = sum(N[j] * mpf("0.4") ** (j + 2) for j in range(6)); say("G_3(0.4)/0.4 < 127.3, discriminant < 0", G < 127.3 and (mpf("127.3") - 102) ** 2 < 4 * P[0] * P[2], G)
T1 = lambda e: L2 * e * (1 - e) ** 6 * iv.exp(A * e); T2 = lambda e: (1 - e) ** 6 * (1 + 6 * e - e * iv.exp(I("6.049") * e) / 2); st = ((A - 7) + iv.sqrt((A - 7) ** 2 + 4 * A)) / (2 * A)
say("maximum of T_1, T_1(0.45), T_2(0.4), T_2(0.45)", T1(st).b < 0.980 and T1(I("0.45")).b < 0.927 and T2(I("0.4")).b < 0.054 and T2(I("0.45")).b < 0.008, st, T1(st), T1(I("0.45")), T2(I("0.4")), T2(I("0.45")))
f = lambda Q: (Q - 7) * iv.exp(-g * (5 + I(Q) / 7 ** 7)); left = I("0.84") ** 3 * (2 - I("0.25") ** 6); right = 1 + (8 * iv.pi ** 2 / 15) / (iv.pi ** 3 / 6) * I(2) ** (I(5) / 6) / 10
say("Section 5.4: f_6 at the ends, Lemma 5.3(b)", f(7 ** 6).a > 2 and f(2400000).a > 2 and left.a > right.b, f(7 ** 6), f(2400000), left, right)

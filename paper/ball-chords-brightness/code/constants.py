"""Curated by Paata Ivanisvili
The other numerical constants in Sections 3, 5 and 6 (30 digits, floating point). Every line prints the statement, "ok" or "FAILS", and the values."""
from mpmath import *
mp.dps = 30
L = log(2)
g = {2: 2 * L, 3: mpf(3) / 2, 4: mpf(2) / 3 * (1 + 2 * L), 5: mpf(5) / 3}                    # gamma_n
def say(name, cond, *v): print("ok   " if cond else "FAILS", name, *[nstr(x, 8) for x in v])
print("-- Section 3")
for n in g:
    num = n * quad(lambda t: quad(lambda s: sin(s) ** (n - 1), [0, t]) / sin(t) ** (n - 1), [mpf(10) ** -8, pi / 4, pi / 2])
    say("gamma_%d" % n, abs(num - g[n]) < 1e-6, g[n], num)
print("-- Lemma 5.2")
k0 = lambda n, e: 1 / (2 * exp(n * g[n] * e) - 1)
Y = lambda n, e: mpf(n) ** 2 * (n + 1) / 4 * e / (1 - e) * exp(mpf(n + 1) / 2 * e + mpf(n + 1) / 4 * e * e - n * g[n] * e)
en = {n: L / (n * g[n]) for n in g}
say("Y_5(eta_5) > 1.44", Y(5, en[5]) > 1.44, Y(5, en[5])); say("Y_4(eta_4) > 1.5625", Y(4, en[4]) > 1.5625, Y(4, en[4]))
say("n=3, eta_3 <= eta <= 0.2", (1 + k0(3, mpf('.2'))) ** 2 * Y(3, en[3]) > 1.79, (1 + k0(3, mpf('.2'))) ** 2, Y(3, en[3]))
say("n=3, 0.2 <= eta <= 0.27", (1 + k0(3, mpf('.27'))) ** 2 * Y(3, mpf('.2')) > 1.95, (1 + k0(3, mpf('.27'))) ** 2, Y(3, mpf('.2')))
say("n=3, eta >= 0.27", Y(3, mpf('.27')) > 1.82, Y(3, mpf('.27')))
h = lambda e: 1 / (e * (1 - e)) + 3 * e - mpf(16) / 3
e0 = findroot(lambda e: diff(h, e), mpf("0.41")); say("n=5, minimum of (log Y)'", h(e0) > .03, e0, h(e0))
s = lambda e: e / (1 - e) * (1 + k0(2, e)); Y2 = lambda e: s(e) * (1 + s(e)) * (2 + s(e)) * (3 + s(e)) * k0(2, e)
say("n=2, values of Y", Y2(mpf(1) / 4) > 1.8 and Y2(mpf('.35')) > 2.25, Y2(mpf(1) / 4), Y2(mpf('.35')))
br = 1 + mpf(4) / 13 + mpf(2) / 11 + mpf(4) / 31; say("n=2, Y'/Y > 0", 4 - log(16) / 3 > 3.07 and br > 1.61 and 3.07 * 1.61 > 4 * log(16) / 3, 4 - log(16) / 3, br)
say("n=2, last step", mpf(124) / 81 * k0(2, mpf('.35')) > .357 and 2 * sqrt(mpf('1.8')) + .357 > 3, mpf(124) / 81 * k0(2, mpf('.35')))
print("-- Section 5.3: coefficients of the two sides of the inequality, j = 2, 3, ...")
for n in g:
    left = [binomial(n + 1, 2)] + [binomial(n + j - 1, j) + n * binomial(n + j - 2, j - 1) for j in range(3, 60)]
    right = [n * (n * g[n]) ** (j - 2) / factorial(j - 2) for j in range(2, 60)]
    neg = [j + 2 for j in range(58) if left[j] <= right[j]]
    say("n=%d, negative differences for j in %s" % (n, neg), neg == ([5, 6, 7, 8] if n == 5 else []))
    print("      left ", [int(x) for x in left[:9]]); print("      right", [nstr(x, 6) for x in right[:9]])
G1 = lambda e: 6.3 * e ** 3 + 164.7 * e ** 4 + 294.5 * e ** 5 + 180.7 * e ** 6; G2 = lambda e: 71.3 + 421 * e ** 5 + 1691 * e ** 6; e = mpf('.6')
say("G_1(0.6)/0.6 < 91, discriminant < 0", G1(e) / e < 91 and (91 - 68.3) ** 2 < 4 * 10 * 71.3, G1(e) / e)
say("values and derivatives at 0.6", G1(e) / e ** 2 < 151 and G2(e) > 182 and diff(lambda x: G1(x) / x ** 2, e) < 680 and diff(G2, e) > 1060, G1(e) / e ** 2, G2(e), diff(lambda x: G1(x) / x ** 2, e), diff(G2, e))
print("-- Section 5.4")
beta = lambda j: pi ** (mpf(j) / 2) / gamma(mpf(j) / 2 + 1)
say("2 Gamma < 2.62 for n=2", 1 + 2 * sqrt(mpf(1) / 4 + 4 / pi ** 2) < 2.62, 1 + 2 * sqrt(mpf(1) / 4 + 4 / pi ** 2))
for n, (a, b) in {2: (9, 60), 3: (64, 380), 4: (625, 6000), 5: (7776, 10 ** 5)}.items():
    f = lambda Q: (Q - 1 - n) * exp(-g[n] * (n - 1 + mpf(Q) / (n + 1) ** (n + 1))); d = mpf('.62') if n == 2 else 2; r0 = mpf(1) / (5 if n < 5 else 6)
    left = mpf('.84') ** (mpf(n) / 2) * (2 - (5 * r0 / 2) ** n); right = 1 + beta(n - 1) / beta(n) * 2 ** (mpf(n - 1) / n) * r0
    say("n=%d: Lemma 5.3(b); f_n at the ends; larger Q; last inequality" % n, left > right and min(f(a), f(b)) > d and r0 ** n * (b - 1 - n) > d and mpf(n + 1) ** n / 2 * d > (1 + mpf(1) / n) ** 2, left, right, f(a), f(b), r0 ** n * (b - 1 - n))
print("-- Section 6")
Lam = lambda c: quad(lambda t: (1 - t ** (-2 * c)) ** 2 + c / 2 * (1 - t ** (-4 * c)), [1, 2])
v0, v1 = quad(lambda t: 4 * log(t) ** 2 + 2 * log(t), [1, 2]), Lam(mpf(2) / 3) * 9 / 4; say("Lemma 6.1(d)", v0 < 1.526 and v1 < 0.832, v0, v1)
E = mpf('.549'); say("eta < 0.549, kappa > 0.304, (3 eta-1)/(4 eta) < 0.296", 1 - 1 / sqrt(mpf('4.9')) < E and 1 / (2 * 4 ** E - 1) > .304 and (3 * E - 1) / (4 * E) < .296, 1 - 1 / sqrt(mpf('4.9')), 1 / (2 * 4 ** E - 1), (3 * E - 1) / (4 * E))
cub = lambda x: 0.474 - 2.011 * x + 1.556 * x ** 2 + 3.38 * x ** 3; x0 = findroot(lambda x: diff(cub, x), mpf('.32')); say("cubic polynomial", cub(x0) > .1 and 7.145 - 5.164 * .55 - 3.052 * .55 ** 2 > 3.38, x0, cub(x0))
m1 = max(a * (2 - a) ** 3 * (1 + .452 * a) for a in linspace(0, 1, 20001)); say("(ii)", m1 < 2.1 and mpf(27) / 16 * 2.21 / 2.197 < 1.7, m1, mpf(27) / 16 * 2.21 / 2.197)

"""Curated by Paata Ivanisvili
Paper audit 2, optional addition: Theorem 1.2 for d = 7 (n = 6) without a hypothesis on the inner ball.  All numbers used in the proof
(optional_d7.diff), the convexity statements, and two direct tests that do not use the tangent lines or the lemmas."""
import os; os.environ['OMP_NUM_THREADS'] = '1'
from mpmath import mp, mpf, iv, log, exp, quad, sin, cos, pi, diff, gamma, nstr
import numpy as np
mp.dps = 30; iv.dps = 25; L = log(2); ok = True
def say(name, cond, *v):
    global ok; ok &= bool(cond); print("ok   " if cond else "FAILS", name, *[nstr(x, 10) for x in v])
g6, l6 = 6 * L / 5 + mpf(9) / 10, 12 * L / 5 - mpf(47) / 50; c, l = 6 * g6, 6 * l6
v = lambda t: mpf(8) / 15 - cos(t) + 2 * cos(t) ** 3 / 3 - cos(t) ** 5 / 5; e0 = mpf(10) ** -6
say("gamma_6", abs(6 * quad(lambda t: v(t) / sin(t) ** 5, [e0, pi / 4, pi / 2]) - g6) < 1e-10 and abs(mpf(2) / 5 * quad(lambda y: (3 * y * y + 3 * y + 2) / y ** 3, [1, 2]) - g6) < 1e-25, g6)
say("lambda_6", abs(6 / v(pi / 2) * quad(lambda t: v(t) ** 2 / sin(t) ** 5, [e0, pi / 4, pi / 2]) - l6) < 1e-10 and abs(quad(lambda y: (2 - y) ** 3 * (3 * y * y + 3 * y + 2) ** 2 / y ** 3, [1, 2]) / 20 - l6) < 1e-25, l6)
e6 = L / c; Y = lambda e: 63 * e / (1 - e) * exp(mpf(7) / 2 * e + mpf(7) / 4 * e * e - c * e)
say("Y_6: 6 gamma_6 - 7/2 < 6.9; values at eta_6, 1/2; exponent for eta >= 1/2", c - 3.5 < 6.9 and 63 * e6 / (1 - e6) * exp(-6.9 * e6) > 2.8 and 63 * exp(-3.45) > 1.99 and log(63) - 2 - mpf('2.9') ** 2 / 7 > .94,
    c, 63 * e6 / (1 - e6) * exp(-6.9 * e6), 63 * exp(mpf('-3.45')), log(63) - 2 - mpf('2.9') ** 2 / 7, min(Y(e6 + (1 - e6) * k / 4000) for k in range(4000)))
W = lambda e: (1 - e) ** -6 - 1 - 6 * e; dW = lambda e: 6 * (1 - e) ** -7 - 6
A, B = log(W(mpf('.3')) / mpf('.09')), dW(mpf('.3')) / W(mpf('.3')) - 2 / mpf('.3'); chi = lambda e: A + B * (e - mpf('.3')) + log(1 + l * e) - log(l) - c * e
say("eta <= 0.4: log G(0.3), its derivative, chi(0), chi(0.4)", chi(0) > 1.1 and chi(mpf('.4')) > .03, A, B, chi(0), chi(mpf('.4')))
u = mpf(5) / 3; say("log W convex for eta >= 0.4", u ** 7 - 49 * u + 54 > 8 and u ** 6 > 7, u ** 7 - 49 * u + 54)
N = lambda e: log(W(e)) - log(e) - c * e - log(log(2 - exp(-l * e))); h = mpf(1) / 2; s = diff(N, h)
say("eta >= 0.4: N(1/2), N'(1/2), tangent at 6/7", N(h) > .047 and -.105 < s < 0 and N(h) + s * (mpf(6) / 7 - h) > .009, N(h), s, N(h) + s * (mpf(6) / 7 - h))
beta = lambda j: pi ** (mpf(j) / 2) / gamma(mpf(j) / 2 + 1)
say("Lemma 5.3(b), n = 6, r_0 = 1/10", mpf('.84') ** 3 * (2 - mpf(1) / 4 ** 6) > 1 + beta(5) / beta(6) * 2 ** (mpf(5) / 6) / 10, mpf('.84') ** 3 * (2 - mpf(1) / 4 ** 6), 1 + beta(5) / beta(6) * 2 ** (mpf(5) / 6) / 10)
f6 = lambda Q: (Q - 7) * exp(-g6 * (5 + mpf(Q) / 7 ** 7)); say("f_6 at 7^6 and 2.1*10^6; larger Q", f6(7 ** 6) > 2 and f6(2100000) > 2 and (2100000 - 7) / mpf(10) ** 6 > 2, f6(7 ** 6), f6(2100000), (2100000 - 7) / mpf(10) ** 6)
# direct interval check of  e^{-c eta} W(eta) > eta log(2-e^{-l eta})  on (0,6/7], after division by eta^2
ci, li = 36 * iv.log(2) / 5 + iv.mpf(27) / 5, 72 * iv.log(2) / 5 - iv.mpf(141) / 25; bad = 0; worst = mpf(9); K = 6000
for i in range(K):
    e = iv.mpf([mpf(6) / 7 * i / K, mpf(6) / 7 * (i + 1) / K]) * iv.mpf([1 - mpf(10) ** -20, 1 + mpf(10) ** -20])
    if mpf(e.b) < .3: G = sum(iv.mpf(int(mp.binomial(j + 7, 5))) * e ** j for j in range(12))                       # lower bound: truncated series
    else: G = ((1 - e) ** -6 - 1 - 6 * e) / e ** 2
    U = iv.log(2 - iv.exp(-li * iv.mpf(e.b))) / iv.mpf(e.b) if mpf(e.a) > .02 else li                                # decreasing in eta; upper bound at the left end below
    if mpf(e.a) > .02: U = iv.log(2 - iv.exp(-li * iv.mpf(e.a))) / iv.mpf(e.a)
    r = mpf((iv.exp(-ci * iv.mpf(e.b)) * iv.mpf(G.a)).a) / mpf(U.b); worst = min(worst, r); bad += r <= 1
say("interval check of the final inequality on (0,6/7]: smallest quotient, failures", bad == 0, worst, mpf(bad))
# direct test without Lemmas 5.1, 5.2: minimum of the right side of (4.1) against the upper bounds, n = 6
def Phi(a, x, n, q):
    b = 2 - a; k = a / b; t = 1 + k * k * x; AA = 2 - b * t ** (-n / 2); WW = 1 + (1 + n) / n * k * x - .5 * q * a * (1 + (n + 1) / n * x)
    return np.where(WW > 0, q ** -n * AA + b ** (n + 1) * t ** ((n + 2) / 2) / (2 * np.where(WW > 0, WW, np.nan)) ** n, np.inf)
g, lam = float(g6), float(l6); w = (np.inf,)
for Q in 1 + np.exp(np.linspace(np.log(1e-3), np.log(1e10), 700)):
    n = 6; q = Q ** (-1 / n); eta = 1 - q; big = 7 * q < 1; F = g * (eta * 6 if not big else 5 + Q / 7 ** 7) / 6; r0 = max(np.exp(-F), .1 if big else 0); up = 4. if big else 2 + eta * np.log(2 - np.exp(-6 * lam * eta))
    lo, hi, sl, sh = np.log(r0 ** n), 0., 0., 1.; best = np.inf
    for it in range(7):
        a = np.exp(np.linspace(lo, hi, 121))[:, None]; s_ = np.linspace(sl, sh, 121)[None, :]; X = np.maximum(a ** (2 / n) / r0 ** 2 - 1, 0); VV = Phi(a, s_ * X, n, q); i, j = np.unravel_index(np.argmin(VV), VV.shape); best = min(best, VV[i, j])
        da, ds = (hi - lo) / 30, (sh - sl) / 30; ac, sc = np.log(a[i, 0]), s_[0, j]; lo, hi, sl, sh = max(np.log(r0 ** n), ac - da), min(0., ac + da), max(0., sc - ds), min(1., sc + ds)
    w = min(w, ((best - up) / (up - 2), Q, best, up))
say("direct minimisation, n = 6: smallest (min Phi - upper)/(upper - 2), Q, min Phi, upper", w[0] > 0, *map(mpf, w)); print("ALL OK" if ok else "SOMETHING FAILS")

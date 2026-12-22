# Curated by Paata Ivanisvili
"""Numerical checks for the optional patch (floating point; evidence only).
(A) Theorem 1.2(2), Step 1 for n_f <= 1: with c1 = 1/(25L) the bound c1(1+a)+a*phi(a') is below e^{-(K+1)} for all admissible (a,a').
(B) Theorem 1.2(1), Step 1: ||P^(j)|| <= j! tau (96e/s)^N for interpolation polynomials on well-spaced points.
(C) the elementary inequalities used in Step 3.
(D) sublevel sets for irregular weights: the largest measure of {|f| <= t} against (n_f+1)."""
import numpy as np
from math import e, exp, factorial, log
from numpy.polynomial import polynomial as Pl

rng = np.random.default_rng(8)
phi = lambda b: np.where(b <= 1, b / 2, 1 - 1 / (2 * np.maximum(b, 1)))
worst = {0: 9., 1: 9.}
for L in (1., 1.2, 2., 5., 30., 1000.):
    c1 = 1 / (25 * L)
    a = np.linspace(1e-4, 2 / e, 6000)[:, None]; r = np.exp(np.linspace(0, log(L), 2000))[None, :] if L > 1 else np.ones((1, 1)); b = a * r
    val = c1 * (1 + a) + a * phi(b)
    ok0 = 1 / a + 1 / b >= e                       # S_A(0,2) >= e
    worst[0] = min(worst[0], L * (1 / e - np.where(ok0, val, -9).max()))
    ok1 = 1 / b >= e                               # S_A(1,2) >= e
    worst[1] = min(worst[1], (exp(-2) - np.where(ok1, val, -9).max()))
print("(A) min over L of L*(1/e - bound), K=0: %.5f; min of e^{-2} - bound, K=1: %.5f (both must be > 0)" % (worst[0], worst[1]))

mx = -9e9
for _ in range(3000):
    N = int(rng.integers(1, 13)); s = rng.uniform(.05, 1); base = np.arange(N) * s / (8 * N); room = 1 - base[-1]
    x = base + np.sort(rng.random(N)) * room * rng.random(); v = rng.choice([-1., 1.], N) if rng.random() < .5 else (-1.) ** np.arange(N)
    P = np.linalg.solve(np.vander(x - .5, N, increasing=True), v); t = np.linspace(-.5, .5, 1001); Q = P.copy()
    for j in range(N):
        mx = max(mx, (np.log(abs(Pl.polyval(t, Q)).max() + 1e-300) - log(factorial(j)) - N * log(96 * e / s)) / N); Q = Pl.polyder(Q) if len(Q) > 1 else np.zeros(1)
print("(B) max of (1/N) log(||P^(j)|| / (j! (96e/s)^N)) = %.3f (must be <= 0)" % mx)
s = np.linspace(1e-6, 1, 100001)
print("(C) min of (1-s/6)-e^{-s/4}: %.2e;  max of e^{s/4}(1-s/4): %.9f" % ((1 - s / 6 - np.exp(-s / 4)).min(), (np.exp(s / 4) * (1 - s / 4)).max()))


def bang(A, l):
    q = 0.; N = int(l)
    while N < len(A) - 1:
        q += 1 / A[N]
        if q >= e: return N
        N += 1
    return N + int(np.ceil((e - q) * A[-1])) - 1              # A is constant from here on


x = np.linspace(0, 1, 20001); out = []
for _ in range(4000):
    d = int(rng.integers(1, 9)); c = Pl.polyfromroots(rng.random(d)); f = c / abs(Pl.polyval(x, c)).max(); nr = []; g = f.copy()
    for j in range(d + 1): nr.append(abs(Pl.polyval(x, g)).max()); g = Pl.polyder(g) if len(g) > 1 else np.zeros(1)
    l = rng.choice([0, rng.uniform(0, 4)]); inc = np.diff(np.concatenate([[0], np.log(nr[1:]) - l]))
    A = np.exp(np.maximum.accumulate(inc)) if len(inc) else np.ones(1)
    A = np.concatenate([A, [A[-1] * 10 ** rng.uniform(0, 3)] * 12])     # a jump after order d
    n = bang(A, l); t = np.sort(abs(Pl.polyval(x, f)) * exp(-l))[len(x) // 3]          # |{|f| <= t}| = 1/3
    out.append(log(1 / t) / (n + 1))
print("(D) largest log(1/t)/(n_f+1), |{|f|<=t}| = 1/3, over %d functions with irregular weights: %.3f (3 log(3*96e) = %.1f)" % (len(out), max(out), 3 * log(3 * 96 * e)))

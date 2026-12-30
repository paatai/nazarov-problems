# Curated by Paata Ivanisvili
# [H, Lemmas 1.3-1.5] as they are used in T67, Section 6.3: formula (1.2) against quadrature, J >= 1+.17 sin^2 chi (ball arithmetic), and
# J-1 >= .207 sin chi for chi <= pi/2 (ball arithmetic); Lemma 1.3 at random points; the last step of Lemma 6.2 on random bodies.
import numpy as np
from flint import arb, fmpq, ctx
ctx.prec = 80
f = lambda b, a: np.maximum(abs(b), abs(a)) + abs(a) + np.sign(b) * a * np.log(np.maximum(1, np.where(a == 0, 1, abs(b) / np.where(a == 0, 1, abs(a)))))
J = lambda c: .5 * (1 + np.sin(c/2) + np.cos(c/2) + np.cos(c/2)**2 * np.arctanh(np.sin(c/2)) - np.sin(c/2)**2 * np.arctanh(np.cos(c/2)))
th = (np.arange(2000000) + .5) / 2000000 * 2 * np.pi
print('max |J(1.2) - quadrature| = %.1e' % max(abs(J(c) - f(np.cos(th - c), np.cos(th)).mean() * 2 * np.pi / 8) for c in np.linspace(.05, 3.1, 25)))
rng = np.random.default_rng(1); w = 9
for _ in range(200000):
    N = rng.integers(2, 6); a = rng.normal(size=N) * np.exp(rng.normal(size=N)); l = rng.dirichlet(np.ones(N)); a = a - (l * a).sum(); b = rng.normal() * np.exp(rng.normal()); w = min(w, (max(b, a.max()) - min(b, a.min()) - (l * f(b, a)).sum()) / (abs(a).max() + abs(b)))
print('Lemma 1.3, 2e5 random cases: min of (left-right)/size = %.2e' % w)
q = lambda x: arb(fmpq(int(round(x * 2**40)), 2**40))


def Jb(x):              # J as a function of the ball x = chi/2; artanh s = log((1+s)/k)
    s, k = x.sin(), x.cos(); return (1 + s + k + k*k*((1 + s)/k).log() - s*s*((1 + k)/s).log()) / 2


def prove(g, lo, hi, depth=0):
    b = q(lo).union(q(hi)); v = g(b)
    if v > 0: return 1
    if depth > 40: raise SystemExit('not proved near %r' % lo)
    m = (lo + hi) / 2; return prove(g, lo, m, depth + 1) + prove(g, m, hi, depth + 1)


half = float(arb.pi().mid()) / 2; e = 1e-3
n1 = prove(lambda x: (Jb(x) - 1) - arb(fmpq(17, 100)) * (2 * x).sin()**2, e, half - e)
n2 = prove(lambda x: (Jb(x) - 1) - arb(fmpq(207, 1000)) * (2 * x).sin(), e, half / 2)
print('J-1-.17 sin^2 > 0 on [.002, pi-.002] (%d balls); J-1-.207 sin > 0 on [.002, pi/2] (%d balls)  (the ends: see the report)' % (n1, n2))

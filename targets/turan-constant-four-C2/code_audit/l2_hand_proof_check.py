# Curated by Paata Ivanisvili
# Hostile audit of Theorem L2: (1) check of the hand proof of the last step given in the report;
# (2) check of the two potential theoretic bounds g_E(0) <= phi(d) and w <= 1-(2/pi)asin sqrt X against the exact values (elliptic integrals).
import numpy as np
from scipy.integrate import quad
from scipy.optimize import brentq
phi = lambda r: np.arccosh(2 / r - 1)
sig = lambda d: np.log(4) - 2 * np.log(1 + np.sqrt(1 - d))
kap = lambda d: ((4 - d) / (4 + d)) ** 2
# (1) e^phi(r) = (1+u)/(1-u), u = sqrt(1-r): phi(r) <= log(4/d) iff 1-r <= kap(d)
r = np.random.default_rng(1).random(10 ** 6) * .999 + 1e-3; d = np.random.default_rng(2).random(10 ** 6) * .25 + .75
assert np.all((phi(r) <= np.log(4 / d)) == (1 - r <= kap(d)))
rng = np.random.default_rng(3); worst_g = 0; worst = 9; fails = 0
for _ in range(20):
    N = 10 ** 6; d = .75 + .25 * rng.random(N); be = rng.random(N); h = rng.random(N)
    B = be * d; A = d - B; g = h * (1 - d); a = 1 - d - g; b = a + A; c = 1 - B
    bad = (phi(A / b) > np.log(4 / d)) & (phi(B) > np.log(4 / d))
    fails += bad.sum()
    if bad.any():
        assert np.all(g[bad] < ((1 - d[bad]) - kap(d[bad]) ** 2) / (1 - kap(d[bad])))
        worst_g = max(worst_g, g[bad].max()); worst = min(worst, (sig(d[bad]) - np.arccosh(1 + 2 * g[bad] / d[bad])).min())
        dmax = d[bad].max()
G = (.25 - kap(.75) ** 2) / (1 - kap(.75))
print("both 'discard' estimates fail in %d of 2e7 random configurations (d in [.75,1]); largest d with failure %.4f" % (fails, dmax))
print("largest gap there %.5f, bound of the hand proof %.6f; smallest sigma-gamma %.4f; bound: gamma<%.6f < sigma(3/4)=log(16/9)=%.6f" % (worst_g, G, worst, np.arccosh(1 + 2 * G / .75), sig(.75)))
# (2) exact Green function and harmonic measure at 0 for the complement of [a,b] u [c,1]
def exact(a, b, c):
    R = lambda t: np.sqrt(abs((t - a) * (t - b) * (t - c) * (t - 1)))
    sub = lambda f, p, q: quad(lambda s: f((p + q) / 2 - (q - p) / 2 * np.cos(s)) * (q - p) / 2 * np.sin(s), 0, np.pi, limit=200)[0]
    z = sub(lambda t: t / R(t), b, c) / sub(lambda t: 1 / R(t), b, c)
    gE = quad(lambda s: 2 * s * (z - (a - s * s)) / R(a - s * s) if s > 0 else 0, 0, np.sqrt(a), limit=200)[0]
    # harmonic measure of [a,b] at 0 = equilibrium mass of [1/b,1/a] for [1,1/c] u [1/b,1/a]
    p, q, u, v = 1., 1 / c, 1 / b, 1 / a
    R2 = lambda t: np.sqrt(abs((t - p) * (t - q) * (t - u) * (t - v)))
    z2 = sub(lambda t: t / R2(t), q, u) / sub(lambda t: 1 / R2(t), q, u)
    return gE, sub(lambda t: abs(t - z2) / R2(t), u, v) / np.pi, sub(lambda t: abs(t - z2) / R2(t), p, q) / np.pi
m1 = m2 = 9; mt = 0
for _ in range(1500):
    d = rng.uniform(.3, .98); B = d * rng.uniform(.03, .97); g = (1 - d) * rng.uniform(.03, .97); a = 1 - d - g; b = a + d - B; c = 1 - B
    gE, w, w2 = exact(a, b, c); X = B * a / ((1 - B) * (1 - a)); mt = max(mt, abs(w + w2 - 1))
    m1 = min(m1, phi(d) - gE); m2 = min(m2, 1 - 2 / np.pi * np.arcsin(np.sqrt(X)) - w)
print("1500 random two-interval sets: min(phi(d)-g_E(0)) = %.2e, min(bound for w - w) = %.2e, control |w1+w2-1| <= %.1e" % (m1, m2, mt))

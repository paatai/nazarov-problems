"""Curated by Paata Ivanisvili
Paper audit 2, check 2: the lower bound (4.1) against the upper bounds, without using Lemma 5.1, Lemma 5.2, (5.7), Lemma 6.2 or the table.
For every Q on a grid the right side Phi(a,x) of (4.1) is minimised over all (a,x) allowed by (4.2) and by the lower bound of r_0 (floating point,
grid and local refinement).  The text is confirmed if min Phi > upper bound of 2 rho for every Q > 1.  Also: Lemma 5.1 at random points."""
import os
os.environ['OMP_NUM_THREADS'] = '1'
import functools, numpy as np
L2 = np.log(2); G = {2: 2 * L2, 3: 1.5, 4: 2 / 3 * (1 + 2 * L2), 5: 5 / 3}
from math import gamma, pi
beta = lambda j: pi ** (j / 2) / gamma(j / 2 + 1)
@functools.lru_cache(None)
def Gam(n):
    if n in G: return G[n]
    t, w = np.polynomial.legendre.leggauss(400); th = (t + 1) * pi / 4; w = w * pi / 4
    s = np.array([np.sum(w * 2 / pi * u * np.sin((t + 1) * u / 2) ** (n - 1)) for u in th]); return n * np.sum(w * s / np.sin(th) ** (n - 1))
def Phi(a, x, n, p, q):
    b = 2 - a; k = a / b; t = 1 + k * k * x; A = 2 - b * t ** (-p / 2); W = 1 + (1 + p) / n * k * x - .5 * q * a * (1 + (n + 1) / n * x)
    v = q ** -n * A ** (n / p) + b ** (n + n / p) * t ** ((n + 2) / 2) / (2 * np.where(W > 0, W, np.nan)) ** n
    return np.where(W > 0, v, np.inf)
def minPhi(n, p, q, r0):
    """min over a in [r0^p,1), rho/sqrt(1+x) >= r0"""
    lo, hi, sl, sh = r0 ** p, 1., 0., 1.
    best = np.inf
    for it in range(7):
        a = np.linspace(lo, hi, 121)[:, None]; s = np.linspace(sl, sh, 121)[None, :]; X = np.maximum(a ** (2 / p) / r0 ** 2 - 1, 0); x = s * X
        V = Phi(a, x, n, p, q); i, j = np.unravel_index(np.argmin(V), V.shape)
        best = min(best, V[i, j]); da, ds = (hi - lo) / 30, (sh - sl) / 30; ac, sc = a[i, 0], s[0, j]
        lo, hi, sl, sh = max(r0 ** p, ac - da), min(1., ac + da), max(0., sc - ds), min(1., sc + ds)
    return best
def lower_r0(n, p, Q):
    q = Q ** (-1 / n); c = (n * (1 - q) if (n + 1) * q >= 1 else n - 1 + Q / (n + 1) ** (n + 1)) / n
    return np.exp(-c * Gam(n)), c
print("sections, p = n (Theorem 1.2): minimum over Q of (min Phi - upper bound)/(upper bound - 2)")
for n in (2, 3, 4, 5):
    worst = (np.inf,); R = 1 / 5 if n < 5 else 1 / 6
    for Q in 1 + np.exp(np.linspace(np.log(1e-3), np.log(1e7), 300)):
        q = Q ** (-1 / n); eta = 1 - q; r0, c = lower_r0(n, n, Q); up = 2.62 if n == 2 else 4.
        if (n + 1) * q >= 1: up = min(up, 2 + eta * np.log(2 - np.exp(-n * eta)))
        r0 = max(r0, R) if (n + 1) * q < 1 else r0
        m = minPhi(n, n, q, r0); worst = min(worst, ((m - up) / (up - 2), Q, m, up))
    print("  n=%d  %.4f  at Q=%.4g  (min Phi %.5f, upper bound %.5f)" % (n, *worst))
print("chords, n = 2, p = 1 (Theorem 1.1)")
t, w = np.polynomial.legendre.leggauss(60); t = 1.5 + t / 2; w = w / 2
Lam = lambda c: np.sum(w * ((1 - t ** (-2 * c)) ** 2 + c / 2 * (1 - t ** (-4 * c)))); Th = lambda r: (2 - r) ** 2 + 4 / pi * r * (2 - r)
worst = (np.inf,)
for Q in 1 + np.exp(np.linspace(np.log(1e-3), np.log(1e5), 800)):
    q = Q ** -.5; r0, c = lower_r0(2, 1, Q); r0 = max(r0, .2189); up = min(2 + 2 * Lam(c), Th(.2189)); m = minPhi(2, 1, q, r0); worst = min(worst, ((m - up) / (up - 2), Q, m, up))
print("  %.4f  at Q=%.4g  (min Phi %.5f, upper bound %.5f)" % worst)
print("Remark 7.1 for n = 2, p = 1: Lambda(c)/c^2 at 0 = %.5f; 2 lambda_2 = %.5f (to be compared with the lower bound 2)" % (Lam(1e-4) / 1e-8, 2 * 2 * (2 * L2 - 1)))
print("d >= 7 without the hypothesis on the inner ball (Section 9): minimum of (inf g - upper)/(upper-2) for (n+1)q >= 1, with D >= exp(-n gamma_n eta)")
for n in (5, 6, 7, 8, 10, 15, 30):
    worst = (np.inf,)
    for eta in np.linspace(.002, n / (n + 1), 1500):
        q = 1 - eta; D = np.exp(-n * Gam(n) * eta); al = np.exp(np.linspace(np.log(D), 0, 1500)); g = q ** -n * al + (2 - al) ** (n + 1) / (2 - q * al) ** n; up = 2 + eta * np.log(2 - np.exp(-n * eta))
        worst = min(worst, ((g.min() - up) / (up - 2), eta))
    print("  d=%2d  %.4f at eta=%.3f" % (n + 1, *worst))
print("Lemma 5.1 at random points: smallest value of (Phi-g(alpha)) and of Z when (5.2) holds with k_1 = k")
rng = np.random.default_rng(3); worst = [np.inf, np.inf]; cnt = 0
for _ in range(60000):
    n = int(rng.integers(2, 12)); eta = rng.uniform(0, 1) ** 2; q = 1 - eta; k = rng.uniform(0, 1) ** 2; kap = k + (1 - k) * rng.uniform(0, 1) ** 2
    s = eta * (1 + k) / (1 - eta); M = sum((1 + s) ** j for j in range(1, n + 1)); K = np.linspace(k, 1, 200); P = (M - n) * k * (1 + K) / K + M * K * (1 + K) + 2 * (n + 1) / n * k * K
    if P.min() < 2 * (n + 1) / n: continue
    a, al = 2 * kap / (1 + kap), 2 * k / (1 + k); x = (a / al) ** (2 / n) - 1; b = 2 - a; Q = q ** -n; tt = 1 + kap ** 2 * x; m = 1 / (1 + eta * k)
    F = float(Phi(np.array(a), np.array(x), n, n, q))
    if not np.isfinite(F): continue
    g = Q * al + (2 - al) ** (n + 1) / (2 - q * al) ** n
    Z = (1 + kap) / (1 + k) * (Q - m ** n) * tt ** (n / 2) - Q + (n + 1) * m ** n * tt - n * m ** (n + 1) * (1 + eta * kap + (n + 1) / n * kap * (kap + eta) * x)
    assert (1 + kap) / 2 * tt ** (n / 2) * (F - g) >= Z - 1e-9 * abs(Q)
    worst = [min(worst[0], (F - g) / max(1, g)), min(worst[1], Z / max(1, Q))]; cnt += 1
print("  %d points, relative minima %.2e, %.2e" % (cnt, *worst))

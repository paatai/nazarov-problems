"""Curated by Paata Ivanisvili
Audit A2, check 1: Lemma 3 (a), (b): V_k(y) (2^k+|y|)^2 on both half-axes, k = 0,...,13; and the direct formula against the limit in the definition."""
from common import *
from mpmath import mp, mpf
mp.dps = 30
def V_limit(y, k, R=200000):                                                       # definition, R finite: error O(1/R)
    n = np.arange(0, R + 1, dtype=float); return np.exp(np.log((y + n + beta(n, k)) / (y + n)).sum() - 2 * np.log(R))
print("definition against product, y = 0.37, 5.2, 77.7:", [["%.2e" % (V_limit(y, k) / V(y, k)[0] - 1) for y in (.37, 5.2, 77.7)] for k in (0, 5, 8)])
for k in range(14):
    y = np.r_[0, np.exp(np.linspace(np.log(1e-3), np.log(2 ** k * 1e4), 3000))]; q = V(y, k) * (2 ** k + y) ** 2
    D = max(2 ** k, 16); Y = np.r_[np.arange(0, 4 * D) + .5, np.arange(0, 4 * D) + .03, np.arange(0, 4 * D) + .97, np.random.default_rng(k).uniform(0, 4 * D, 4000), np.exp(np.linspace(np.log(4 * D), np.log(1e4 * D), 500)) + .3]
    n = np.arange(0, 4 * D + 4, dtype=float); yn = n + beta(n, k); fl = lambda P, x: np.minimum(np.abs(x - P[np.clip(np.searchsorted(P, x), 0, len(P) - 1)]), np.abs(x - P[np.clip(np.searchsorted(P, x) - 1, 0, len(P) - 1)]))
    near = Y < 4 * D; dn = np.where(near, fl(n, Y), np.abs(Y - np.rint(Y))); dy = np.where(near, fl(yn, Y), dn); v = np.abs(V(-Y, k)); ok = (dn > 1e-3) & (dy > 1e-3)
    q2 = v * (2 ** k + Y) ** 2; q3 = (q2 * dn / dy)[ok]; b = (q2 / (1 + 1 / dn))[dn > 1e-6]
    print("k=%2d  y>=0: min %.3f max %.3f ;  y<0: with the factor dist/dist: min %.3f max %.3f ;  sup |V|(2^k+|y|)^2/(1+1/dist) = %.3f" % (k, q.min(), q.max(), q3.min(), q3.max(), b.max()))

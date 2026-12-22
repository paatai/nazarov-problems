# Curated by Paata Ivanisvili
"""For k = n-1 there is NO bound for |I_kK|/|I_kB_K| without convexity (so the sentence "it is not" after Theorem 3 is
true only for k < n/2, although Theorem 1.3 of [KPZ11] covers all 1 <= k <= n-1).

L = L_eps: body of revolution with rho_L^n = 1 + (M/eps) * bump((t-t0)/eps) + (same at -t0), t = theta.e;  K = I_1 L, so
I_{n-1}K = L.  |L| = kappa_n (1 + c M) for every eps, while rho_K(theta) = |L cap theta^perp|/2 tends to the value of the
unit ball in L^n as eps -> 0 (rho_L^{n-1} is of order (M/eps)^{(n-1)/n} on a band of width eps).
Geometry only: theta^perp for theta.e = c has t = sqrt(1-c^2) u, u the first coordinate on S^{n-2}.
"""
import numpy as np
from math import lgamma, pi, exp, log
kap = lambda d: exp(0.5 * d * log(pi) - lgamma(d / 2 + 1))
t0 = 0.5


def rho_n(t, M, eps):
    s = lambda x: np.where(abs(x) < 1, 0.75 * (1 - np.minimum(x * x, 1)), 0)      # bump with integral 1
    return 1 + M / eps * (s((t - t0) / eps) + s((t + t0) / eps))


def run(n, M, eps, q=20000, qc=1500):
    a = pi * (np.arange(q) + .5) / q                       # t = cos a
    wS = np.sin(a) ** (n - 2); wS /= wS.sum()
    volL = (wS * rho_n(np.cos(a), M, eps)).sum()           # |L|/kappa_n
    wH = np.sin(a) ** (n - 3) if n > 3 else np.ones(q); wH = wH / wH.sum()
    # c = theta.e, finer near sqrt(1-t0^2), where theta^perp is tangent to the band
    b = pi * (np.arange(qc) + .5) / qc; c = np.cos(b); w = np.sin(b) ** (n - 2); w /= w.sum()
    rK = np.array([(wH * rho_n(np.sqrt(1 - x * x) * np.cos(a), M, eps) ** ((n - 1) / n)).sum() for x in c])  # rho_K/(kappa_{n-1}/2)
    volK = (w * rK ** n).sum()                             # |K|/(kappa_n (kappa_{n-1}/2)^n)
    # for the unit ball both numbers are 1; |I_{n-1}B_K| scales like |K|^{1/(n-1)}
    return volL, volK, volL / volK ** (1 / (n - 1))


for n in (3, 4, 5):
    for M, eps in [(1, .1), (1, .01), (1, .001), (10, .001), (100, .001), (100, .0001), (1000, .0001)]:
        L, K, r = run(n, M, eps, q=20000 if eps > 5e-4 else 200000, qc=1500 if eps > 5e-4 else 400)
        print(f"n={n}, k={n - 1}, M={M:5d}, eps={eps:7.4f}: |L|/|B|={L:9.3f}  |K|/|I_1B|={K:9.4f}  |I_kK|/|I_kB_K| = {r:9.3f}  (its n-th root {r ** (1 / n):.3f})")

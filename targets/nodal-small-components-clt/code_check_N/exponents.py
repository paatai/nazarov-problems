# Curated by Paata Ivanisvili
# Second check of Proposition N: the orders of magnitude in 4.4 and (N5), computed from the true kappa_k for given K (natural logarithms).
import numpy as np
from math import lgamma, log, atan, pi
from scipy.special import jn_zeros, jv
j = jn_zeros(0, 1)[0]; J1 = jv(1, j)


def lJ(k, x):                                  # log J_k(x) for k > x (power series; all terms summed, no cancellation problem for these x)
    s, t = 0.0, 1.0
    for i in range(80):
        s += t; t *= -(x * x / 4) / ((i + 1) * (k + i + 1))
    return k * log(x / 2) - lgamma(k + 1) + log(s)


lk = lambda k: lJ(k, j) - log(J1)
print("kappa_2 = %.4f = 2/j = %.4f;  J_3/J_2(j) = %.4f < 1/2;  Beurling step: tan(3pi/16)^2 = %.4f > 1/3;  two constants: 1-(2/pi)arctan(4/3) = %.4f > 0.4" % (np.exp(lk(2)), 2 / j, jv(3, j) / jv(2, j), np.tan(3 * pi / 16) ** 2, 1 - 2 / pi * atan(4 / 3)))
print("   K   log(1/D)    k_e-K   k_o/(K/2)   (1+log2/logK)  |E|/K  |O|/K   threshold modes |   in units of K^2 log K:  log 1/Pi (->5/8),  (A)<=,  (B)>=,  error of Lemma N1")
for K in (50, 200, 1000, 5000, 30000):
    lD = 0.5 * (lk(K) + lk(K - 1)); LK = log(K); u = K * K * LK                       # log D strictly between kappa_K and kappa_{K-1}
    ev = [k for k in range(2, 3 * K, 2) if lk(k) >= lD - 80 * LK]; od = [k for k in range(3, 3 * K, 2) if lk(k) >= lD / 2 - 80 * LK]
    T = sum(lk(k) < lD + 10 * LK for k in ev) + sum(lk(k) < lD / 2 + 10 * LK for k in od)
    lPi = 2 * sum(max(0, lk(k) - lD) for k in ev) + 2 * sum(max(0, lk(k) - lD / 2) for k in od)
    A = lPi + 40 * (len(ev) + len(od)) * LK                                           # -log of the lower bound (A), without c^K
    B = -((128 * K - 8) * lD - 2 * sum(lJ(k, 1 / 3) for k in range(2, 8 * K + 1)))    # -log of the bound (B)
    print("%6d  %.3e  %4d     %.4f      %.4f       %.4f  %.4f   %3d             |   %.4f   %.4f   %.2f   12 (needs to exceed (A))" % (K, -lD, max(ev) - K, max(od) / (K / 2), 1 + log(2) / LK, len(ev) / K, len(od) / K, T, lPi / u, A / u, B / u))

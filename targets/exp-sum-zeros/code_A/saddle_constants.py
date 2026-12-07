"""Explicit constants for Theorem A6s (no zero of phi(u) = E e^{iu<t,lam>} for |u| <= c n), saddle-point proof in
constructor_A.md.  For each c < 1/12 find the least n_0 with
   main(n) = (2 pi v_hi / n)^(-1/2)  >  err1 + gauss_tail(n) + L_tail(n)."""
import numpy as np


def margin(c, n):
    eps = 3 * c
    v_lo = 1 - (2 * eps + eps ** 2) / (1 - eps) ** 2          # n Re V >= v_lo
    v_hi = 1 / (1 - eps) ** 2                                 # n |V| <= v_hi
    Y2 = 12 * c                                               # Y_2 / n
    xmax = Y2 / (1 - eps)                                     # |iy/r_k| <= xmax on |y| <= Y_2
    if v_lo <= 0 or xmax >= 1:
        return None
    beta = 1 / (3 * (1 - xmax)) / (1 - eps) ** 3              # n^2 * beta
    if Y2 > v_lo / (4 * beta):
        return None
    err1 = 16 * beta / v_lo ** 2 / (2 * np.pi)
    gauss_tail = np.exp(-Y2 ** 2 * n * v_lo / 2) / (Y2 * v_lo) / np.pi
    A = 8 * (1 + eps) ** 2                                    # A n
    L_tail = (A / (2 * Y2) * np.exp(-Y2 ** 2 * n / A) + 2.0 ** (-(n - 2) / 2) * (np.pi / 2) * np.sqrt(2) * (1 + eps) * n) / np.pi
    main = np.sqrt(n / (2 * np.pi * v_hi))
    return main - (err1 + gauss_tail + L_tail)


for c in (1 / 100, 1 / 60, 1 / 50, 1 / 40, 1 / 30, 1 / 25, 1 / 20):
    n0 = None
    for n in range(2, 200000):
        m = margin(c, n)
        if m is None:
            break
        if m > 0 and all(margin(c, k) > 0 for k in range(n, n + 2000, 50)):
            n0 = n
            break
    print("c = 1/%.0f : n_0 = %s" % (1 / c, n0))
print("check c=1/50, n=140:", margin(1 / 50, 140), " n=139:", margin(1 / 50, 139))

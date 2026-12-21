"""Lemma 8.2 of main.tex: I_tau(V_q) = tau^{-1} 2^{sigma_1(q-1)}, V_q = (0, v_0, ..., v_{q-1}).

Since V_q is a prefix of V_Q and the denominator of R equals 1, one dynamic-programming pass over V_Q gives
I_tau(V_q) for every q <= Q (F[q] is the minimum over switching sequences of the prefix).
- mpmath, 50 digits, Q = 256, tau in {1, 0.6, 0.25};
- double precision (numpy), Q = 1024, same tau;
- brute force over all 2^{q-1} switching sequences for q <= 14 (validates the dynamic program);
- exact (rational / Q(sqrt2)) dynamic program for q <= 8 (points are 8th roots of unity), tau = 1.
"""
import math

import mpmath
import numpy as np

from lib4 import sigma1, block_V, log_I_brute, theta_num, Q2, exact_I1_squared, v_float

mpmath.mp.dps = 50


def dp_prefix_mp(y, log_inv_tau):
    q = len(y) - 1
    F = [mpmath.mpf(0)] + [mpmath.inf] * q
    for t in range(1, q + 1):
        acc, best = mpmath.mpf(0), mpmath.inf
        for s in range(t - 1, -1, -1):
            acc += mpmath.log(abs(y[t] - y[s]))
            c = F[s] + log_inv_tau + acc
            if c < best:
                best = c
        F[t] = best
    return F


def dp_prefix_np(y, log_inv_tau):
    y = np.asarray(y)
    q = len(y) - 1
    F = np.full(q + 1, np.inf)
    F[0] = 0.0
    for t in range(1, q + 1):
        lg = np.log(np.abs(y[t] - y[:t]))
        suffix = np.cumsum(lg[::-1])[::-1]  # suffix[s] = sum_{j=s}^{t-1} lg[j]
        F[t] = np.min(F[:t] + log_inv_tau + suffix)
    return F


for tau in (1.0, 0.6, 0.25):
    lit = mpmath.log(1 / mpmath.mpf(tau))
    F = dp_prefix_mp(block_V(256, "mp"), lit)
    err = max(abs(F[q] - (lit + sigma1(q - 1) * mpmath.log(2))) for q in range(1, 257))
    print(f"tau={tau}: mp 50 digits, q<=256: max |log I_tau(V_q) - log(tau^-1 2^sigma1(q-1))| = {mpmath.nstr(err, 3)}")
    Fn = dp_prefix_np(block_V(1024, "float"), math.log(1 / tau))
    errn = max(abs(Fn[q] - (math.log(1 / tau) + sigma1(q - 1) * math.log(2))) for q in range(1, 1025))
    print(f"tau={tau}: double, q<=1024: max abs error in log = {errn:.2e}")
    errb = 0.0
    for q in range(1, 15):
        lb = log_I_brute(block_V(q, "float"), math.log(1 / tau), "float")
        errb = max(errb, abs(lb - (math.log(1 / tau) + sigma1(q - 1) * math.log(2))))
    print(f"tau={tau}: brute force over all switching sequences, q<=14: max abs error in log = {errb:.2e}")

# exact, tau = 1, q <= 8: v_j are 8th roots of unity; squared distances lie in Q(sqrt2)
TWO_COS = {0: (2, 0), 1: (0, 1), 2: (0, 0), 3: (0, -1), 4: (-2, 0), 5: (0, -1), 6: (0, 0), 7: (0, 1)}
e = [None] + [theta_num(j, 3) for j in range(8)]  # y_i = zeta_8^{e[i]} for i >= 1, y_0 = 0


def sqd(i, j):
    if i == 0 or j == 0:
        return Q2(1)
    c = TWO_COS[(e[i] - e[j]) % 8]
    return Q2(2 - c[0], -c[1])


for q in range(1, 9):
    num, den = exact_I1_squared(sqd, q)
    target = Q2(4 ** sigma1(q - 1))
    assert den == Q2(1) and num == target, (q, num, den)
print("exact Q(sqrt2) dynamic program, tau = 1: I_1(V_q)^2 = 4^sigma1(q-1) for q = 1..8")
print("sample values (q, sigma1(q-1), I_1(V_q) from double DP):",
      [(q, sigma1(q - 1), round(math.exp(dp_prefix_np(block_V(q, 'float'), 0.0)[q]), 9)) for q in (2, 3, 4, 8, 16, 64)])

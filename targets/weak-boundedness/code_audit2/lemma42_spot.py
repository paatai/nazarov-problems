"""Hostile audit 2, evidence only: spot check of the second main term of Lemma 4.2 (constructor_A.md section 4.1),
which Example S' (section 5) uses for the failure of (W4)_a:  B(1_I, chi_G) ~ sum_i (2/pi) P(S'_i = 0) (for large M).

k = 3 scales, M = 5, grid 2^21 on I = [-1/2,1/2) (same discretisation as the constructor's check_S.py, independent code).
Prints B(1_I, chi_G) per scale, the predicted main term (2/pi) P(S'_i = 0) per scale, and B(chi_G, chi_G) per scale with its
predicted main term (4/pi) E[m_i 1{S'_i = 0}].
"""
import itertools

import numpy as np
from scipy.signal import fftconvolve

P = 21
N = 2 ** P
h = 1.0 / N
M, k = 5, 3
t = -0.5 + (np.arange(N) + 0.5) * h
frac = np.mod(t, 1.0)


def sgn(level):
    q = np.floor(np.mod(frac * 2.0 ** (M * level), 1.0) * 4).astype(int)
    return np.where((q == 0) | (q == 3), 1, -1)


def bump(x):
    out = np.zeros_like(x)
    m = np.abs(x) < 1
    out[m] = np.exp(-1.0 / (1 - x[m] ** 2))
    return out


step = 1e-4
s_f = np.arange(0, 2.0 + step, step)
wg = np.arange(-0.125, 0.125 + step / 2, step)
w = bump(wg / 0.125)
w /= w.sum() * step
g_f = np.convolve(((s_f >= 0.75) & (s_f < 1.75)).astype(float), w, mode="same") * step

signs = [sgn(i) for i in range(1, k + 1)]
S = sum(signs)
chiG = (S > 0).astype(float)
one = np.ones(N)
for i in range(1, k + 1):
    j = M * i
    K = int(np.ceil(2.0 ** (1 - j) / h)) + 1
    offs = np.arange(-K, K + 1) * h
    ker = 2.0 ** j * np.interp(np.abs(offs) * 2.0 ** j, s_f, g_f, right=0.0)
    ci = np.cos(2 * np.pi * 2.0 ** j * t)
    conv1 = fftconvolve(one, ker, mode="same") * h
    convG = fftconvolve(chiG, ker, mode="same") * h
    b1 = np.sum(ci * chiG * conv1) * h + np.sum(ci * one * convG) * h
    bG = 2 * np.sum(ci * chiG * convG) * h
    # predictions
    pS0 = 0.0
    pm = 0.0
    for sg in itertools.product((1, -1), repeat=k):
        Sp = sum(sg) - sg[i - 1]
        if Sp == 0:
            pS0 += 2.0 ** (-k)
            x_c = sum(sg[: i - 1])
            rest = [sum(r) for r in itertools.product((1, -1), repeat=k - i + 1)]
            pm += 2.0 ** (-k) * np.mean([1.0 if x_c + r > 0 else 0.0 for r in rest])
    print(f"scale {i}: B(1_I,chi_G) part = {b1:.4f}  (pred (2/pi)P(S'=0) = {2/np.pi*pS0:.4f});  "
          f"B(chi_G,chi_G) part = {bG:.4f}  (pred (4/pi)E[m 1(S'=0)] = {4/np.pi*pm:.4f})")

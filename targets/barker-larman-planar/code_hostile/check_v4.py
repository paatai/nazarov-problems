"""Hostile audit: numerical check of Prop 5(a),(c') (beta = pi/4) with a generic R-odd w1 (not sin 2 theta).

r_K = 1 + d w1 + d^2 v2 + d^4 v4, w1 = sin 2t + 0.3 cos 6t + 0.1 sin 10t (frequencies = 2 mod 4).
ell = r + r o sigma, sigma^{-1} = id - 2 arctan r (Prop 1(b), checked by hand).  The R-odd part of ell (modes = 2 mod 4)
should be O(d^3) with v2 = v4 = 0, O(d^5) with v2 only, O(d^7) with v2 and v4 (v4 as printed in constructor_A.md).
"""
import numpy as np

G = 4096
t = 2 * np.pi * np.arange(G) / G
k = np.fft.fftfreq(G, 1.0 / G)


def w1_jets(x):
    s2, c2 = np.sin(2 * x), np.cos(2 * x)
    s6, c6 = np.sin(6 * x), np.cos(6 * x)
    s10, c10 = np.sin(10 * x), np.cos(10 * x)
    W0 = s2 + 0.3 * c6 + 0.1 * s10
    W1 = 2 * c2 - 1.8 * s6 + 1.0 * c10
    W2 = -4 * s2 - 10.8 * c6 - 10 * s10
    W3 = -8 * c2 + 64.8 * s6 - 100 * c10
    return W0, W1, W2, W3


def r_fun(x, d, use2, use4):
    W0, W1, W2, W3 = w1_jets(x)
    v2 = W0 * (W0 - 3 * W1) / 6
    v4 = -(W0 * (W0 ** 3 - 4 * W0 ** 2 * W1 + 4 * W0 ** 2 * W2 - 3 * W0 ** 2 * W3 + 7 * W0 * W1 ** 2
                 - 18 * W0 * W1 * W2 - 9 * W1 ** 3)) / 72
    return 1 + d * W0 + use2 * d ** 2 * v2 + use4 * d ** 4 * v4


def ell(d, use2, use4):
    h = 1e-6
    phi = t + np.pi / 2
    for _ in range(80):
        g = phi - 2 * np.arctan(r_fun(phi, d, use2, use4)) - t
        dr = (r_fun(phi + h, d, use2, use4) - r_fun(phi - h, d, use2, use4)) / (2 * h)
        dg = 1 - 2 * dr / (1 + r_fun(phi, d, use2, use4) ** 2)
        step = g / dg
        phi -= step
        if np.max(np.abs(step)) < 1e-15:
            break
    return r_fun(t, d, use2, use4) + r_fun(phi, d, use2, use4)


print("d, R-odd part of ell (max |mode|, modes = 2 mod 4):  none | v2 | v2+v4")
for d in [0.04, 0.02, 0.01]:
    out = []
    for u2, u4 in [(0, 0), (1, 0), (1, 1)]:
        F = np.fft.fft(ell(d, u2, u4)) / G
        out.append(2 * np.max(np.abs(F[(np.abs(k) % 4 == 2)])))
    print(f"{d:.3f}  {out[0]:.3e}  {out[1]:.3e}  {out[2]:.3e}")

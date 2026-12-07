"""Hostile audit 2, evidence only: mechanism behind issue R-1 (Example R does not satisfy (W2)_a with A = 1).

Toy 1D form of section 6.2 (M = 8, n = 2 scales, 2^22-point grid, same toy amplitudes as toy_R1.py). For a tiny interval
J = [1/2 - delta, 1/2) at the end of the layer and the adjacent interval E = [1/2 - delta - L, 1/2 - delta), the audit claims
  B(1_E, 1_J) = sum_i Lambda_i(1/2) sin(2 pi 2^{Mi} delta) / (2 pi 2^{Mi})  (exactly, if Lambda_i is constant near 1/2),
i.e. about delta * sum_i Lambda_i(1/2): each scale contributes ~ delta, while mu(J) ~ delta. In Example R, Lambda_i(1/2) = 1/2
for all i > r + ceil(4 sqrt n), so the ratio B/mu(J) grows like n/2. Here we only check the per-scale identity.
"""
import numpy as np
from scipy.signal import fftconvolve

P = 22
N = 2 ** P
h = 1.0 / N
M = 8
t = -0.5 + (np.arange(N) + 0.5) * h
frac = np.mod(t, 1.0)


def sign_at(level):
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
print(f"check: int cos(2 pi s) g(s) ds = {np.sum(np.cos(2*np.pi*s_f)*g_f)*step:.2e}, int sin = {np.sum(np.sin(2*np.pi*s_f)*g_f)*step:.2e}")


def ker(i):
    j = M * i
    K = int(np.ceil(2.0 ** (1 - j) / h)) + 1
    offs = np.arange(-K, K + 1) * h
    return 2.0 ** j * np.interp(np.abs(offs) * 2.0 ** j, s_f, g_f, right=0.0)


s1 = sign_at(1)
lam1, lam2 = 0.8, {1: 0.9, -1: -0.9}
lam2_t = np.where(s1 == 1, lam2[1], lam2[-1]).astype(float)
w2 = 2.0 ** (3 - 2 * M)
Kw = int(np.ceil(w2 / h))
offs = np.arange(-Kw, Kw + 1) * h
rho = bump(offs / w2)
rho /= rho.sum() * h
Lam2 = fftconvolve(np.concatenate([lam2_t[-Kw:], lam2_t, lam2_t[:Kw]]), rho, mode="same")[Kw:-Kw] * h
Lam = {1: np.full(N, lam1), 2: Lam2}
c = {i: np.cos(2 * np.pi * 2.0 ** (M * i) * t) for i in (1, 2)}
K = {i: ker(i) for i in (1, 2)}
print(f"Lambda_1(1/2-) = {Lam[1][-1]:.4f}, Lambda_2(1/2-) = {Lam[2][-1]:.4f}  (s_1 = {s1[-1]:+d} near 1/2)")
for npts in (2, 4, 8):
    delta = npts * h
    L = 0.25
    J = (t >= 0.5 - delta).astype(float)
    E = ((t >= 0.5 - delta - L) & (t < 0.5 - delta)).astype(float)
    for i in (1, 2):
        part1 = np.sum(Lam[i] * c[i] * J * fftconvolve(E, K[i], mode="same") * h) * h
        part2 = np.sum(Lam[i] * c[i] * E * fftconvolve(J, K[i], mode="same") * h) * h
        pred = Lam[i][-1] * np.sin(2 * np.pi * 2.0 ** (M * i) * delta) / (2 * np.pi * 2.0 ** (M * i))
        print(f"delta = {npts} cells, scale {i}: part1/delta = {part1/delta:.4f}, part2/delta = {part2/delta:.1e},"
              f" predicted part1/delta = {pred/delta:.4f}")

"""Curated by Paata Ivanisvili
Audit of N223, part 3, auditor's addition (Theorem E of the report), test for n = 1.
E = union of the middle thirds removed at the generations 0, 2, 4, ... of the Cantor construction in [0,1]; the boundary contains the Cantor set, so gamma = 1 - log 2/log 3 = 0.369.
I(N)   = integral over [-N,N] of |hat 1_E|   (product formula; midpoint rule, step 1/24)
m(lam) = mean over z in [0,1) of || Z cap (lam E + z) ||   (exact membership, FFT, 200 values of z)
Theorem E: I(lam/2) <= m(lam) <= I(N) + C lam N^(-gamma)."""
import numpy as np
G = 16; gam = 1 - np.log(2) / np.log(3)


def hat(xi):
    s = np.zeros(len(xi), complex); p = np.ones(len(xi), complex)
    for g in range(G):
        L = 3. ** (-g - 1)
        if g % 2 == 0: s += L * np.sinc(L * xi) * np.exp(-1j * np.pi * 3. ** (-g) * xi) * p
        p = p * (1 + np.exp(-4j * np.pi * L * xi))
    return s


def member(x):                                                              # generation in which x is removed
    r = np.zeros(len(x), bool); alive = (x > 0) & (x < 1); y = x.copy()
    for g in range(G):
        y = 3 * y; d = np.floor(y); mid = alive & (d == 1) & (y > 1); r |= mid & (g % 2 == 0); alive &= ~mid; y = y - d
    return r


h = 1 / 24; Ns = [2, 4, 8, 16, 32, 64, 128, 256, 512, 1024, 4096, 16384, 65536]; I = {}; tot = 0.; prev = 0
for N in Ns:
    x = np.arange(prev, N, h) + h / 2
    for c in np.array_split(x, max(1, len(x) // 200000)): tot += 2 * h * np.abs(hat(c)).sum()
    I[N] = tot; prev = N
print('N     :', *Ns); print('I(N)  :', *[f'{I[N]:.3f}' for N in Ns])
rng = np.random.default_rng(1)
for lam in (8, 16, 32, 64, 128, 256, 512):
    M = 32 * lam; v = []
    for z in (np.arange(200) + rng.random()) / 200:
        k = np.arange(0, lam + 2); a = member((k - z) / lam).astype(float); v.append(np.abs(np.fft.fft(a, M)).mean())
    v = np.array(v); N = [n for n in Ns if n >= lam ** (1 / gam)]; N = N[0] if N else None
    print(f'lam = {lam:4d}: I(lam/2) = {I[lam//2]:.3f} <= m(lam) = {v.mean():.3f} (min {v.min():.3f}, max {v.max():.3f});  first N >= lam^(1/gamma): {N}' + (f', I(N) = {I[N]:.3f}' if N else ''))

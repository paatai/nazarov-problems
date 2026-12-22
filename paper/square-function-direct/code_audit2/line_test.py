"""Proposition 6.1 on a line (kappa = 0, so the claim is sum_j |int U_j^eta U_j^rho dnu| <= C Lambda^2 nu(R)):
nu = f dx on [0,1], 0 <= f <= 1, f with oscillations on n dyadic scales (stopped martingale).  Also the plain sum of
int |U_j^eta| U_j^rho dnu, for comparison (it may grow with the number of scales)."""
import numpy as np
rng = np.random.default_rng(5)
def bump(v, a, b):
    u = (2 * v - a - b) / (b - a); o = np.zeros_like(u); m = np.abs(u) < 1 - 1e-9; o[m] = np.exp(-1 / (1 - u[m] ** 2)); return o
v = np.linspace(0, 8, 80001); dv = v[1] - v[0]
c = bump(v, 0.2, 2).sum() / bump(v, 0.6, 5).sum(); Ir = bump(v, 0.5, 2).sum() * dv
eta = lambda x: bump(np.abs(x), 0.2, 2) - c * bump(np.abs(x), 0.6, 5)
rho = lambda x: bump(np.abs(x), 0.5, 2) / Ir
for n in (4, 6, 8, 10, 12):
    N = 2 ** (n + 4); x = (np.arange(N) + 0.5) / N
    f = np.full(N, 0.5)
    for k in range(1, n + 1):                    # martingale with values in {0,...,1}, steps +-1/8, stopped at 0 and 1
        s = np.repeat(rng.choice([-1, 1], 2 ** (k - 1)), 2)[: 2 ** k] * np.tile([1, -1], 2 ** (k - 1))
        st = np.repeat(s, N // 2 ** k) * 0.125
        act = (f > 0.01) & (f < 0.99)
        # keep the martingale property: the parent interval is active as a whole
        f = np.where(act, f + st, f)
    tot = plain = sq = 0.0
    pad = 8 * N
    F = np.fft.rfft(np.concatenate([f, np.zeros(2 * pad - N)]))
    for j in range(0, n + 1):
        t = 2.0 ** -j
        g = np.arange(-pad, pad) / N
        ke = np.fft.rfft(np.fft.ifftshift(eta(g / t) / t)); kr = np.fft.rfft(np.fft.ifftshift(rho(g / t) / t))
        Ue = np.fft.irfft(F * ke)[:N] / N; Ur = np.fft.irfft(F * kr)[:N] / N
        tot += abs(np.sum(Ue * Ur * f) / N); plain += np.sum(np.abs(Ue) * Ur * f) / N; sq += np.sum(Ue ** 2 * f) / N
    print(f'n = {n:2d} scales: sum_j |int U^eta U^rho dnu| = {tot:.4f},  sum_j int |U^eta| U^rho dnu = {plain:.4f},  sum_j int |U^eta|^2 dnu = {sq:.4f}')

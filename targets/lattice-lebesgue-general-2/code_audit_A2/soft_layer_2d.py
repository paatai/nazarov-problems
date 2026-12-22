"""Curated by Paata Ivanisvili
Audit of N223, part 2, Theorem M for n = 2: the set E_K = {theta_K = 1} after K = 3 steps, M = (3, 40, 700), r = 1/20.
Its section at s is |x_2| <= a(s), where a(s) comes from the threshold tau_K(s) (Section 3.3).  Checked: a(s) >= 1 or the section is empty;
{theta_K >= 1} computed from the recursion agrees with |x_2| <= a(x_1) at random points; the averaging inequality (3.2): the mean over z of
||Z^2 cap (NW+z)|| is at least int over [-N/2,N/2]^2 of |hat 1_W|; the smallest norm over the sampled translates against ln^2 N."""
import numpy as np
rng = np.random.default_rng(7); r = 1 / 20; MS = (3, 40, 700)
v = np.linspace(-r, r, 20001); b = np.exp(-1 / np.maximum(1 - (v / r) ** 2, 1e-9)); cum = np.concatenate([[0], np.cumsum((b[1:] + b[:-1]) / 2)]); cum /= cum[-1]
mass = lambda y: np.floor(y + .5) + np.interp(y - np.floor(y + .5), v, cum, left=0.0, right=1.0)
Phi = lambda u, t: mass(u) - mass(u - t)
f = lambda s: np.where(s > 0, np.exp(-1 / np.maximum(s, 1e-300)), 0.0)
eta = lambda x: np.where(abs(x) <= 1, 1.0, f(2 - abs(x)) / (f(2 - abs(x)) + f(abs(x) - 1)))
gx = np.linspace(1, 2, 200001); ge = eta(gx); inv_eta = lambda c: np.interp(-c, -ge, gx)                  # largest x with eta(x) >= c


def least_t(u, c):                                                                                       # min{t : Phi(u,t) >= c}, u in [0,1)
    lo, hi = np.zeros_like(u), np.ones_like(u)
    for _ in range(45):
        mid = (lo + hi) / 2; ok = Phi(u, mid) >= c - 1e-13; hi = np.where(ok, mid, hi); lo = np.where(ok, lo, mid)
    return hi


def a(s):                                                                                                # half-length of the section, 0 if it is empty
    c = np.ones_like(s)
    for M in MS[::-1]: c = least_t((M * s) % 1, c)
    e = eta(s); return np.where(c <= e, inv_eta(np.minimum(c / np.maximum(e, 1e-300), 1)), 0.0)


p = rng.uniform(-2, 2, (200000, 2)); th = eta(p[:, 0]) * eta(p[:, 1])
for M in MS: th = np.where((th > 0) & (th < 1), Phi(M * p[:, 0], th), th)
sec = a(p[:, 0]); print('recursion and sections disagree at', int(((th >= 1 - 1e-12) != (abs(p[:, 1]) <= sec)).sum()), 'of 200000 points;  sections with 0 < a < 1:', int(((sec > 0) & (sec < 1)).sum()))
S = 2 ** 17; Ls = 8.0; s = -Ls / 2 + Ls / S * np.arange(S); A = a(s); xi1 = np.fft.rfftfreq(S, d=Ls / S); st = .05
X2 = np.arange(st / 2, 128, st); T = np.empty((len(X2), 3)); Ns = (32, 64, 128, 256)
rows = {N: 0.0 for N in Ns}
for x2 in X2:
    F = abs(np.fft.rfft(np.sin(2 * np.pi * A * x2) / (np.pi * x2))) * Ls / S
    for N in Ns:
        if x2 <= N / 2: rows[N] += 2 * st * (2 * F[(xi1 <= N / 2)].sum() - F[0]) / Ls


def norm(N, z):
    k1 = np.arange(np.floor(z[0] - 2 * N), np.ceil(z[0] + 2 * N) + 1); k2 = np.arange(np.floor(z[1] - 2 * N), np.ceil(z[1] + 2 * N) + 1)
    R = (abs(k2 - z[1])[None] <= N * a((k1 - z[0]) / N)[:, None]) & (a((k1 - z[0]) / N) > 0)[:, None]; g = 4 * 4 * N if N < 200 else 3 * 4 * N
    return abs(np.fft.rfft2(R.astype(np.float32), (g, g)))[:, 1:g // 2].mean() * (g / 2 - 1) * 2 / g + abs(np.fft.fft2(R, (g, g))[:, [0, g // 2]]).sum() / g ** 2 if N < 100 else abs(np.fft.fft2(R.astype(np.complex64), (g, g))).mean()


for N in Ns:
    q = [norm(N, rng.uniform(0, 1, 2)) for _ in range(24 if N < 200 else 6)]
    print(f'N = {N:4d}: int |hat 1_W| over [-N/2,N/2]^2 = {rows[N]:7.3f} <= mean of the norms = {np.mean(q):7.3f};  least norm {min(q):7.3f}, divided by ln^2 N: {min(q)/np.log(N)**2:.3f}', flush=True)

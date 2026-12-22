# Curated by Paata Ivanisvili
# Lemma 3 of blind_reconstruction_A5.md: int a^q |a''-g a'| <= C int a^q (a''-g a')^+ for a = E_A*E_A*u (u >= 0, compact support), g = n-2, q = 2/g.
# The integrals are computed exactly up to quadrature: derivatives of a are convolutions with E_A' = -A sgn E_A (no finite differences), and the grid
# extends far enough beyond the support of u (evidence only).
import numpy as np
from scipy.signal import fftconvolve
rng = np.random.default_rng(11)
h = 0.0025
for n in (3, 4, 5, 8):
    g = n - 2; q = 2 / g; A = (q + 1) * n + 1
    w = h * np.arange(-2400, 2401); E = np.exp(-A * abs(w)) * h; E1 = -A * np.sign(w) * E        # w = 0 exactly at the centre
    T = np.arange(-10, 60, h)
    conv = lambda f, k: fftconvolve(f, k, mode='same')
    worst = (0, None); hist = []
    for trial in range(400):
        u = np.zeros_like(T); par = []
        for _ in range(rng.integers(1, 7)):
            c0 = rng.uniform(0, 25); w0 = min(rng.exponential(4), 20); rate = rng.uniform(-6, 6) if trial % 2 else rng.uniform(-0.5, 1.5 * g)
            sel = (T > c0) & (T < c0 + w0); top = rate * w0 if rate > 0 else 0
            u[sel] += rng.exponential() * np.exp(rate * (T[sel] - c0) - top); par.append((round(c0, 2), round(w0, 2), round(rate, 2)))
        if u.max() == 0: continue
        v = conv(u, E); a = conv(v, E); a1 = conv(v, E1); a2 = conv(conv(u, E1), E1)
        keep = a > 1e-9 * a.max(); a, a1, a2 = a[keep], a1[keep], a2[keep]           # below this level fft rounding dominates
        z = a2 - g * a1; r = (a ** q * abs(z)).sum() / (a ** q * np.maximum(z, 0)).sum(); hist.append(r)
        ident = (a ** q * z).sum() + q * (a ** (q - 1) * a1 ** 2).sum()              # = 0 by integration by parts
        if r > worst[0]: worst = (r, par, ident / (a ** q * abs(z)).sum())
    print("n=%d: ratio: median %.2f, max %.2f; worst case (start, length, rate): %s; relative error of the identity %.1e" % (n, np.median(hist), worst[0], worst[1], worst[2]))

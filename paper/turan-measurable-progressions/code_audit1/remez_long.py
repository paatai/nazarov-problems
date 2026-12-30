# Curated by Paata Ivanisvili
# Paper audit 1: the bound T_N(2r-1) for |I| >= one period, and the elementary inequality that deduces it from Tikhonov-Yuditskii.
import numpy as np
from remez_short import basis, cheb, best
rng = np.random.default_rng(21)

# (1) inequality: K = ceil(l) >= 2, l = |I|/d, dl = (|I|-|E|)/d, x = measure of E modulo d (in periods) >= max((l-dl)/K, 1-dl/(K-1)):
#     sin(pi x/2) >= (l-dl)/(l+dl) = 1/(2r-1)
w = 9
for K in range(2, 12):
    l = np.linspace(K - 1 + 1e-9, K, 400)[:, None]; dl = l * np.linspace(0, 1 - 1e-9, 4000)[None]
    x = np.maximum((l - dl) / K, 1 - dl / (K - 1))
    w = min(w, np.min(np.sin(np.pi * np.clip(x, 0, 1) / 2) - (l - dl) / (l + dl)))
print('(1) smallest difference %.2e (must be >= 0 up to rounding)' % w)
# (2) half period < |I| < period and |E| <= 2|I|-d: 1/sin(pi x/2) <= 2 l/x - 1
l = np.linspace(0.5, 1, 501)[:, None]; x = np.linspace(1e-6, 1, 2000)[None]
m = x <= 2 * l - 1
print('(2) smallest difference %.2e' % np.min(((2 * l / x - 1) - 1 / np.sin(np.pi * x / 2))[m]))

# (3) linear programmes, sets of any density
for lam in (0.6, 0.8, 1.2, 1.5, 1.9, 2.3):
    for N in (1, 2, 3, 4):
        q = 0; cnt = 0
        for _ in range(150):
            k = int(rng.integers(1, 5)); L = lam
            if rng.random() < 0.5:                       # high density: remove k short intervals
                c = np.sort(rng.random(k)) * L; g = 0.3 * L / k * rng.random(k)
                t = np.linspace(0, L, 420); keep = np.all(np.abs(t[:, None] - c) > g / 2, axis=1)
                gaps = np.zeros_like(t, bool) | ~keep; beta = L - sum(min(L, ci + gi / 2) - max(0, ci - gi / 2) for ci, gi in zip(c, g)); E = t[keep]
                x0 = c[rng.integers(k)] if rng.random() < .8 else L
                edges = np.concatenate([c - g / 2, c + g / 2]); E = np.concatenate([E, edges[(edges > 0) & (edges < L)]])
                E = E[np.all(np.abs(E[:, None] - c) > g / 2 - 1e-12, axis=1)]
            else:
                e = np.sort(rng.random(2 * k)) * L; iv = e.reshape(-1, 2); beta = (iv[:, 1] - iv[:, 0]).sum()
                if beta < 0.1 * L:
                    continue
                E = np.concatenate([np.linspace(a, b, max(3, int(260 * (b - a) / beta))) for a, b in iv]); x0 = rng.random() * L
            if beta <= 0.05 * L or beta >= L:
                continue
            v = best(N, L, 1.0, E, x0)
            if np.isfinite(v):
                q = max(q, v / cheb(N, 2 * L / beta - 1)); cnt += 1
        print('|I| = %.1f periods, N=%d: max value/T_N(2r-1) = %.4f (%d sets)' % (lam, N, q, cnt), flush=True)

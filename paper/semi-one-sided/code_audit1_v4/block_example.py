# Curated by Paata Ivanisvili
"""Test of the construction in optional.diff (Remark 12.1(c) without the theorem of Arutyunyan).  Evidence only.

f_0 = 1, f_j = f_{j-1} + P_j cos(2 pi N_j t), P_j a trigonometric polynomial close to s(f_{j-1})/2, s(x) = min(x, (2K-x)^+).
(1) the model with independent cosines: the limit takes values 0 and >= 2K only, P(f = 0) >= 1 - 1/(2K);
(2) the functions themselves on a fine grid for a few steps: positivity, bound 2K+1, mean 1, spectrum in lacunary blocks.
"""
import numpy as np
rng = np.random.default_rng(1)
s = lambda x, K: np.minimum(x, np.maximum(2 * K - x, 0))
for K in (1, 2, 5):
    f = np.ones(200000)
    for j in range(3000):
        f = f + .5 * s(f, K) * np.cos(2 * np.pi * rng.random(f.size))
    print('(1) K=%d: min %.1e max %.4f (2K+1 = %d) mean %.3f; share of values < 1e-3: %.4f, 1-1/(2K) = %.4f; share in between: %.1e'
          % (K, f.min(), f.max(), 2 * K + 1, f.mean(), (f < 1e-3).mean(), 1 - 1 / (2 * K), ((f >= 1e-3) & (f < 2 * K - 1e-3)).mean()))

K = 2; eta = .5; n = 2 ** 22; t = np.arange(n) / n
f = np.ones(n); top = 0; blocks = []
for j in range(1, 6):
    target = .5 * s(f, K); c = np.fft.rfft(target) / n
    tol = min(4.0 ** -j, f.min() / 4)
    d = 0                                     # least degree (in steps) with uniform error <= tol, Cesaro-type cut-off
    for d in [0] + [int(top * q) + 1 for q in (1, 2, 3, 5, 8, 12, 20, 32, 50)]:
        m = np.arange(c.size); wt = np.clip(2 - m / max(d, 1), 0, 1) if d else (m == 0) * 1.0   # de la Vallee-Poussin, degree 2d
        P = np.fft.irfft(c * wt * n, n)
        if np.abs(P - target).max() <= tol: break
    deg = 2 * d
    N = int(np.ceil((top + 1) / eta)) + deg + 1
    if N + deg > n // 4: print('    grid exhausted at step', j); break
    f = f + P * np.cos(2 * np.pi * N * t); blocks.append((N - deg, N + deg)); top = N + deg
    F = np.abs(np.fft.rfft(f)) / n; out = np.ones(F.size, bool); out[0] = False
    for a, b in blocks: out[a:b + 1] = False
    print('(2) step %d: error %.1e <= %.1e, block [%d, %d], min f %.3f, max f %.3f, mean %.12f, largest coefficient outside the blocks %.1e, ||P_j|| %.3f'
          % (j, np.abs(P - target).max(), tol, N - deg, N + deg, f.min(), f.max(), f.mean(), F[out].max(), np.sqrt((P ** 2).mean())))
print('    blocks lacunary:', all(blocks[i][1] <= eta * blocks[i + 1][0] for i in range(len(blocks) - 1)))

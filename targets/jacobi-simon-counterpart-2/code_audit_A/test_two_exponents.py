"""Theorem 1 for A = (2-x)^4 (2+x)^2 (mu_+ = 4, mu_- = 2): u = 2(p-1)+q, v = 2(p-1)-q with different decay,
   u oscillating slowly (differences in l^2, not of bounded variation)."""
import numpy as np
from jacobi_lib import *

A = weight([(2, 4), (-2, 2)])
L = 160000
n = np.arange(1, L + 1).astype(float)
cut = (2500, 10000, 40000, 160000)
for (s, t, beta) in ((0.20, 0.30, 0.0), (0.20, 0.30, 0.6), (0.30, 0.22, 0.0), (0.14, 0.30, 0.0), (0.30, 0.22, 0.6)):
    osc = np.cos(n ** beta) if beta else 1.0
    u, v = 0.5 * n ** (-s) * osc, 0.5 * n ** (-t) * (np.sin(n ** beta) if beta else 1.0)
    p, q = 1 + (u + v) / 4, (u - v) / 2
    H = [H_two_sided(A, p[:m], q[:m]) for m in cut]
    inc = np.diff(H)
    pred = 'finite' if 6 * s > 1 and 4 * t > 1 else 'infinite'
    print(f'u ~ n^-{s}, v ~ n^-{t}, slow phase n^{beta}: H = ' + ' '.join(f'{h:.4f}' for h in H)
          + ' | ratios of increments ' + ' '.join(f'{b / a:.3f}' for a, b in zip(inc[:-1], inc[1:])) + f' | predicted {pred}'
          + f' (ratios -> 4^(1-min(6s,4t)) = {4 ** (1 - min(6 * s, 4 * t)):.3f})')

print('v = 0, u = 0.5 n^-s (only the edge 2 moves), and u = 0, v = 0.5 n^-t (only the edge -2 moves)')
for (s, t) in ((0.14, None), (0.19, None), (None, 0.22), (None, 0.28)):
    u = 0.5 * n ** (-s) if s else 0 * n
    v = 0.5 * n ** (-t) if t else 0 * n
    p, q = 1 + (u + v) / 4, (u - v) / 2
    H = [H_two_sided(A, p[:m], q[:m]) for m in cut]
    inc = np.diff(H)
    e = 6 * s if s else 4 * t
    print(f'u exponent {s}, v exponent {t}: H = ' + ' '.join(f'{h:.5f}' for h in H) + ' | ratios '
          + ' '.join(f'{b / a:.4f}' for a, b in zip(inc[:-1], inc[1:])) + f' | expected {4 ** (1 - e):.4f}')

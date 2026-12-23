"""Degree 5 (evidence only): Theorem 1 with parity gives N <= 9. Largest N found near separable harmonics and by hill climbing."""
import numpy as np, sys
import check_components as cc
rng = np.random.default_rng(11)
n = 5
P = cc.basis(n)
B = np.array([P[m] * np.cos(m * cc.ph) for m in range(n + 1)] + [P[m] * np.sin(m * cc.ph) for m in range(1, n + 1)])
B /= np.sqrt(np.mean(B ** 2, axis=1))[:, None]
best = {}
for m in (2, 3):
    for eps in (0.3, 0.15, 0.07):
        r = 0
        for _ in range(60):
            c = eps * rng.normal(size=2 * n + 1) / np.sqrt(2 * n + 1); c[m] += 1
            N, L = cc.nodal(c @ B); r = max(r, N)
        best[(m, eps)] = r
print('n = 5: max N near P_5^m cos(m phi):', best)
top = 0
for start in range(6):
    c = rng.normal(size=2 * n + 1); N, L = cc.nodal(c @ B)
    for it in range(120):
        d = c + 0.35 * np.linalg.norm(c) * rng.normal(size=2 * n + 1) / np.sqrt(2 * n + 1); M, L = cc.nodal(d @ B)
        if M >= N: c, N = d, M
    top = max(top, N)
print('n = 5: hill climbing, max N =', top)

# Curated by Paata Ivanisvili
"""Sanity checks in floating point (evidence only, not part of any proof).
1. One-dimensional Gauss space: the dual inequality |m|^q + E|b|^q <= E|g|^q, g = m + x b - b', for random bounded g (q = 6, 8).
2. The odd minimiser of the Gaussian ratio R_p = E|phi'|^p / E|phi|^p by nonlinear inverse iteration; R_p crosses 1 near p = 1.1156.
3. The cube: E|f|^p - |Ef|^p <= (pi/2)^(4-3p) E|grad f|^p for 1 < p <= 4/3 (Theorem 2), random f on {-1,1}^n and functions of the Hamming weight.
"""
import numpy as np
from scipy.integrate import cumulative_trapezoid as ct
from scipy.special import gammaln

rng = np.random.default_rng(3)
print("Curated by Paata Ivanisvili\nOutput of numerics.py")
# 1
x = np.linspace(-9, 9, 72001)
w = np.exp(-x * x / 2) / np.sqrt(2 * np.pi)
E = lambda h: np.trapezoid(h * w, x)
for q in (6, 8):
    worst = 0.0
    for it in range(400):
        c = rng.standard_normal(6) * 2.0 ** -np.arange(6) * rng.choice([0, 1], 6)
        g = np.tanh(np.polyval(c, x / rng.uniform(0.5, 3)) * rng.uniform(0.2, 5)) + rng.choice([0, 1]) * rng.standard_normal()
        if it % 4 == 0:
            g = np.clip(x + rng.normal() * (it % 8 == 0), -rng.uniform(1, 6), rng.uniform(1, 6))
        m = E(g)
        F = ct((g - m) * w, x, initial=0)
        b = np.where(x > 0, F[-1] - F, -F) / w          # e^{x^2/2} int_x^infty (g-m) e^{-y^2/2} dy
        b[np.abs(x) > 6.5] = 0                          # tails: below the accuracy of the quadrature
        worst = max(worst, (abs(m) ** q + E(np.abs(b) ** q)) / E(np.abs(g) ** q))
    print(f"1. q={q}: largest ratio (|m|^q+E|b|^q)/E|g|^q over 400 random g: {worst:.6f}")
# 2
y = np.linspace(0, 9, 90001)
v = np.exp(-y * y / 2) * 2 / np.sqrt(2 * np.pi)
for p in (1.11, 1.1156, 1.12, 8 / 7, 1.2, 4 / 3):
    h = np.exp(-y * y / 4)
    for _ in range(400):
        phi = ct(h, y, initial=0)
        c = ct((phi ** (p - 1) * v)[::-1], -y[::-1], initial=0)[::-1]
        h = np.maximum(c / v, 0) ** (1 / (p - 1))
        h /= h.max()
    phi = ct(h, y, initial=0)
    print(f"2. p={p:.5f}: R_p of the odd critical function = {np.trapezoid(h**p*v, y)/np.trapezoid(phi**p*v, y):.6f}")
# 3
worst = 0.0
for n in range(1, 8):
    N = 1 << n
    idx = np.arange(N)
    for it in range(300):
        f = rng.standard_normal(N) if it % 3 else np.sign(rng.standard_normal(N)) + rng.normal()
        if it % 5 == 0:
            X = 1 - 2 * ((idx[:, None] >> np.arange(n)) & 1)
            f = np.sign(X @ rng.standard_normal(n)) * abs(X @ rng.standard_normal(n)) ** rng.uniform(0, 1)
        gr = np.sqrt(sum(((f - f[idx ^ (1 << j)]) / 2) ** 2 for j in range(n)))
        for p in (1.02, 1.1, 1.2, 1.3, 4 / 3):
            d = (gr ** p).mean()
            if d > 0:
                worst = max(worst, ((np.abs(f) ** p).mean() - abs(f.mean()) ** p) / ((np.pi / 2) ** (4 - 3 * p) * d))
for n in (50, 400, 2000):
    k = np.arange(n + 1)
    lp = gammaln(n + 1) - gammaln(k + 1) - gammaln(n - k + 1) - n * np.log(2)
    P = np.exp(lp)
    for a in np.linspace(0.1, 2, 20):
        for sh in (0, 0.5, 1):
            f = np.clip((2 * k - n) / np.sqrt(n) - sh, -a, a)
            up, dn = np.append(f[1:], f[-1]) - f, f - np.append(f[0], f[:-1])
            gr = np.sqrt((n - k) * up ** 2 + k * dn ** 2) / 2
            for p in (1.02, 1.1, 1.2, 1.3, 4 / 3):
                worst = max(worst, (P @ np.abs(f) ** p - abs(P @ f) ** p) / ((np.pi / 2) ** (4 - 3 * p) * (P @ gr ** p)))
print(f"3. largest ratio of the two sides of Theorem 2 found: {worst:.6f}")

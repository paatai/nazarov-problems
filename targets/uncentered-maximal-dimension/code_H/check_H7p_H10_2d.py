"""Evidence only: Theorem H7' (rotated boxes) and Corollary H10 (discs) in the plane, with the brute-force M_lambda of
check_H7_2d.py (axis-parallel averaging squares).
H7':  f = sum_k a_k 1_{R B_k}, nested boxes B_k, one rotation R; claim int_{theta t}^t D >= kappa_1/(2(1+lam)) t m(t).
H10:  f = phi(|x|_2) staircase or smooth; claim int_{theta t}^t D >= (n lam^2/1728) t m(t), theta = lam/(48 sqrt 3), n = 2."""
import numpy as np
from check_H7_2d import max_lambda, random_nested_boxes

rng = np.random.default_rng(11)
L, N = 3.0, 301
dx = 2 * L / (N - 1)
xs = np.linspace(-L, L, N)
X, Y = np.meshgrid(xs, xs, indexing="ij")


def band_ratio(f, M, theta, const, levels):
    out = []
    for tt in levels:
        if tt <= 0 or tt >= f.max():
            continue
        m_t = np.sum(f > tt) * dx * dx
        if m_t == 0:
            continue
        us = np.linspace(theta * tt, tt, 200)
        D = np.array([np.sum((M > u) & ~(f > u)) * dx * dx for u in us])
        out.append(np.trapezoid(D, us) / (const * tt * m_t))
    return out


worst7, worst10 = np.inf, np.inf
for trial in range(10):
    lam = rng.choice([0.25, 0.5, 0.8])
    theta = lam / 6
    kap = lam * (1 - theta) / 2 - theta
    ang = rng.uniform(0, np.pi / 2)
    Zx = np.cos(ang) * X + np.sin(ang) * Y
    Zy = -np.sin(ang) * X + np.cos(ang) * Y
    K = int(rng.integers(1, 4))
    boxes = random_nested_boxes(K)
    a = rng.uniform(0.2, 1.0, K)
    f = np.zeros_like(X)
    for (lo, hi), ak in zip(boxes, a):
        f += ak * ((Zx > lo[0]) & (Zx < hi[0]) & (Zy > lo[1]) & (Zy < hi[1]))
    M = np.maximum(max_lambda(f, lam, dx, int(2.0 / dx)), f)
    lev = np.cumsum(a)
    r = band_ratio(f, M, theta, kap / (2 * (1 + lam)), np.concatenate([lev - 1e-6, 0.7 * lev]))
    worst7 = min(worst7, min(r))
    print(f"H7'  trial {trial} lam={lam:.2f} angle={ang:.2f} K={K}: min ratio {min(r):.2f}", flush=True)

for trial in range(8):
    lam = rng.choice([0.25, 0.5, 0.8])
    theta = lam / (48 * np.sqrt(3))
    R = np.hypot(X, Y)
    if trial % 2 == 0:
        radii = np.sort(rng.uniform(0.3, 1.5, 3))[::-1]
        a = rng.uniform(0.2, 1.0, 3)
        f = sum(ak * (R < rk) for rk, ak in zip(radii, a))
        lev = np.cumsum(a)
    else:
        f = np.maximum(0, 1 - R ** 2) ** rng.uniform(0.3, 3)
        lev = np.array([0.2, 0.5, 0.8, 0.95])
    M = np.maximum(max_lambda(f, lam, dx, int(2.0 / dx)), f)
    r = band_ratio(f, M, theta, 2 * lam ** 2 / 1728, np.concatenate([lev - 1e-6, 0.7 * lev]))
    worst10 = min(worst10, min(r))
    print(f"H10  trial {trial} lam={lam:.2f}: min ratio {min(r):.1f}", flush=True)

print(f"minimum ratios: H7' {worst7:.2f}, H10 {worst10:.1f} (both claimed >= 1)")

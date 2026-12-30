# Curated by Paata Ivanisvili
# Numerical test of A1 (evidence only): ratio |s-c| / (C_d * mean width) for random convex polytopes, d = 2, 3, and cones.
import numpy as np
from scipy.spatial import ConvexHull, Delaunay
rng = np.random.default_rng(1)

def centroid(P):
    T = Delaunay(P)
    S = P[T.simplices]
    vol = np.abs(np.linalg.det(S[:, 1:] - S[:, :1]))
    return (vol[:, None] * S.mean(axis=1)).sum(0) / vol.sum()

def dirs(d, m):
    if d == 2:
        t = (np.arange(m) + .5) * 2 * np.pi / m
        return np.c_[np.cos(t), np.sin(t)], np.full(m, 1 / m)
    # product Gauss-Legendre x trapezoid rule on S^2
    n = int(np.sqrt(m / 2))
    x, w = np.polynomial.legendre.leggauss(n)
    p = (np.arange(2 * n) + .5) * np.pi / n
    X, Ph = np.meshgrid(x, p, indexing='ij')
    W = np.repeat(w[:, None], 2 * n, axis=1) / (2 * 2 * n)
    r = np.sqrt(1 - X ** 2)
    return np.c_[(r * np.cos(Ph)).ravel(), (r * np.sin(Ph)).ravel(), X.ravel()], W.ravel()

for d, m in ((2, 20000), (3, 20000)):
    U, W = dirs(d, m)
    gam = {2: 2 / np.pi, 3: .5}[d]
    C = (d - 1) / (2 * (d + 1) * gam)
    best = 0
    for it in range(3000):
        k = rng.integers(d + 1, 12)
        P = rng.normal(size=(k, d)) * np.exp(rng.normal(size=d) * 1.5)
        if it % 3 == 0:                      # cone-like bodies
            P[:, 0] = (rng.random(k) < .3) + .05 * rng.random(k)
        try:
            c = centroid(P)
        except Exception:
            continue
        h = (U @ P.T).max(1)
        s = d * (W * h) @ U
        wbar = 2 * W @ h
        best = max(best, np.linalg.norm(s - c) / (C * wbar))
    print('d', d, 'max ratio over random polytopes', round(best, 5))
    for eps in (.3, .1, .03, .01):           # thin cones over a small base
        if d == 2:
            P = np.array([[0, 0], [1, eps], [1, -eps]])
        else:
            a = np.arange(200) * 2 * np.pi / 200
            P = np.r_[[[0, 0, 0]], np.c_[np.ones(200), eps * np.cos(a), eps * np.sin(a)]]
        c = np.zeros(d); c[0] = d / (d + 1)
        h = (U @ P.T).max(1)
        print('   cone eps', eps, 'ratio', round(np.linalg.norm(d * (W * h) @ U - c) / (C * 2 * W @ h), 5))

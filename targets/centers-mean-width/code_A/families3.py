"""Mean-width ratio |c(K) - c(dK)| / wbar(K) in R^3 for explicit families and random polytopes (evidence for C1, C4)."""
import numpy as np
from scipy.spatial import ConvexHull
from poly3 import volume_centroid, boundary_centroid, mean_width, width

D3 = 1 - np.sqrt(2 / 3)
M3 = 2 * D3


def ratios(P):
    c, _ = volume_centroid(P)
    cb, _ = boundary_centroid(P)
    v = c - cb
    dist = np.linalg.norm(v)
    u = v / dist if dist > 0 else np.array([1.0, 0, 0])
    return dist / mean_width(P), dist / width(P, u)


def mrty(eps, b):
    # K_eps = {0<=t<=1, |y| <= eps*l(t), 0 <= z <= eps^2 t},  l(t) = (1-t) + b t
    V = [(0, s * eps, 0) for s in (-1, 1)] + [(1, s * eps * b, z) for s in (-1, 1) for z in (0, eps**2)]
    return np.array(V, float)


def cone(eps, m=200):
    th = 2 * np.pi * np.arange(m) / m
    base = np.stack([np.ones(m), eps * np.cos(th), eps * np.sin(th)], 1)
    return np.vstack([[0, 0, 0], base])


def double_cone(eps, beta, m=200):
    th = 2 * np.pi * np.arange(m) / m
    mid = np.stack([beta * np.ones(m), eps * np.cos(th), eps * np.sin(th)], 1)
    return np.vstack([[0, 0, 0], [1, 0, 0], mid])


if __name__ == "__main__":
    bstar = (np.sqrt(3) - np.sqrt(2)) / (2 * np.sqrt(2) - np.sqrt(3))
    print(f"D_3 = {D3:.9f},  2 D_3 = {M3:.9f},  optimal l(t) = (1-t) + b t with b = {bstar:.9f}")
    for eps in [1e-1, 1e-2, 1e-3]:
        mw, wr = ratios(mrty(eps, bstar))
        print(f"MRTY family eps={eps:g}:  |c-c_d|/wbar = {mw:.9f}   |c-c_d|/w(u) = {wr:.9f}")
    for eps in [1e-1, 1e-2, 1e-3]:
        mw, wr = ratios(cone(eps))
        print(f"thin cone eps={eps:g}:  |c-c_d|/wbar = {mw:.6f}  (limit 1/6 = {1/6:.6f})")
    for beta in [0.0, 0.25, 0.5]:
        P = double_cone(1e-3, beta) if beta > 0 else cone(1e-3)
        mw, wr = ratios(P)
        print(f"thin double cone beta={beta}:  |c-c_d|/wbar = {mw:.6f}  (formula |2beta-1|/6 = {abs(2*beta-1)/6:.6f})")
    # simplices: random search over tetrahedra
    rng = np.random.default_rng(0)
    best = 0
    for _ in range(20000):
        P = rng.normal(size=(4, 3)) * np.exp(rng.normal(size=(1, 3)) * 2)
        try:
            mw, _ = ratios(P)
        except Exception:
            continue
        best = max(best, mw)
    print(f"random tetrahedra (20000, anisotropic scalings): max |c-c_d|/wbar = {best:.6f}")
    # random polytopes, anisotropic
    best_mw, best_w = 0, 0
    for _ in range(4000):
        k = rng.integers(5, 14)
        P = rng.normal(size=(k, 3)) * np.exp(rng.normal(size=(1, 3)) * 2)
        try:
            P = P[ConvexHull(P).vertices]
            mw, wr = ratios(P)
        except Exception:
            continue
        best_mw, best_w = max(best_mw, mw), max(best_w, wr)
    print(f"random polytopes (4000): max |c-c_d|/wbar = {best_mw:.6f} (<= 2D_3 = {M3:.6f}?),"
          f"  max |c-c_d|/w(u) = {best_w:.6f} (<= D_3 = {D3:.6f}?)")

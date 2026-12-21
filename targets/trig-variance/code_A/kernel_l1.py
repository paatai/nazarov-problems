"""L^1 norms of the normalized kernel K_L(x) = D^{-1} sum_{k in Lambda_L} e^{i k.x} on [-pi, pi]^m.

cube |k|_inf <= L: product of 1D normalized Dirichlet kernels (1D integral by a fine midpoint rule);
ball |k| <= L: Riemann sum of |sum e^{ik.x}| on an FFT grid of n_g points per axis.
Prints ||K_L||_1 and the normalizations predicted by section 8 of constructor_A.md:
  cube: ||K_L||_1 / (log L / L)^m  and the proved bound (2 pi (1 + log(2L+1)) / (2L+1))^m;
  ball: ||K_L||_1 * L^{(m+1)/2}.
"""

import numpy as np


def cube_1d_l1(L, pts_per_lobe=200):
    n = pts_per_lobe * (2 * L + 1)
    th = (np.arange(n) + 0.5) * (2 * np.pi / n) - np.pi
    d = np.sin((L + 0.5) * th) / ((2 * L + 1) * np.sin(th / 2))
    return np.abs(d).sum() * (2 * np.pi / n)


def ball_l1(L, m, ng):
    r = np.arange(-L, L + 1)
    grids = np.meshgrid(*([r] * m), indexing="ij")
    mask = sum(g ** 2 for g in grids) <= L * L
    D = int(mask.sum())
    G = np.zeros((ng,) * m, dtype=np.complex128)
    idx = tuple(g[mask] % ng for g in grids)
    G[idx] = 1.0
    vals = np.fft.ifftn(G) * ng ** m
    l1 = np.abs(vals).sum() * (2 * np.pi / ng) ** m
    return l1 / D, D


if __name__ == "__main__":
    print("== cube cutoff (NS16), m = 2 and m = 3")
    print(f"{'L':>5} {'||K||_1 m=2':>14} {'/(logL/L)^2':>12} {'bound m=2':>12} {'L^2||K||_1':>11} {'||K||_1 m=3':>13} {'/(logL/L)^3':>12}")
    for L in (4, 8, 16, 32, 64, 128, 256, 512, 1024):
        a = cube_1d_l1(L)
        k2, k3 = a ** 2, a ** 3
        b2 = (2 * np.pi * (1 + np.log(2 * L + 1)) / (2 * L + 1)) ** 2
        print(f"{L:5d} {k2:14.6e} {k2 / (np.log(L) / L) ** 2:12.4f} {b2:12.4e} {L**2 * k2:11.4f} {k3:13.6e} {k3 / (np.log(L) / L) ** 3:12.4f}")
    print("== ball cutoff, m = 2 (grid ng = 8L and 16L)")
    print(f"{'L':>5} {'D':>7} {'||K||_1 (8L)':>13} {'||K||_1 (16L)':>14} {'L^1.5*||K||_1':>14} {'L^2||K||_1':>11}")
    for L in (4, 8, 16, 32, 64, 128, 256):
        a, D = ball_l1(L, 2, 8 * L)
        b = ball_l1(L, 2, 16 * L)[0] if L <= 128 else float("nan")
        best = b if L <= 128 else a
        print(f"{L:5d} {D:7d} {a:13.6e} {b:14.6e} {best * L ** 1.5:14.4f} {best * L ** 2:11.4f}")
    print("== ball cutoff, m = 3 (grid ng = 8L)")
    print(f"{'L':>5} {'D':>8} {'||K||_1':>13} {'L^2*||K||_1':>12} {'L^3||K||_1':>11}")
    for L in (4, 8, 16, 32):
        a, D = ball_l1(L, 3, 8 * L)
        print(f"{L:5d} {D:8d} {a:13.6e} {a * L ** 2:12.4f} {a * L ** 3:11.4f}")

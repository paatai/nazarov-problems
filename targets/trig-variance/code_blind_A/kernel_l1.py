"""Numerical evidence (not proof) for the kernel bounds of claim T2.

||K_L||_1 = int_{[-pi,pi]^m} |K_L(x)| dx with K_L(x) = D^{-1} sum_{k in Lambda_L} e^{i k.x}.
  cube: exact product formula ||K_L||_1 = (int_{-pi}^{pi} |D_L| / (2L+1))^m, D_L = Dirichlet kernel,
        1-D integral computed between consecutive zeros with Gauss-Legendre;
  ball: K_L sampled on an N^m grid by FFT, Riemann sum of |K_L| (N = 8L; one N = 16L control per m).
Printed: L^m ||K_L||_1 / (1 + log L)^m for the cube and L^{(m+1)/2} ||K_L||_1 for the ball.

Usage: nice -n 10 python3 kernel_l1.py
"""
import os
os.environ.setdefault("OMP_NUM_THREADS", "2")
import numpy as np


def dirichlet_l1(L, nodes=64):
    """int_{-pi}^{pi} |sin((L+1/2) t) / sin(t/2)| dt."""
    x, wts = np.polynomial.legendre.leggauss(nodes)
    z = 2 * np.pi * np.arange(0, L + 1) / (2 * L + 1)
    edges = np.append(z, np.pi)
    a, b = edges[:-1], edges[1:]
    t = (a[:, None] + b[:, None]) / 2 + (b - a)[:, None] / 2 * x[None]
    t = np.where(t == 0, 1e-300, t)
    f = np.abs(np.sin((L + 0.5) * t) / np.sin(t / 2))
    f = np.where(t < 1e-200, 2 * L + 1, f)
    return 2 * ((b - a) / 2 * (f @ wts)).sum()


def ball_l1(m, L, N=None):
    N = N or 8 * L
    a = np.zeros((N,) * m)
    r = np.arange(-L, L + 1)
    grids = np.meshgrid(*([r] * m), indexing="ij")
    mask = sum(g ** 2 for g in grids) <= L * L
    idx = tuple(g[mask] % N for g in grids)
    np.add.at(a, idx, 1.0)
    D = int(mask.sum())
    K = np.fft.ifftn(a).real * N ** m / D
    return (2 * np.pi / N) ** m * np.abs(K).sum(), D


if __name__ == "__main__":
    print("cube: L^m ||K_L||_1 / (1+log L)^m   (claim T2(a): bounded)")
    print("     L      m=2        m=3       (1-D Lebesgue constant l_L / log L)")
    for L in [1, 2, 4, 8, 16, 32, 64, 128, 256, 1024, 4096, 16384]:
        one = dirichlet_l1(L) / (2 * L + 1)
        lebesgue = dirichlet_l1(L) / (2 * np.pi)
        print(f"{L:6d}  {(L*one)**2/(1+np.log(L))**2:9.4f}  {(L*one)**3/(1+np.log(L))**3:9.4f}     "
              f"{lebesgue/max(np.log(L),1e-9) if L>1 else float('nan'):7.4f}")
    print("  (l_L ~ (4/pi^2) log L, 4/pi^2 = %.4f)" % (4 / np.pi ** 2))

    print("\nball: L^{(m+1)/2} ||K_L||_1   (claim T2(b): bounded)")
    for m, Ls in [(2, [1, 2, 4, 8, 16, 32, 64, 128, 256]), (3, [1, 2, 4, 8, 12, 16, 24, 32])]:
        print(f"  m={m}")
        for L in Ls:
            v, D = ball_l1(m, L)
            print(f"    L={L:4d}  D={D:8d}  ||K_L||_1={v:9.5f}   L^((m+1)/2)||K_L||_1={L**((m+1)/2)*v:8.4f}")
        Lc = Ls[-3]
        v8, _ = ball_l1(m, Lc)
        v16, _ = ball_l1(m, Lc, N=16 * Lc)
        print(f"    resolution control at L={Lc}: N=8L -> {v8:.5f}, N=16L -> {v16:.5f}")

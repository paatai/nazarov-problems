"""Kernel L^1 norms ||K_L||_1 = int_{[-pi,pi]^m} |K_L(x)| dx (audit code, independent of code_A).

Cube: K_L is a product of normalized Dirichlet kernels d_L; int |d_L| is computed to ~1e-12 by Gauss-Legendre on each
interval between consecutive zeros 2 pi j/(2L+1). Compared with Lemma 9.1's bound (2 pi (1+log(2L+1))/(2L+1))^m.
Ball: Riemann sums of |sum_{|k|<=L} e^{ik.x}| on an N^m grid (N = 8L, 16L, 32L where memory allows), divided by D.
"""
import numpy as np


def dirichlet_l1(L, nodes=24):
    x, w = np.polynomial.legendre.leggauss(nodes)
    zeros = 2 * np.pi * np.arange(0, L + 1) / (2 * L + 1)
    edges = np.concatenate([zeros, [np.pi]])
    total = 0.0
    for a, b in zip(edges[:-1], edges[1:]):
        if b <= a:
            continue
        t = 0.5 * (b - a) * x + 0.5 * (b + a)
        d = np.sin((2 * L + 1) * t / 2) / ((2 * L + 1) * np.sin(t / 2))
        total += np.sum(w * np.abs(d)) * 0.5 * (b - a)
    return 2 * total


def ball_l1(L, m, N):
    r = np.arange(-L, L + 1)
    grids = np.meshgrid(*([r] * m), indexing="ij")
    K = np.stack([g.ravel() for g in grids], 1)
    K = K[(K ** 2).sum(1) <= L * L]
    D = len(K)
    A = np.zeros((N,) * m, dtype=complex)
    np.add.at(A, tuple((K[:, j] % N) for j in range(m)), 1.0)
    vals = np.abs(np.fft.ifftn(A)) * N ** m
    return vals.mean() * (2 * np.pi) ** m / D


if __name__ == "__main__":
    out = ["== cube: L^m ||K_L||_1 (exact quadrature) and Lemma 9.1 bound; m = 2 and 3"]
    for L in (4, 8, 16, 32, 64, 128, 256, 512, 1024):
        I = dirichlet_l1(L)
        b = 2 * np.pi * (1 + np.log(2 * L + 1)) / (2 * L + 1)
        out.append(f"L={L:5d} m=2: L^2||K||_1={L**2 * I**2:8.2f} (bound {L**2 * b**2:8.2f})   m=3: L^3||K||_1/log^3 L={L**3 * I**3 / np.log(L)**3:7.2f} "
                   f"(bound {L**3 * b**3 / np.log(L)**3:7.2f}); (4/pi)^m: {(4 / np.pi)**2:.3f}, {(4 / np.pi)**3:.3f}")
    out.append("== ball m = 2: L^{3/2} ||K_L||_1 at grid sizes N = 8L, 16L, 32L")
    for L in (4, 8, 16, 32, 64, 128, 256):
        vals = []
        for g in (8, 16, 32):
            N = g * L
            if N > 4096:
                vals.append("   -   ")
                continue
            vals.append(f"{L**1.5 * ball_l1(L, 2, N):7.3f}")
        out.append(f"L={L:4d}: " + " ".join(vals))
    out.append("== ball m = 3: L^2 ||K_L||_1 at grid sizes N = 8L, 16L")
    for L in (4, 8, 16):
        vals = []
        for g in (8, 16):
            N = g * L
            if N > 256:
                vals.append("   -   ")
                continue
            vals.append(f"{L**2 * ball_l1(L, 3, N):8.3f}")
        out.append(f"L={L:4d}: " + " ".join(vals))
    text = "\n".join(out)
    print(text)
    open("out/kernel_l1_audit.txt", "w").write(text + "\n")

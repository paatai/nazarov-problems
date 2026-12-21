"""Audit numerics (evidence only): tail ratio of Prop. 3.4 on the flat T^2 = R^2 / 2 pi Z^2 with V = 0 (c = 1), to larger lambda
than torus_potential.py allows. chi_lambda(0, y) = (4 pi^2)^-1 sum_{|k|^2 + 1 <= lambda^2} e^{-ik.y}, evaluated by FFT.
Prints max over r in [1/lambda, 1] of r lambda^-1 int_{d(0,y) > r/2} |chi_lambda(0,y)|^2 dy, with the maximizing r * lambda.
"""
import numpy as np

for lam in [8, 16, 28, 32, 64, 128]:
    N = max(256, 8 * lam)
    K = int(lam) + 1
    A = np.zeros((N, N))
    for a in range(-K, K + 1):
        for b in range(-K, K + 1):
            if a * a + b * b + 1 <= lam * lam:
                A[a % N, b % N] = 1.0
    chi = np.fft.fft2(A).real / (4 * np.pi ** 2)
    g = 2 * np.pi * np.arange(N) / N
    d1 = np.minimum(g, 2 * np.pi - g)
    d = np.sqrt(d1[:, None] ** 2 + d1[None, :] ** 2)
    sq = chi ** 2 * (2 * np.pi / N) ** 2
    order = np.argsort(d, axis=None)
    ds = d.ravel()[order]
    tail = np.cumsum(sq.ravel()[order][::-1])[::-1]
    best, rbest = 0.0, 0.0
    for r in np.geomspace(1.0 / lam, 1.0, 60):
        i = np.searchsorted(ds, r / 2, side="right")
        val = r * tail[i] / lam
        if val > best:
            best, rbest = val, r
    print(f"lambda={lam:4d}  N={N:5d}  tail_ratio={best:.4f}  at r*lambda={rbest * lam:.2f}  "
          f"(check: int|chi|^2 / chi(0,0) = {np.sum(sq) / chi[0, 0]:.6f})")

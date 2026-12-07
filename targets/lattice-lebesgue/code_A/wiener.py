"""Wiener norm ||A|| = int_{T^2} |sum_{k in A} e(k.x)| dx for finite A in Z^2, via FFT on an M x M grid.

The grid mean of |F| is a Riemann sum for the integral; we report the values for M and 2M as an error check.
"""
import numpy as np


def grid_values(mask, M):
    """mask: 2D 0/1 array indexed by (k1 - o1, k2 - o2); returns F on the M x M grid (up to a unimodular factor)."""
    a = np.zeros((M, M), dtype=np.complex128)
    s1, s2 = mask.shape
    assert s1 <= M and s2 <= M
    a[:s1, :s2] = mask
    return np.fft.ifft2(a) * (M * M)


def wiener_norm(mask, M=None):
    s = max(mask.shape)
    if M is None:
        M = 8 * s
    return float(np.mean(np.abs(grid_values(mask, M))))


def wiener_norm_checked(mask, factor=8):
    s = max(mask.shape)
    v1 = wiener_norm(mask, factor * s)
    v2 = wiener_norm(mask, 2 * factor * s)
    return v2, abs(v2 - v1)


def dirichlet_1d_norm(n, M=None):
    m = np.ones((n, 1))
    return wiener_norm(m, M if M is not None else 64 * n)


if __name__ == "__main__":
    for N in [8, 16, 32, 64]:
        sq = np.ones((N, N))
        v, err = wiener_norm_checked(sq)
        d = dirichlet_1d_norm(N)
        print(f"N={N}: ||[0,N)^2|| = {v:.5f} (grid change {err:.1e}); ||D_N||^2 = {d*d:.5f}; "
              f"(4/pi^2 ln N)^2 = {(4/np.pi**2*np.log(N))**2:.4f}")

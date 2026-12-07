"""Shared helpers for audit-2 numerics (evidence only).

Hermite functions h_n(x) = (2 pi)^{1/4} psi_n(sqrt(2 pi) x), orthonormal in L^2(R), with
hat h_n = (-i)^n h_n for hat f(xi) = int f(x) e^{-2 pi i x xi} dx.
"""
import os

os.environ.setdefault("OMP_NUM_THREADS", "2")
os.environ.setdefault("OPENBLAS_NUM_THREADS", "2")
import numpy as np
import scipy.linalg as sla


def hermite_matrix(N, x):
    """Return H with H[n, j] = h_n(x_j), n < N (stable three-term recurrence)."""
    y = np.sqrt(2 * np.pi) * np.asarray(x, dtype=float)
    H = np.zeros((N, y.size))
    H[0] = np.pi ** (-0.25) * np.exp(-y * y / 2)
    if N > 1:
        H[1] = np.sqrt(2.0) * y * H[0]
    for n in range(1, N - 1):
        H[n + 1] = np.sqrt(2.0 / (n + 1)) * y * H[n] - np.sqrt(n / (n + 1)) * H[n - 1]
    return H * (2 * np.pi) ** 0.25


def phase(N):
    """Diagonal of D with hat h_n = (-i)^n h_n."""
    return (-1j) ** np.arange(N)


def grid_for(N, pad=4.0, dx=0.004):
    L = np.sqrt((2 * N + 1) / (2 * np.pi)) + pad
    x = np.arange(-L, L + dx / 2, dx)
    return x, dx


def weight_gram(H, w, dx):
    """G[n,k] = int w h_n h_k dx (trapezoid on a fine grid; integrand negligible at ends)."""
    return (H * (w * dx)) @ H.T


def fourier_side(G, N):
    """Gram of c -> int V |hat u|^2 from the real Gram G of int V |u|^2: D^* G D (real for even V)."""
    d = phase(N)
    M = (np.conj(d)[:, None] * G) * d[None, :]
    return M.real if np.abs(M.imag).max() < 1e-9 * max(1.0, np.abs(M.real).max()) else M


def parallel_sum(A, B):
    """A:B = (A^{-1}+B^{-1})^{-1} for SPD A, B (stable via whitening by A)."""
    L = np.linalg.cholesky(A)
    Li = sla.solve_triangular(L, np.eye(A.shape[0]), lower=True)
    Bt = Li @ B @ Li.T
    Bt = (Bt + Bt.T) / 2
    lam, Q = np.linalg.eigh(Bt)
    lam = np.clip(lam, 0, None)
    Z = L @ Q
    return (Z * (lam / (1 + lam))) @ Z.T


def gen_eig_extremes(P, G):
    """min and max of c^*Pc / c^*Gc (G SPD)."""
    P = (P + P.conj().T) / 2
    G = (G + G.conj().T) / 2
    ev = sla.eigh(P, G, eigvals_only=True)
    return ev.min(), ev.max()


def kns_example(p, a, R):
    """KNS example sequence sign(j) (p a |j| / 2)^{1/p}, all points with |.| <= R."""
    jmax = int(np.ceil(2 * R ** p / (p * a))) + 2
    j = np.arange(-jmax, jmax + 1)
    pts = np.sign(j) * (p * a * np.abs(j) / 2) ** (1.0 / p)
    return pts[np.abs(pts) <= R]

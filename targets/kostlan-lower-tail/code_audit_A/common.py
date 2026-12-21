"""Shared helpers for the hostile audit A of constructor_A.md (kostlan-lower-tail).

Curated by Paata Ivanisvili. Independent re-implementation (does not import code_A).
"""
import math
import numpy as np


def h(u):
    """exp(-1/u) for u > 0, 0 otherwise (flat at 0)."""
    u = np.asarray(u, dtype=float)
    out = np.zeros_like(u)
    pos = u > 0
    out[pos] = np.exp(-1.0 / u[pos])
    return out


def chi(t):
    """C^infinity cut-off: 1 on [0,1], 0 on [4,inf)."""
    t = np.asarray(t, dtype=float)
    a = h((4.0 - t) / 3.0)
    b = h((t - 1.0) / 3.0)
    return a / (a + b)


def sample_gamma_std(rng, N, d):
    """N samples of a standard complex Gaussian vector in C^d (E|z_i|^2 = 1)."""
    return (rng.normal(size=(N, d)) + 1j * rng.normal(size=(N, d))) / math.sqrt(2.0)


def top_eigvec(z):
    """Unit top eigenvector of M(z) = Re z Re z^T + Im z Im z^T, batch z of shape (N, d)."""
    a, b = z.real, z.imag
    M = a[:, :, None] * a[:, None, :] + b[:, :, None] * b[:, None, :]
    w, v = np.linalg.eigh(M)
    return v[:, :, -1], w


def sample_tilted(rng, n, c, N):
    """Samples z from the tilted law |c.z|^{2n} dgamma / n! for a unit vector c in R^d.
    Returns z (N,d), w = c.z (N,), zeta = z - w c (N,d)."""
    d = c.shape[0]
    R2 = rng.gamma(n + 1, 1.0, size=N)
    th = rng.uniform(0, 2 * np.pi, size=N)
    w = np.sqrt(R2) * np.exp(1j * th)
    g = sample_gamma_std(rng, N, d)
    zeta = g - np.outer(g @ c, c)  # project to the complexification of c^perp
    z = np.outer(w, c) + zeta
    return z, w, zeta


def proj_angle(x, y):
    """Projective angle between nonzero real vectors (rows broadcast)."""
    x = np.asarray(x, float)
    y = np.asarray(y, float)
    cs = np.abs(np.sum(x * y, axis=-1)) / (np.linalg.norm(x, axis=-1) * np.linalg.norm(y, axis=-1))
    return np.arccos(np.clip(cs, 0.0, 1.0))


def kappa(x, ell, n, r):
    """kappa_x(z) = n (1 - (xhat . ell)^2) / r^2 for unit ell (batch)."""
    xh = x / np.linalg.norm(x)
    return n * (1.0 - (ell @ xh) ** 2) / r ** 2

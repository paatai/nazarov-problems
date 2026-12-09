"""Shared tools: real orthonormal spherical harmonics, S^2 quadrature, great circles, perimeters.

Conventions: dsigma = surface measure on S^2 (total 4 pi); basis Y_{nm} orthonormal in L^2(dsigma).
Great circle C_u: gamma_u(t) = cos t e1(u) + sin t e2(u), t in [0, 2pi), unit speed.
per_rho(u) = int_0^{2pi} sqrt(rho^2 + (d/dt rho(gamma_u(t)))^2) dt.
"""
import numpy as np
from scipy.special import sph_harm_y, eval_legendre
from numpy.polynomial.legendre import leggauss


def real_sh_basis(L, pts, degrees=None):
    """Columns: real orthonormal Y_{nm}, n in degrees (default 0..L), m=-n..n. pts: (N,3) unit vectors."""
    x, y, z = pts[:, 0], pts[:, 1], pts[:, 2]
    th = np.arccos(np.clip(z, -1, 1))
    ph = np.arctan2(y, x)
    if degrees is None:
        degrees = range(L + 1)
    cols, labels = [], []
    for n in degrees:
        for m in range(-n, n + 1):
            Y = sph_harm_y(n, abs(m), th, ph)
            if m == 0:
                v = Y.real
            elif m > 0:
                v = np.sqrt(2) * Y.real
            else:
                v = np.sqrt(2) * Y.imag
            cols.append(v)
            labels.append((n, m))
    return np.array(cols).T, labels


def s2_quadrature(nt, nphi):
    """Gauss-Legendre in z times uniform in phi; exact for polynomials of degree <= min(2nt-1, nphi-1)."""
    z, wz = leggauss(nt)
    ph = 2 * np.pi * np.arange(nphi) / nphi
    Z, PH = np.meshgrid(z, ph, indexing='ij')
    W = np.outer(wz, np.full(nphi, 2 * np.pi / nphi))
    s = np.sqrt(1 - Z ** 2)
    pts = np.stack([s * np.cos(PH), s * np.sin(PH), Z], axis=-1).reshape(-1, 3)
    return pts, W.reshape(-1)


def frame(u):
    """Orthonormal e1, e2 perpendicular to each row of u (N,3)."""
    a = np.where(np.abs(u[:, [0]]) < 0.9, np.array([[1.0, 0, 0]]), np.array([[0, 1.0, 0]]))
    e1 = a - np.sum(a * u, axis=1, keepdims=True) * u
    e1 /= np.linalg.norm(e1, axis=1, keepdims=True)
    e2 = np.cross(u, e1)
    return e1, e2


def circle_points(u, M):
    e1, e2 = frame(u)
    t = 2 * np.pi * np.arange(M) / M
    P = np.cos(t)[None, :, None] * e1[:, None, :] + np.sin(t)[None, :, None] * e2[:, None, :]
    T = -np.sin(t)[None, :, None] * e1[:, None, :] + np.cos(t)[None, :, None] * e2[:, None, :]
    return P, T  # (Nu, M, 3) positions and unit tangents


def fft_deriv(vals, order=1):
    """Spectral t-derivative of samples on a uniform periodic grid along the last axis."""
    M = vals.shape[-1]
    k = np.fft.fftfreq(M, d=1.0 / M)
    if M % 2 == 0:
        k[M // 2] = 0.0
    V = np.fft.fft(vals, axis=-1)
    return np.real(np.fft.ifft(V * (1j * k) ** order, axis=-1))


def legendre_at0(k):
    return eval_legendre(k, 0.0)


def funk_multiplier(k):
    return 2 * np.pi * legendre_at0(k)


def cosine_multiplier(k):
    """C f(u) = (1/2) int_{S^2} |<u,v>| f(v) dv ; multiplier pi * int_{-1}^1 |t| P_k(t) dt."""
    if k % 2:
        return 0.0
    x, w = leggauss(k // 2 + 4)
    t = (x + 1) / 2
    return 2 * np.pi * np.sum((w / 2) * t * eval_legendre(k, t))


def sh_coeffs(vals, Ybasis, W):
    return Ybasis.T @ (W * vals)


def hs_norm(coeffs, labels, s):
    n = np.array([lab[0] for lab in labels], dtype=float)
    return np.sqrt(np.sum((1 + n * (n + 1)) ** s * coeffs ** 2))

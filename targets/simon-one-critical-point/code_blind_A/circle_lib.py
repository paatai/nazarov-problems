# Curated by Paata Ivanisvili
"""Exact local formula for H_W on the circle, W = (1 - cos N(theta - theta0))^m.

H_W(alpha) = -int W log(1 - |f|^2) dm = sum_n h(alpha_n, ..., alpha_{n+M}), M = N m,
h = -W_0 log(1-|alpha_n|^2) + 2 Re sum_{j=1}^M W_{-j} c_{n,j},
c_{n,j} = Taylor coefficients of log(1 + conj(alpha_n) z f_{n+1}).
All functions work on arrays of shape (..., P): periodic sequences of period P
(for finitely supported sequences pad by at least M zeros).
"""
import numpy as np
from math import comb


def weight_coeffs(m, N, theta0):
    """Fourier coefficients W_j, j = 0..N*m, of (1-cos N(theta-theta0))^m (W_{-j} = conj W_j)."""
    p = np.array([1.0])
    for _ in range(m):
        p = np.convolve(p, [-0.5, 1.0, -0.5])
    M = N * m
    W = np.zeros(M + 1, dtype=complex)
    for l in range(m + 1):
        W[N * l] = p[m + l] * np.exp(-1j * l * N * theta0)
    return W


def weight(theta, m, N, theta0):
    return (1 - np.cos(N * (theta - theta0))) ** m


def local_terms(alpha, m, N, theta0):
    alpha = np.asarray(alpha, dtype=complex)
    W = weight_coeffs(m, N, theta0)
    M = N * m
    a = [np.roll(alpha, -i, axis=-1) for i in range(M + 1)]
    # f_{n+1} up to order z^{M-1}
    g = [a[M]] + [np.zeros_like(alpha) for _ in range(M - 1)]
    for i in range(M - 1, 0, -1):
        num = [a[i]] + [g[j - 1] for j in range(1, M)]
        den = [np.ones_like(alpha)] + [np.conj(a[i]) * g[j - 1] for j in range(1, M)]
        q = []
        for j in range(M):
            s = num[j]
            for l in range(1, j + 1):
                s = s - den[l] * q[j - l]
            q.append(s)
        g = q
    u = [np.zeros_like(alpha)] + [np.conj(a[0]) * g[j - 1] for j in range(1, M + 1)]
    c = [np.zeros_like(alpha)]
    for j in range(1, M + 1):
        s = u[j]
        for i in range(1, j):
            s = s - (i / j) * c[i] * u[j - i]
        c.append(s)
    h = -W[0].real * np.log1p(-np.abs(a[0]) ** 2)
    for j in range(1, M + 1):
        h = h + 2 * np.real(np.conj(W[j]) * c[j])
    return h


def H(alpha, m, N=1, theta0=0.0):
    return np.sum(local_terms(alpha, m, N, theta0), axis=-1)


def b0m(alpha, m, N, theta0):
    x = np.asarray(alpha, dtype=complex)
    om = np.exp(-1j * N * theta0)
    for _ in range(m):
        x = np.roll(x, -N, axis=-1) - om * x
    return x


def Nm(alpha, m, N=1, theta0=0.0):
    return np.sum(np.abs(b0m(alpha, m, N, theta0)) ** 2, axis=-1) + np.sum(np.abs(alpha) ** (2 * m + 2), axis=-1)


def scattering(alpha, theta):
    """(b, a) = product of rho^{-1} [[z, alpha],[conj(alpha) z, 1]] applied to (0,1)^T, for finitely supported alpha."""
    z = np.exp(1j * theta)
    b = np.zeros_like(z)
    a = np.ones_like(z)
    for al in np.asarray(alpha)[::-1]:
        r = 1 / np.sqrt(1 - abs(al) ** 2)
        b, a = r * (z * b + al * a), r * (np.conj(al) * z * b + a)
    return b, a


def H_integral(alpha, m, N=1, theta0=0.0, grid=None):
    n = len(alpha)
    G = grid or max(4096, 32 * n)
    th = 2 * np.pi * np.arange(G) / G
    b, a = scattering(alpha, th)
    return np.mean(weight(th, m, N, theta0) * np.log1p(np.abs(b) ** 2))

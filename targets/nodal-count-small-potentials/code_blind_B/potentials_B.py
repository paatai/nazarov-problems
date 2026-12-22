"""Potential of Theorem B and its cluster matrices (illustration, no part of the proof).

K_N(z) = (z1^2 - z2^2)(1 + z3^2 + ... + z3^(2N-2)) = (1 - z3^(2N)) cos(2 phi),  phi = longitude about e_3.
V_0 is the polynomial with great-circle mean K_N: V_0 = g(z3) cos(2 phi) with
g = sum_l b_l / P_l(0) * Pbar_l^2,  b_l = int (1 - z^(2N)) Pbar_l^2 dz,  l = 2,4,...,2N.
Pi_n V_0 Pi_n couples m and m+-2 only (polar axis e_3).
"""
import numpy as np
from numpy.polynomial.legendre import leggauss
import nodal_tools as nt


def pbar2(lmax, z):
    """normalized associated Legendre functions Pbar_l^2(z), l = 0..lmax (zero for l < 2)."""
    s2 = 1 - z * z
    out = np.zeros((lmax + 1, len(z)))
    out[2] = np.sqrt(15.0 / 16.0) * s2
    if lmax >= 3:
        out[3] = np.sqrt(7.0) * z * out[2]
    for l in range(4, lmax + 1):
        A = np.sqrt((4.0 * l * l - 1) / (l * l - 4.0))
        B = np.sqrt(((l - 1.0) ** 2 - 4) / (4.0 * (l - 1.0) ** 2 - 1))
        out[l] = A * (z * out[l - 1] - B * out[l - 2])
    return out


def P0(l):
    p = 1.0
    for i in range(1, l // 2 + 1):
        p *= -(2 * i - 1.0) / (2 * i)
    return p


def g_of(N, z):
    zq, wq = leggauss(4 * N + 20)
    Pq = pbar2(2 * N, zq)
    Pz = pbar2(2 * N, z)
    G = 1 - zq ** (2 * N)
    g = np.zeros_like(z)
    for l in range(2, 2 * N + 1, 2):
        g += (wq * G * Pq[l]).sum() / P0(l) * Pz[l]
    return g


def cluster_matrix(n, N, parity, trig):
    z, w = leggauss(n + N + 10)
    P = nt.legendre_table(n, np.arccos(z), n)
    g = g_of(N, z)
    start = 0 if (parity == 0 and trig == "cos") else (2 if parity == 0 else 1)
    ms = np.arange(start, n + 1, 2)
    al = np.zeros(len(ms))
    be = np.array([0.5 * (w * g * P[m] * P[m + 2]).sum() for m in ms[:-1]])
    if parity == 0 and trig == "cos":
        be[0] *= np.sqrt(2)
    if parity == 1:
        al[0] = (0.5 if trig == "cos" else -0.5) * (w * g * P[1] ** 2).sum()
    return ms, al, be


if __name__ == "__main__":
    # check that the great-circle mean of V_0 is K_N
    rng = np.random.default_rng(0)
    for N in (1, 4, 12, 30):
        err = 0
        s = np.linspace(0, 2 * np.pi, 8 * N + 40, endpoint=False)
        for _ in range(100):
            x = rng.normal(size=3)
            x /= np.linalg.norm(x)
            u = np.cross(x, [0.2, 0.5, -0.7])
            u /= np.linalg.norm(u)
            c = np.cos(s)[:, None] * u + np.sin(s)[:, None] * np.cross(x, u)
            v = g_of(N, c[:, 2]) * np.cos(2 * np.arctan2(c[:, 1], c[:, 0]))
            k = (1 - x[2] ** (2 * N)) * np.cos(2 * np.arctan2(x[1], x[0]))
            err = max(err, abs(v.mean() - k))
        zz = np.linspace(-1, 1, 2001)
        print(f"N={N}: max error of K_V0 = K_N: {err:.1e};  max|V_0| = {abs(g_of(N, zz)).max():.3f}")

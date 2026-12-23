# Curated by Paata Ivanisvili
"""Common functions for the numerical checks of blind_reconstruction_A.md (floating point, evidence only)."""
import numpy as np

XG, WG = np.polynomial.legendre.leggauss(10)


def bump(a, b):
    """even C^infty bump supported in a<|zeta|<b (a<0: |zeta|<b), returns g,g',g''"""
    def g(z):
        sg = np.sign(z) if a >= 0 else 1.; y = np.abs(z) if a >= 0 else z
        u = (2 * y - a - b) / (b - a); ins = np.abs(u) < 1 - 1e-6; d = np.where(ins, 1 - u * u, 1.); e = np.where(ins, np.exp(1 - 1 / d), 0.)
        du = 2 / (b - a); e1 = e * (-2 * u / d ** 2); e2 = e * ((2 * u / d ** 2) ** 2 - 2 / d ** 2 - 8 * u * u / d ** 3)
        return e, e1 * du * sg, e2 * du * du
    return g


def nodes(n, zmax):
    u = np.linspace(0, np.arcsinh(2 * zmax), n + 1); return np.sinh(u) / 2


def r_t(z, T, t, de, g):
    g0, g1, g2 = g(z); l2 = 1 - de * t * g0; p2 = (de * t * g1) ** 2 / (4 * l2); br = l2 - .5 * de * t * z * g1 + T * (.5 * de * t * g2 + 3 * p2)
    return l2 * br * (l2 + T / (1 + T) * (-de * t * z * g1 + (1 + z * z) * p2)) ** -1.5, br

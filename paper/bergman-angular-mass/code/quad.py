"""Polar quadrature on the unit disk (area measure dA, A(D) = pi).

Gauss-Legendre in r on (0, 1) with the Jacobian r, trapezoid (equispaced, half-step offset) in t.
For integrands with kinks (|Re p|, indicators of sectors) the angular rule converges only like O(M^-1) or O(M^-2);
results are evidence, not proofs.
"""
import numpy as np


def disk_grid(nr, nt, r_max=1.0):
    x, w = np.polynomial.legendre.leggauss(nr)
    r = 0.5 * r_max * (x + 1.0)
    wr = 0.5 * r_max * w * r
    t = (np.arange(nt) + 0.5) * (2 * np.pi / nt)
    wt = np.full(nt, 2 * np.pi / nt)
    R, T = np.meshgrid(r, t, indexing="ij")
    W = np.outer(wr, wt)
    z = (R * np.exp(1j * T)).ravel()
    return z, W.ravel()


def powers(z, n, start=1):
    """Matrix Z[j, k] = z_j^(k+start), k = 0..n-start."""
    ks = np.arange(start, n + 1)
    return z[:, None] ** ks[None, :]


def sector_mass(vals, w, eps, center=0.0):
    """Mass of |vals| dA in the open sector {|arg(w) - center| < eps}, and total mass."""
    ang = np.angle(vals * np.exp(-1j * center))
    a = np.abs(vals) * w
    return a[np.abs(ang) < eps].sum(), a.sum()

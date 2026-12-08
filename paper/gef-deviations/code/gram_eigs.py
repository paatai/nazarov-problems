"""Smallest eigenvalue of Gram matrices of normalized Fock-space kernels on square sections of lattices L*Z^2.

Evidence only (Appendix A of the paper); no statement of the paper depends on this script.
The Gram matrix of the points z_1, ..., z_N is K(z_j, z_k) = exp(z_j conj(z_k) - |z_j|^2/2 - |z_k|^2/2), computed in the
overflow-free form exp(-|z_j - z_k|^2/2 + i Im(z_j conj(z_k))). It is the covariance matrix of (F(z_j) e^{-|z_j|^2/2})_j
for the Gaussian entire function F. Finite sections decrease (as n grows) to the bottom of the spectrum of the infinite
Gram operator, so the printed values are upper bounds for the lower Riesz constant of the lattice.
Runs single-threaded in well under a minute.
"""
import os

os.environ.setdefault("OMP_NUM_THREADS", "1")
os.environ.setdefault("OPENBLAS_NUM_THREADS", "1")
os.environ.setdefault("MKL_NUM_THREADS", "1")

import math

import numpy as np
from scipy.linalg import eigh


def eps_L(L2, J=60):
    """Gershgorin constant sum_{m in Z^2, m != 0} exp(-L^2 |m|^2 / 2) = theta(L^2/2)^2 - 1."""
    a = L2 / 2.0
    th = sum(math.exp(-a * j * j) for j in range(-J, J + 1))
    return th * th - 1.0


def gram(L2, n, shift=0j):
    L = math.sqrt(L2)
    j1, j2 = np.meshgrid(np.arange(n), np.arange(n))
    z = (L * (j1 + 1j * j2)).ravel() + shift
    d = z[:, None] - z[None, :]
    return np.exp(-0.5 * np.abs(d) ** 2 + 1j * np.imag(z[:, None] * np.conj(z)[None, :]))


def lam_min(L2, n, shift=0j):
    return eigh(gram(L2, n, shift), eigvals_only=True, subset_by_index=[0, 0])[0]


SIZES = (6, 12, 18, 24, 30, 40)
L2S = (3.0, 3.1, math.pi, 3.17, 3.3, 4.0, 9.0)

print("Smallest eigenvalue of the Gram matrix on an n x n section of L Z^2 (N = n^2 points)")
print("   L^2     1-eps_L   " + "  ".join(f"n={n:<3d}    " for n in SIZES))
for L2 in L2S:
    vals = [lam_min(L2, n) for n in SIZES]
    print(f"  {L2:7.5f}  {1 - eps_L(L2):+8.5f}  " + "  ".join(f"{v: .3e}" for v in vals))

# The spectrum does not depend on a shift of the section (unitary equivalence D Sigma D^*).
v0 = lam_min(3.3, 12)
v1 = lam_min(3.3, 12, complex(0.37, 1.21))
print(f"shift check (L^2 = 3.3, n = 12): {v0:.14f} vs {v1:.14f}")

# Decay at the critical covolume L^2 = pi: local slope of log(lambda_min) against log(n).
a, b = lam_min(math.pi, 30), lam_min(math.pi, 40)
print(f"L^2 = pi: lambda_min(30) = {a:.4e}, lambda_min(40) = {b:.4e}, local exponent = {math.log(a / b) / math.log(40 / 30):.3f}")

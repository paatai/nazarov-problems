"""For a candidate even body rho = sum c_m cos(m phi): compute the Poncelet map on lines,
sigma^{-1}(psi) = psi - 2 arctan r(psi), and report max |sigma^{-4}(theta) + 2 pi - theta|, the
fixed points of sigma^4, and the crossing directions of dK and R_{pi/2} dK.
Usage: python poncelet_check.py coeffs.npy
Evidence only (numerics).
"""
import sys
import numpy as np
from sym_newton import ell_from_coeffs

c = np.load(sys.argv[1])
G = 4096
ell, rr = ell_from_coeffs(c, G)
F = np.fft.rfft(rr) / G
k = np.arange(len(F))


def r_of(x):
    x = np.atleast_1d(x)
    E = np.exp(1j * np.outer(x, k))
    w = np.where(k == 0, 1.0, 2.0)
    return (E * (F * w)).real.sum(axis=1)


th = 2 * np.pi * np.arange(2000) / 2000
x = th.copy()
for _ in range(4):
    x = x - 2 * np.arctan(r_of(x))
dev = x + 2 * np.pi - th
print(f"max |sigma^-4(theta) - theta + 2pi| = {np.max(np.abs(dev)):.3e}")
sg = np.sign(dev)
idx = np.where(sg != np.roll(sg, 1))[0]
print("approximate fixed points of sigma^4 (lines, degrees):", np.round(np.degrees(th[idx]), 2))
r_rot = r_of(th - np.pi / 2)
d = r_of(th) - r_rot
sg = np.sign(d)
idx = np.where(sg != np.roll(sg, 1))[0]
print("lines through dK cap R dK (degrees):", np.round(np.degrees(th[idx]), 2))

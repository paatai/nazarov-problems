"""Independent check of a candidate body rho(phi) = sum c_m cos(m phi).

For each theta, the two points of the boundary on the tangent line L_theta = {<x,u(theta)> = 1}
are found by bracketing + Brent on g(phi) = rho(phi) cos(phi - theta) - 1 (no Poncelet
parametrisation, no symmetry assumption).  Prints max |ell(theta) - ell(theta + 2 pi/s)|,
the size of K vs R_{2pi/s} K, and convexity data.

Usage: python verify_direct.py coeffs.npy s [ntheta]
Evidence only (numerics).
"""
import sys
import numpy as np
from scipy.optimize import brentq

c = np.load(sys.argv[1])
s = int(sys.argv[2])
nth = int(sys.argv[3]) if len(sys.argv) > 3 else 720
m = np.arange(len(c))


def rho(phi):
    return float(np.cos(m * phi) @ c)


def P(phi):
    r = rho(phi)
    return np.array([r * np.cos(phi), r * np.sin(phi)])


def chord(theta):
    g = lambda ph: rho(ph) * np.cos(ph - theta) - 1.0
    a = brentq(g, theta - np.pi / 2 + 1e-9, theta, xtol=1e-16, rtol=1e-15, maxiter=200)
    b = brentq(g, theta, theta + np.pi / 2 - 1e-9, xtol=1e-16, rtol=1e-15, maxiter=200)
    return np.linalg.norm(P(a) - P(b))


ths = 2 * np.pi * np.arange(nth) / nth
ell = np.array([chord(t) for t in ths])
ell_rot = np.array([chord(t + 2 * np.pi / s) for t in ths])
phis = 2 * np.pi * np.arange(4096) / 4096
r = np.cos(np.outer(phis, m)) @ c
r1 = -(np.sin(np.outer(phis, m)) * m) @ c
r2 = -(np.cos(np.outer(phis, m)) * m * m) @ c
r_rot = np.cos(np.outer(phis - 2 * np.pi / s, m)) @ c
print(f"max |ell(th) - ell(th + 2pi/{s})| = {np.max(np.abs(ell - ell_rot)):.3e}")
print(f"range of ell: [{ell.min():.12f}, {ell.max():.12f}]  (oscillation {ell.max()-ell.min():.3e})")
print(f"max |rho_K - rho_(R K)| = {np.max(np.abs(r - r_rot)):.3e}")
print(f"min rho = {r.min():.6f}; min (rho^2 + 2 rho'^2 - rho rho'') = {np.min(r*r + 2*r1*r1 - r*r2):.4f}")
sgn = np.sign(r - r_rot)
print(f"sign changes of rho_K - rho_(RK) on the circle: {int(np.sum(sgn != np.roll(sgn, 1)))}")

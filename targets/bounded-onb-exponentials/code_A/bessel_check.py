"""Checks for Theorem 6.2 (confluent clusters, semicircle weight):
(a) X_{kl}(D) = int e^{iDx} U_k U_l W_0 dx = e^{iD/2} (2/pi) sum_{j<=min(k,l)} pi i^m (m+1) J_{m+1}(lam)/lam,
    m = |k-l|+2j, lam = 3D/2;  (b) Landau's bound |J_nu(x)| <= 0.7858 x^{-1/3};
(c) the bound |X_{kl}| <= 2c (k+1)(l+1) lam^{-4/3}.
"""
import numpy as np
from scipy.special import jv, eval_chebyu

g, gw = np.polynomial.legendre.leggauss(6000)
ph = (g + 1) * np.pi / 2; dph = gw * np.pi / 2
t = np.cos(ph); dt_w = np.sin(ph) * dph            # dt = sin(ph) dph
x = 0.5 + 1.5 * t
wmeas = (2 / np.pi) * np.sqrt(1 - t**2) * dt_w     # W_0 dx = (2/pi) sqrt(1-t^2) dt

def X_quad(k, l, D):
    return np.sum(np.exp(1j * D * x) * eval_chebyu(k, t) * eval_chebyu(l, t) * wmeas)

def X_bessel(k, l, D):
    lam = 1.5 * D
    s = 0
    for j in range(min(k, l) + 1):
        m = abs(k - l) + 2 * j
        s += np.pi * (1j) ** m * (m + 1) * jv(m + 1, lam) / lam
    return np.exp(1j * D / 2) * (2 / np.pi) * s

err = 0; ratio = 0
for k in range(0, 30, 3):
    for l in range(0, 30, 4):
        for D in [0.7, 5.0, 40.0, 300.0]:
            a, b = X_quad(k, l, D), X_bessel(k, l, D)
            err = max(err, abs(a - b))
            ratio = max(ratio, abs(b) / (2 * 0.785746 * (k + 1) * (l + 1) * (1.5 * D) ** (-4 / 3)))
print("max |quadrature - Bessel formula| =", err)
print("max |X| / (2c(k+1)(l+1) lam^{-4/3}) =", ratio, "(must be <= 1)")
xs = np.linspace(0.01, 400, 400001)
print("max_nu<=200 sup_x |J_nu(x)| x^{1/3} =", max(np.max(np.abs(jv(nu, xs)) * xs ** (1 / 3)) for nu in range(0, 201, 1)))

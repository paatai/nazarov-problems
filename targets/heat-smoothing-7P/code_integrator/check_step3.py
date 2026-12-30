# Curated by Paata Ivanisvili
# N213, text P: check of the short form of Step 3 of Theorem 1 used in the paper (n = 1):
#   E'(s) <= 4K/(1+4 s K/n)  for real s, K = |R'|_2^2, where E(z) = entropy of rho_z minus (n/2) log(2 pi e s); equality for Gaussians.
# The formula of the paper  E'(s) = 2K + 2 Re int int (Rz/conj Rz) conj((d Rz)^2) gamma_s  is compared with a difference quotient.
import numpy as np
from check_wehrl import her, x, dx
def fields(R, s, ny=401, nh=321):
    Y = 7 * np.sqrt(1 + s * s) + 3; hm = 9 * np.sqrt(s + s**2) + 2; y = np.linspace(-Y, Y, ny); h = np.linspace(-hm, hm, nh); w = (y[1] - y[0]) * (h[1] - h[0])
    A = np.exp(-(y[:, None] - x[None, :])**2 / (4 * s)); B = np.exp(1j * h[:, None] * x[None, :] / (2 * s)); ph = np.exp(-1j * y[:, None] * h[None, :] / (2 * s)) / np.sqrt(4 * np.pi * s)
    # Rz e^{-h^2/(4 s)} and its z-derivative in zeta: factor -(zeta - x)/(2 s)
    V = ((A * R) @ B.T) * dx * ph; X = ((A * R * x) @ B.T) * dx * ph; ze = y[:, None] + 1j * h[None, :]; D = -(ze * V - X) / (2 * s)
    c = 1 / np.sqrt(2 * np.pi * s); return V, D, h, w * c, w, c
def E(R, s):
    V, D, h, wc, w, c = fields(R, s); rho = abs(V)**2 * c; return -(rho * np.log(rho + 1e-300)).sum() * w - .5 * np.log(2 * np.pi * np.e * s)
rng = np.random.default_rng(7)
for name, R in [("Gaussian", her([1.])), ("h_1", her([0, 1.])), ("h_3", her([0, 0, 0, 1.])), ("random real", her(rng.normal(size=5))), ("random complex", her(rng.normal(size=5) + 1j * rng.normal(size=5)))]:
    K = (abs(np.gradient(R, dx, edge_order=2))**2).sum() * dx
    for s in (.1, .5, 2.):
        V, D, h, wc, w, c = fields(R, s); K2 = (abs(D)**2).sum() * wc; der = 2 * K2 + 2 * (V / np.conj(V) * np.conj(D * D)).real.sum() * wc; e = .02 * s
        print(f"{name:14s} s={s:3.1f} K={K:.4f}/{K2:.4f}  E'(s)={der:8.5f}  difference quotient {(E(R, s + e) - E(R, s - e)) / (2 * e):8.5f}  bound 4K/(1+4sK)={4 * K2 / (1 + 4 * s * K2):8.5f}  mean of h*conj(R)dR + 2 i s K = {abs((np.conj(V) * D * h[None, :]).sum() * wc + 2j * s * K2):.1e}")

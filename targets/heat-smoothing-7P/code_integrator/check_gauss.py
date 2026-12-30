# Curated by Paata Ivanisvili
# N213, paper draft, Corollary 1.3 (Gauss space, n = 1 and n = 2):  h(0) <= (1-r) int |grad F|^2 + Poisson mean of h(theta) at the angle 2 theta.
# Random complex polynomials F; Gauss-Hermite quadrature. Printed: right side minus left side, and the case F = 1 + small, F = Hermite polynomial.
import numpy as np
from numpy.polynomial.hermite_e import hermegauss, hermeval
from math import factorial
X, WX = hermegauss(120); WX = WX / WX.sum(); D = 7
Hm = np.array([hermeval(X, [0] * k + [1]) / np.sqrt(factorial(k)) for k in range(D)])          # normalized Hermite polynomials
th = (np.arange(400) + .5) / 400 * np.pi - np.pi / 2
def ent(c, t):                                                                               # c: coefficient array (1 or 2 indices)
    if c.ndim == 1: F = (c * np.exp(-1j * t * np.arange(c.size))) @ Hm[:c.size]; w = WX
    else:
        k = np.arange(c.shape[0]); F = Hm[:k.size].T @ (c * np.exp(-1j * t * (k[:, None] + k[None, :]))) @ Hm[:k.size]; w = WX[:, None] * WX[None, :]
    U = abs(F)**2; return (w * U * np.log(U + 1e-300)).sum()
def test(c, name):
    c = c / np.sqrt((abs(c)**2).sum()); deg = np.arange(c.shape[0]) if c.ndim == 1 else np.arange(c.shape[0])[:, None] + np.arange(c.shape[1])[None, :]
    nu = (deg * abs(c)**2).sum(); h = np.array([ent(c, t) for t in th]); h0 = ent(c, 0.)
    print(f"{name:22s} nu={nu:.3f} h(0)={h0:.4f}  right minus left for r = -0.9,-0.5,0,0.5,0.9:", [round(float((1 - r) * nu + (h * (1 - r * r) / (1 - 2 * r * np.cos(2 * th) + r * r)).sum() / th.size - h0), 4) for r in (-.9, -.5, 0, .5, .9)])
rng = np.random.default_rng(3)
test(np.array([1, .05, 0]), "1 + 0.05 H_1"); test(np.array([0, 0, 0, 1.]), "H_3"); test(np.exp(-0.5) * np.array([1 / np.sqrt(factorial(k)) for k in range(7)]), "almost exponential")
for j in range(4): test(rng.normal(size=5) + 1j * rng.normal(size=5), "random, n=1")
for j in range(3): c = rng.normal(size=(4, 4)) + 1j * rng.normal(size=(4, 4)); test(c, "random, n=2")

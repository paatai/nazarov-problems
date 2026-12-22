# Curated by Paata Ivanisvili
"""Formula (1.6) for k=1 and the determinant formula of Milman-Shabelman-Yehudayoff (Invent. Math. 241 (2025), Theorem 1.9)
     |IK| = lim_{p -> -1+} (p+1)/n * int_{K^n} |det(x_1,...,x_n)|^p dx
are the same formula.  By (p+1)|t|^p -> 2 delta(t) and int_{S^{n-1}} delta(X theta) d theta = 2 delta(det X),
     |IK| = (1/n) int_{S^{n-1}} int_{K^n} delta(sum theta_i x_i) dx d theta ,
and theta = (1,s_2,...,s_n)/|.|, the scaling of J and K=-K give 2^n times the right side of (1.6) with k=1; |I_1K| = 2^{-n}|IK|.

Numerical test in dimension n=3 for a body of revolution K (rho^2 = 1 + 0.9 t^2 - 1.1 t^4 + 0.8 t^6, not an ellipsoid):
  (i)  |I_1K| from the definition (great circle integrals);   (ii) the determinant formula by Monte Carlo (exact limit p -> -1);
  (iii) (1.6) through (3.4): |L| = (1/n) (k/(n-k))^l int f (F*F) d theta, by the prolate spheroidal rule of check_identities.py.
"""
import numpy as np
from math import pi
from scipy.special import roots_legendre
rng = np.random.default_rng(3)
f = lambda t: 1 + 0.9 * t ** 2 - 1.1 * t ** 4 + 0.8 * t ** 6            # rho_K^{n-k} = rho_K^2
rho = lambda t: np.sqrt(f(t))
ct, wt = roots_legendre(60)
psi = 2 * pi * np.arange(256) / 256
# (i) rho_L = |K cap theta^perp| / 2 = (1/4) int_0^{2pi} rho_K^2 ; theta^perp has t = sqrt(1-c^2) cos(psi)
rL = np.array([(2 * pi) * f(np.sqrt(1 - c * c) * np.cos(psi)).mean() / 4 for c in ct])
volL = 2 * pi / 3 * np.sum(wt * rL ** 3)
volK = 2 * pi / 3 * np.sum(wt * rho(ct) ** 3)
print(f"(i)   |K| = {volK:.8f},  |I_1K| = {volL:.8f}")
# (ii) the limit in the determinant formula is 2 |K|^n * (density of det at 0) / n.  Given x_1, x_2 with unit normal u,
#      det = |x_1 x x_2| (x_3.u), so the density at 0 is E[ |K cap u^perp| / (|K| |x_1 x x_2|) ]; |K cap u^perp| = 2 rho_L(u).
N, B = 6000000, 30


def sample(m):
    out = np.empty((0, 3)); R = rho(np.linspace(-1, 1, 2001)).max()
    while len(out) < m:
        x = rng.uniform(-R, R, size=(m, 3)); r = np.linalg.norm(x, axis=1)
        out = np.vstack([out, x[r <= rho(x[:, 2] / r)]])
    return out[:m]


est = []
for _ in range(B):
    c = np.cross(sample(N // B), sample(N // B)); nc = np.linalg.norm(c, axis=1)
    est.append(np.mean(2 * np.interp(c[:, 2] / nc, ct, rL) / nc))
est = np.array(est) * volK ** 2 * 2 / 3 / 8
print(f"(ii)  determinant formula: |I_1K| = {est.mean():.4f} +- {est.std() / np.sqrt(B):.4f}")
# (iii) (1.6)=(4.2) via (3.4), l=3, k=1
s, ws = roots_legendre(60)
q = 1 - ((1 - s) / 2) ** 4; wq = ws * 2 * ((1 - s) / 2) ** 3
eta = np.sin(pi / 2 * np.sin(pi / 2 * s)); we = ws * (pi / 2) ** 2 * np.cos(pi / 2 * np.sin(pi / 2 * s)) * np.cos(pi / 2 * s)
Q, E = np.meshgrid(q, eta, indexing='ij'); W = np.outer(wq, we) * 2 / (1 - Q ** 2 * E ** 2)
r1 = (1 / Q + E) / 2; r2 = (1 / Q - E) / 2; z = (r1 ** 2 - r2 ** 2 + 1) / 2; rad = np.sqrt(np.maximum(r1 ** 2 - z ** 2, 0))
I = 0
for c, w in zip(ct, wt):
    phi = 0
    for p in 2 * pi * np.arange(48) / 48:
        y = z * c + rad * np.cos(p) * np.sqrt(1 - c * c)
        phi += np.sum(W * f(y / r1) * f((c - y) / r2))
    I += w * f(c) * phi * 2 * pi / 48
print(f"(iii) formula (1.6), k=1: |I_1K| = {2 * pi * I / 3 / 2 ** 3:.8f}")

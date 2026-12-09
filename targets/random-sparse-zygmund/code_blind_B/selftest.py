"""Self-tests of common.py against independent computations (evidence only)."""
import numpy as np
from common import toeplitz_from_breaks, chihat_from_breaks, cells_set, grid_bohr_set

rng = np.random.default_rng(1)

# 1. arc [0, m): hat chi(r) = (1 - e(-r m)) / (2 pi i r)
m = 0.3
x, v = np.array([0.0, m]), np.array([1.0, 0.0])
r = np.arange(1, 50)
ex = (1 - np.exp(-2j * np.pi * r * m)) / (2j * np.pi * r)
print("arc chihat max err", np.max(np.abs(chihat_from_breaks(r, x, v) - ex)))

# 2. T_E^A vs brute-force quadrature for a union of cells
G = 64
cells = rng.choice(G, size=20, replace=False)
x, v = cells_set(G, cells)
A = np.sort(rng.choice(np.arange(1, 200), size=12, replace=False))
T, mu = toeplitz_from_breaks(A, x, v)
M = 2 ** 18
xs = (np.arange(M) + 0.5) / M
chi = np.zeros(M)
for c in cells:
    chi[(xs >= c / G) & (xs < (c + 1) / G)] = 1.0
E = np.exp(2j * np.pi * np.outer(A, xs))  # e_lam(x)
Tq = (E.conj() * chi) @ E.T / M  # Tq[a', a] = int chi e_{lam_a - lam_a'}
print("cells T max err (quadrature, midpoint rule)", np.max(np.abs(T - Tq)), "mu", mu)

# 3. rank-2 grid Bohr set vs brute force
D = (7, 11)
parts = [np.array([0.0, 0.35]), np.array([0.0, 0.6])]
cs = np.array([[True, False], [False, True]])
x, v = grid_bohr_set(D, parts, cs)
y1 = np.mod(D[0] * xs, 1.0)
y2 = np.mod(D[1] * xs, 1.0)
i1 = (y1 >= 0.35).astype(int)
i2 = (y2 >= 0.6).astype(int)
chi2 = cs[i1, i2].astype(float)
T, mu = toeplitz_from_breaks(A, x, v)
Tq = (E.conj() * chi2) @ E.T / M
print("bohr T max err", np.max(np.abs(T - Tq)), "mu", mu, "mu quad", chi2.mean())

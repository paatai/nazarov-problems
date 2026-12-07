"""Evidence-only checks for the blind reconstruction of gef-deviations (G1-G3).

1. Gershgorin (Schur-test) thresholds: smallest area per point |Q| of a square / hexagonal
   lattice with  eps(Lambda) = sum_{lambda != 0} exp(-|lambda|^2/2) < 1, which gives the
   unconditional Riesz bound  G >= (1 - eps) I  for the Gram matrix G_{ab} = exp(a conj(b) - |a|^2/2 - |b|^2/2).
2. Smallest eigenvalue of finite sections of G for square lattices of various spacings
   (Seip-Wallsten predicts a uniform positive bound iff a^2 > pi).
3. Monte Carlo check of Cov(log|xi1|, log|xi2|) = Li_2(|rho|^2)/4.
"""
import numpy as np
from scipy.optimize import brentq
import mpmath as mp

def eps_square(a2, M=12):
    q = np.exp(-a2 / 2.0)
    th = 1 + 2 * sum(q ** (n * n) for n in range(1, M))
    return th * th - 1

def eps_hex(d2, M=12):
    # triangular lattice with nearest-neighbour distance^2 = d2; |lambda|^2 = d2 (m^2 + m n + n^2)
    s = 0.0
    for m in range(-M, M + 1):
        for n in range(-M, M + 1):
            if m == 0 and n == 0:
                continue
            s += np.exp(-d2 * (m * m + m * n + n * n) / 2.0)
    return s

a2_sq = brentq(lambda a2: eps_square(a2) - 1, 2.5, 4.5)
d2_hex = brentq(lambda d2: eps_hex(d2) - 1, 2.5, 5.0)
area_hex = np.sqrt(3) / 2 * d2_hex
print("square lattice: Gershgorin threshold a^2 = %.6f ; pi/a^2 = %.5f" % (a2_sq, np.pi / a2_sq))
print("  eps at a^2=3.17: %.6f (Riesz bound 1-eps = %.5f)" % (eps_square(3.17), 1 - eps_square(3.17)))
print("  eps at a^2=3.16: %.6f" % eps_square(3.16))
print("hexagonal lattice: threshold d^2 = %.6f, area per point = %.6f ; pi/area = %.5f" % (d2_hex, area_hex, np.pi / area_hex))

def gram_square(a, L):
    pts = np.array([a * (m + 1j * n) for m in range(-L, L + 1) for n in range(-L, L + 1)])
    Z, W = np.meshgrid(pts, pts, indexing="ij")
    return np.exp(Z * np.conj(W) - np.abs(Z) ** 2 / 2 - np.abs(W) ** 2 / 2)

print("\nsmallest eigenvalue of finite sections of G (square lattice, (2L+1)^2 points):")
for a2 in [2.8, 3.0, 3.1, 3.2, 3.4, 4.0]:
    row = []
    for L in [3, 6, 10, 14]:
        G = gram_square(np.sqrt(a2), L)
        row.append(np.linalg.eigvalsh(G).min())
    print("  a^2=%.2f : " % a2 + "  ".join("%.3e" % v for v in row))

rng = np.random.default_rng(1)
print("\nMonte Carlo Cov(log|xi1|,log|xi2|) vs Li_2(|rho|^2)/4:")
n = 2_000_000
for rho in [0.3, 0.6, 0.9]:
    x = (rng.standard_normal(n) + 1j * rng.standard_normal(n)) / np.sqrt(2)
    y = (rng.standard_normal(n) + 1j * rng.standard_normal(n)) / np.sqrt(2)
    xi1 = x
    xi2 = rho * x + np.sqrt(1 - rho ** 2) * y
    c = np.cov(np.log(np.abs(xi1)), np.log(np.abs(xi2)))[0, 1]
    print("  rho=%.1f : MC %.4f   formula %.4f" % (rho, c, float(mp.polylog(2, rho ** 2)) / 4))

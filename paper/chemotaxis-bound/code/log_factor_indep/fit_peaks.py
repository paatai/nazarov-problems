"""Hostile audit F: fit the T = 1 point-data peaks of code_A/RESULTS.txt (sup_x rho, unit mass) divided by gamma^{1/2}.

Models: (i) a + b log g; (ii) c g^p; (iii) the boundary-source model of constructor A,
(log(sigma/a^2) + 1.64)/44.5 with sigma/a^2 = sqrt2 g^{1/2}/log(g/4.5).  Evidence only.
"""
import numpy as np

g = np.array([1e3, 3e3, 1e4, 3e4, 1e5, 3e5, 1e6])
y = np.array([0.0876, 0.0941, 0.1023, 0.1105, 0.1202, 0.1296, 0.1403])  # peak / g^{1/2}
L = np.log(g)
A = np.vstack([np.ones_like(L), L]).T
(a, b), *_ = np.linalg.lstsq(A, y, rcond=None)
r1 = y - (a + b * L)
(lc, p), *_ = np.linalg.lstsq(A, np.log(y), rcond=None)
r2 = y - np.exp(lc + p * L)
m3 = (np.log(np.sqrt(2) * g ** 0.5 / np.log(g / 4.5)) + 1.64) / 44.5
print(f"(i)  a + b log g : a={a:.4f} b={b:.5f}  max|res|={abs(r1).max():.4f}  (asymptotic slope 1/(16 pi^1.5) = {1/(16*np.pi**1.5):.5f})")
print(f"(ii) c g^p       : c={np.exp(lc):.4f} p={p:.4f}  max|res|={abs(r2).max():.4f}")
print(f"(iii) source model: max rel. dev = {abs(y/m3-1).max():.3f}")
print("per-decade increments of peak/g^(1/2):", np.round(np.diff(y[::2]), 4))
print("local slope d(peak/g^.5)/d log g on successive half-decades:", np.round(np.diff(y) / np.diff(L), 5))

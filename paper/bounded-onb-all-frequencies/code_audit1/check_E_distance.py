# Curated by Paata Ivanisvili
"""Addition E with distances close to 2 pi: delta = beta/3, zeros xi_k in (2 pi k - 2 pi beta, 2 pi k + 2 pi beta).

Printed: beta, n, M, smallest distance / (2 pi), max |xi_k - 2 pi k|/(2 pi beta) (must be < 1),
two smallest moduli of eigenvalues of (D+D*)/2, |v(0)| of the kernel function, the limit by the formula.
"""
import numpy as np
import scipy.linalg as sl
from scipy.optimize import brentq

for beta in (0.25, 0.1, 0.03):
    dl = beta / 3
    for n in (10, 40, 160):
        M = 4 * n
        j = np.arange(-n, n + 1)
        with np.errstate(divide="ignore"):
            r = np.where(j == 0, 0.0, (-1.0) ** j * dl / np.abs(j))
        r[n] = 1 - r.sum()
        R = lambda z: np.sum(r / (z - 2 * np.pi * j))
        z = []
        for k in range(1, n + 1):
            p = 2 * np.pi * k
            w = 2 * np.pi * beta
            a, b = (p - w, p - 1e-9) if r[n + k] > 0 else (p + 1e-9, p + w)
            z.append(brentq(R, a, b, xtol=1e-13))
        z = np.array(z)
        far = 2 * np.pi * np.arange(n + 1, M + 1)
        xi = np.concatenate([-far[::-1], -z[::-1], [0], z, far])
        d = xi[None, :] - xi[:, None]
        G = np.sinc(d / (2 * np.pi))
        lam, V = sl.eigh(0.5 * (xi[:, None] + xi[None, :]) * G, G)
        o = np.argsort(np.abs(lam))
        v0 = abs(V[:, o[0]].sum())
        i = np.arange(1, n + 1)
        lim = (1 + r[n] + 2 * dl * np.sum(1 / i)) / np.sqrt((1 + r[n]) ** 2 + 2 * dl ** 2 * np.sum(1.0 / i ** 2))
        print(f"beta={beta:.2f} n={n:4d} M={M:4d} dist/2pi={np.diff(xi).min()/(2*np.pi):.4f} (>= {1-2*beta:.2f}) "
              f"shift={np.max(np.abs(z-2*np.pi*i))/(2*np.pi*beta):.3f}  {abs(lam[o[0]]):.1e} {abs(lam[o[1]]):.3f}  {v0:.5f} {lim:.5f}")

"""N = 1 (quadratic potential, separable case): exact number of nodal domains versus pixel counts.
In the sector of functions even in all coordinates (n even) the i-th eigenfunction (i = 0,...,n/2) is a product
with i pairs of ovals around the axis +-e_1 (or e_2) and j = n/2 - i pairs around the other axis; each pair of
ovals of different families crosses in 8 points in total per (pair, pair), so Euler's formula gives
D = 8 i j + 2 for i, j >= 1. Pixels with |phi| <= tau*max are removed, so that domains cannot be merged
at crossings; tau = 0 is the plain pixel count."""
import numpy as np
from scipy.linalg import eigh_tridiagonal
from scipy.ndimage import label
import nodal_tools as nt
from potentials_B import cluster_matrix

n, ppn = 24, 60
nth, nph = ppn * n, 2 * ppn * n
th = (np.arange(nth) + 0.5) * np.pi / nth
P = nt.legendre_table(n, th, n)
ms, al, be = cluster_matrix(n, 1, 0, "cos")
w, U = eigh_tridiagonal(al, be)
print("n =", n, " sector even in all coordinates:", len(w), "functions")
for i in range(1, len(w) - 1):
    coef = np.zeros((nth, nph // 2 + 1), dtype=complex)
    coef[:, ms] = (P[ms] * U[:, i][:, None]).T * nph / 2
    coef[:, 0] *= np.sqrt(2)
    phi = np.fft.irfft(coef, n=nph, axis=1)
    out = []
    for tau in (0.0, 0.003, 0.01):
        t = tau * np.abs(phi).max()
        c = 0
        for sg in (1, -1):
            big = np.hstack([phi, phi]) * sg > t          # doubled in longitude: count periodic components
            lab, k = label(big)
            par = np.arange(k + 1)

            def find(a):
                while par[a] != a:
                    a = par[a]
                return a
            for a, b in zip(lab[:, :nph].ravel()[::1], lab[:, nph:].ravel()[::1]) if False else []:
                pass
            pairs = np.unique(np.stack([lab[:, :nph].ravel(), lab[:, nph:].ravel()]), axis=1)
            for a, b in pairs.T:
                if a and b:
                    par[find(a)] = find(b)
            for row in (lab[0], lab[-1]):                 # poles
                r = np.unique(row[row > 0])
                for b in r[1:]:
                    par[find(b)] = find(r[0])
            c += len({find(a) for a in range(1, k + 1)})
        out.append(c)
    j = n // 2 - i
    print(f"  E={w[i]:+.3f} i={i:2d} j={j:2d}  8ij+2={8*i*j+2:4d}   pixel counts tau=0: {out[0]:4d}, tau=.003: {out[1]:4d}, tau=.01: {out[2]:4d}")

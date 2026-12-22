"""N = 1 (quadratic potential, separable case): exact number of nodal domains versus pixel counts.
In the sector of functions even in all coordinates (n even) the i-th eigenfunction (i = 0,...,n/2) is a product
whose nodal set consists of i pairs of ovals around one axis and j = n/2 - i pairs around another axis; ovals
of different families cross in two points, so there are V = 8ij crossings and Euler's formula gives
D = V + 2 = 8ij + 2 for i, j >= 1. Pixels with |phi| <= tau*max|phi| are removed, so that domains cannot be
merged at crossings; tau = 0 is the plain pixel count (it merges domains at crossings diagonal to the grid)."""
import numpy as np
from scipy.linalg import eigh_tridiagonal
from scipy.ndimage import label
from scipy.sparse import coo_matrix
from scipy.sparse.csgraph import connected_components
import nodal_tools as nt
from potentials_B import cluster_matrix


def components(mask):
    lab, k = label(mask)
    e = [np.stack([lab[:, 0], lab[:, -1]])]
    for r in (0, -1):
        e.append(np.stack([lab[r], np.roll(lab[r], 1)]))
    e = np.concatenate(e, axis=1)
    e = e[:, (e[0] > 0) & (e[1] > 0)]
    nc, _ = connected_components(coo_matrix((np.ones(e.shape[1]), (e[0], e[1])), shape=(k + 1, k + 1)),
                                 directed=False)
    return nc - 1


n, ppn = 24, 40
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
    top = np.abs(phi).max()
    out = [components(phi > t * top) + components(phi < -t * top) for t in (0.0, 0.002, 0.005)]
    j = n // 2 - i
    print(f"  E={w[i]:+.3f} i={i:2d} j={j:2d}  8ij+2={8*i*j+2:4d}   pixel counts tau=0: {out[0]:4d}, "
          f"tau=.002: {out[1]:4d}, tau=.005: {out[2]:4d}", flush=True)

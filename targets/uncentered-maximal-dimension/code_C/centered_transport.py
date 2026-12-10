"""Discrete centred-cube transport on voxel sets (constructor C, N029).

V: boolean n-dim array of fine cells (True = cell of V). Outside the array = not V.
d[c] = chessboard distance (in cells) from cell c to the nearest non-V cell (>= 1 on V).
Cube(c) = union of cells at chessboard distance <= d[c]-1 from c: side 2d-1 cells, all in V,
its closure meets a non-V cell, so Cube(c) is a cube not contained in int V.
Each cell c sends mass 1 uniformly over Cube(c):
    rho(y) = sum_c 1[cheb(c,y) <= d[c]-1] / (2 d[c]-1)^n .
Total mass sent = #cells of V.  If rho >= kappa on V, then the cubes Cube(c) with weights
1/(kappa (2d[c]-1)^n) cover V (coverage >= 1 on every cell) with mass #V/kappa:  (FPL_{1/kappa}) for V.
"""
import numpy as np
from scipy import ndimage


def cheb_depth(V):
    Vp = np.pad(V, 1, constant_values=False)
    d = ndimage.distance_transform_cdt(Vp, metric='chessboard').astype(np.int64)
    sl = tuple(slice(1, -1) for _ in range(V.ndim))
    return d[sl]


def rho_centered(V, weight_power=0.0):
    """rho on all cells (float64).  weight_power=0 is the plain transport."""
    n = V.ndim
    d = cheb_depth(V)
    rho = np.zeros(V.shape, dtype=np.float64)
    for r in np.unique(d[V]):
        A = (d == r).astype(np.float64)
        size = 2 * r - 1
        # uniform_filter = box sum / size^n  -> exactly sum_c 1[...] / (2r-1)^n
        rho += ndimage.uniform_filter(A, size=int(size), mode='constant', cval=0.0)
    return rho, d


def report(V, name=""):
    rho, d = rho_centered(V)
    vals = rho[V]
    i = np.argmin(np.where(V, rho, np.inf))
    idx = np.unravel_index(i, V.shape)
    return dict(name=name, n=V.ndim, shape=V.shape, cells=int(V.sum()), rho_min=float(vals.min()),
                rho_mean=float(vals.mean()), argmin=tuple(int(t) for t in idx), depth_at_min=int(d[idx]),
                maxdepth=int(d.max()))


if __name__ == "__main__":
    # sanity: cubes of side L in dimension n, continuous limits: n=1 log2=0.693, n=2 2(1-log2)=0.614
    for n, L in [(1, 2001), (2, 401), (3, 81), (4, 31), (5, 15)]:
        V = np.ones((L,) * n, dtype=bool)
        print(report(V, f"cube n={n} L={L}"))

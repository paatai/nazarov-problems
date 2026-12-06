"""Monte Carlo estimate of Var N(f_n) (nodal domains; = nodal components + 1 a.s.) for Gaussian spherical harmonics.
Evidence only: grid-based counting (8-connectivity for {f>0}, 4-connectivity for {f<0}, seam and polar identifications).
Usage: python3 mc_variance.py n samples seed
"""
import sys
import time
import numpy as np
from scipy.special import sph_harm_y
from scipy import ndimage
from scipy.sparse import coo_matrix
from scipy.sparse.csgraph import connected_components


def count_components(mask, structure, wrap_diag):
    lab, nl = ndimage.label(mask, structure=structure)
    if nl == 0:
        return 0
    rows, cols = [], []
    Nt, Np = mask.shape
    # seam phi = 0 ~ phi = 2pi
    a, b = lab[:, 0], lab[:, -1]
    m = (a > 0) & (b > 0)
    rows += list(a[m]); cols += list(b[m])
    if wrap_diag:
        for sh in (1, -1):
            bb = np.roll(b, sh)
            mm = (a > 0) & (bb > 0)
            mm[0 if sh == 1 else -1] = False
            rows += list(a[mm]); cols += list(bb[mm])
    # poles: point (row 0, j) ~ (row 0, j + Np/2), same for last row
    half = Np // 2
    for r in (0, Nt - 1):
        a, b = lab[r, :half], lab[r, half:]
        m = (a > 0) & (b > 0)
        rows += list(a[m]); cols += list(b[m])
    if rows:
        g = coo_matrix((np.ones(len(rows)), (np.array(rows) - 1, np.array(cols) - 1)), shape=(nl, nl))
        return connected_components(g, directed=False)[0]
    return nl


def main():
    n, M, seed = int(sys.argv[1]), int(sys.argv[2]), int(sys.argv[3])
    res = int(sys.argv[4]) if len(sys.argv) > 4 else 12
    rng = np.random.default_rng(seed)
    Nt, Np = res * n, 2 * res * n
    th = (np.arange(Nt) + 0.5) * np.pi / Nt
    ph = 2 * np.pi * np.arange(Np) / Np
    L = np.array([sph_harm_y(n, m, th, 0.0).real for m in range(n + 1)])   # (n+1, Nt)
    L[1:] *= np.sqrt(2.0)
    mm = np.arange(n + 1)[:, None]
    COS, SIN = np.cos(mm * ph[None, :]), np.sin(mm * ph[None, :])
    s8 = np.ones((3, 3), dtype=int)
    s4 = ndimage.generate_binary_structure(2, 1)
    out = np.empty(M, dtype=int)
    t0 = time.time()
    for k in range(M):
        a = rng.standard_normal(n + 1)
        b = rng.standard_normal(n + 1)
        b[0] = 0.0
        G = a[:, None] * COS + b[:, None] * SIN
        F = L.T @ G
        out[k] = count_components(F > 0, s8, True) + count_components(F < 0, s4, False)
    dt = time.time() - t0
    np.save(f"mc_n{n}_res{res}_seed{seed}.npy", out)
    v = out.var(ddof=1)
    se = v * np.sqrt(2.0 / (M - 1))
    print(f"n={n} res={res} M={M}: mean N_dom = {out.mean():.3f} (mean/n^2 = {out.mean()/n**2:.4f}), "
          f"Var = {v:.3f} +- {se:.3f}, Var/n^2 = {v/n**2:.4f}, time {dt:.1f}s", flush=True)


if __name__ == "__main__":
    main()

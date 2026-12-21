"""Evidence for Lemma M (anti-clustering of islands) and for the height law of islands.

Samples the random plane wave on [-W, W]^2 as an equally weighted sum of K plane waves
(covariance (1/K) sum_k cos(lambda_k . (x - y)) = J_0(|x - y|) + O(J_K(2 sqrt2 W)), negligible for K = 256),
on a grid of step h. For a level ell > 0 it records
  * islands: bounded components of {u > ell} (grid 4-connectivity) not touching the window border,
    with height t = max(u) - ell and the unit cell containing the argmax;
  * pits: bounded components of {u < ell} (the easy side), with area (Faber-Krahn: area > pi j_{0,1}^2 = 18.17);
  * per unit cell: number of islands, and the near-criticality index min over the cell of |u - ell| + |grad u|.
Grid effects: islands of diameter below ~2h are missed; shallow saddles are resolved only to O(h^2).
Run: OMP_NUM_THREADS=2 nice -n 10 python3 islands_sim.py
"""
import sys
import numpy as np
from scipy import ndimage

J01 = 2.404825557695773
A0 = np.pi * J01 ** 2


def sample(rng, W, h, K=256):
    x = np.arange(-W, W + h / 2, h)
    psi = 2 * np.pi * np.arange(K) / K
    c = (rng.standard_normal(K) + 1j * rng.standard_normal(K)) / np.sqrt(K)
    E1 = np.exp(1j * np.outer(x, np.cos(psi)))
    E2 = np.exp(1j * np.outer(x, np.sin(psi)))
    U = np.real((E1 * c) @ E2.T)  # U[i, j] = u(x_i, x_j)
    G1 = np.real((E1 * (1j * np.cos(psi) * c)) @ E2.T)
    G2 = np.real((E1 * (1j * np.sin(psi) * c)) @ E2.T)
    return x, U, np.hypot(G1, G2)


def components(mask):
    lab, n = ndimage.label(mask)
    border = np.unique(np.concatenate([lab[0], lab[-1], lab[:, 0], lab[:, -1]]))
    return lab, n, set(border.tolist()) - {0}


def run(ell, W=30.0, h=0.05, nsamp=8, seed=1):
    rng = np.random.default_rng(seed)
    heights, per_cell, pit_areas, nearcrit_of_cell, disc3_max = [], [], [], [], []
    for s in range(nsamp):
        x, U, Gn = sample(rng, W, h)
        lab, n, border = components(U > ell)
        idx = np.arange(1, n + 1)
        mx = ndimage.maximum(U, lab, idx)
        pos = ndimage.maximum_position(U, lab, idx)
        cells = {}
        hist = np.zeros((2 * int(W), 2 * int(W)))
        for k, (m, p) in enumerate(zip(mx, pos)):
            if (k + 1) in border:
                continue
            heights.append(m - ell)
            cell = (int(np.floor(x[p[0]])), int(np.floor(x[p[1]])))
            cells[cell] = cells.get(cell, 0) + 1
            hist[min(cell[0] + int(W), 2 * int(W) - 1), min(cell[1] + int(W), 2 * int(W) - 1)] += 1
        # islands with argmax in the union of unit cells meeting a disc of radius 3 (7x7 block minus corners)
        yy, xx = np.mgrid[-3:4, -3:4]
        ker = ((np.maximum(np.abs(xx) - 1, 0) ** 2 + np.maximum(np.abs(yy) - 1, 0) ** 2) <= 9).astype(float)
        disc3_max.append(ndimage.convolve(hist, ker, mode='constant')[4:-4, 4:-4].max())
        nc = np.abs(U - ell) + Gn
        for i in range(-int(W) + 1, int(W) - 1):
            for j in range(-int(W) + 1, int(W) - 1):
                sl = (slice(int((i + W) / h), int((i + 1 + W) / h) + 1), slice(int((j + W) / h), int((j + 1 + W) / h) + 1))
                per_cell.append(cells.get((i, j), 0))
                nearcrit_of_cell.append(nc[sl].min())
        lab2, n2, border2 = components(U < ell)
        areas = ndimage.sum(np.ones_like(U), lab2, np.arange(1, n2 + 1)) * h * h
        pit_areas += [a for k, a in enumerate(areas) if (k + 1) not in border2]
    return (np.array(heights), np.array(per_cell), np.array(pit_areas), np.array(nearcrit_of_cell),
            np.array(disc3_max))


if __name__ == '__main__':
    nsamp = int(sys.argv[1]) if len(sys.argv) > 1 else 8
    W = float(sys.argv[2]) if len(sys.argv) > 2 else 30.0
    for ell in (0.3, 0.6, 1.0, 1.5):
        H, P, A, NC, D3 = run(ell, W=W, nsamp=nsamp)
        print(f'ell = {ell}: window [-{W:g},{W:g}]^2 x {nsamp} samples; islands {len(H)}, unit cells {len(P)},'
              f' islands per cell mean {P.mean():.4f}, max {P.max()}')
        print(f'  max over each sample of #islands with argmax in a radius-3 disc of cells: {D3.astype(int).tolist()}'
              f' (mean per such disc ~ {P.mean() * 37:.3f})')
        print('  islands-per-cell histogram:', np.bincount(P).tolist())
        for t in (1e-1, 3e-2, 1e-2, 3e-3, 1e-3):
            print(f'  fraction of islands with height < {t:g}: {np.mean(H < t):.5f}   (ratio to t: {np.mean(H < t) / t:.3f})')
        if len(A):
            print(f'  pits: {len(A)}, min area {A.min():.2f} (Faber-Krahn bound {A0:.2f}), mean area {A.mean():.2f}')
        for k in range(2, max(P.max(), 2) + 1):
            sel = P >= k
            if sel.any():
                print(f'  cells with >= {k} islands: {sel.sum()}, median near-crit index {np.median(NC[sel]):.4f}'
                      f' vs all cells {np.median(NC):.4f}')
        sys.stdout.flush()

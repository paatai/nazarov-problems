"""Independent spot-check of Table 2 (evidence only, floating-point LP).

For V(L,g,h) = [0,L]^2 minus two h x h cells in row band [cy, cy+h), cy = (L-h)//2, gap g, centred,
solve   min sum_Q lam_Q |Q|   s.t.  sum_{Q contains c} lam_Q >= 1 for every unit cell c of V,  lam >= 0,
over the squares Q = [i,i+k] x [j,j+k] (i, j, k integers, k >= 1) with Q subset V and Q meeting dV.
Prints the optimal mass minus |V| ("lattice excess in cells").
"""
import sys
import time

import numpy as np
import scipy.sparse as sp
from scipy.optimize import linprog


def two_hole_set(L, g, h):
    M = np.ones((L, L), dtype=np.int64)
    cy = (L - h) // 2
    x0 = (L - (2 * h + g)) // 2
    M[x0:x0 + h, cy:cy + h] = 0
    M[x0 + h + g:x0 + 2 * h + g, cy:cy + h] = 0
    return M


def squares(M):
    L = M.shape[0]
    bad = 1 - M
    S = np.zeros((L + 1, L + 1), dtype=np.int64)
    S[1:, 1:] = bad.cumsum(0).cumsum(1)
    holes = [(int(a), int(b)) for a, b in zip(*np.nonzero(bad))]
    out = []
    for k in range(1, L + 1):
        n = L - k + 1
        i = np.arange(n)[:, None]
        j = np.arange(n)[None, :]
        nb = S[i + k, j + k] - S[i, j + k] - S[i + k, j] + S[i, j]
        inside = nb == 0
        touch = (i == 0) | (j == 0) | (i + k == L) | (j + k == L)
        for (hx, hy) in holes:
            touch = touch | ((hx <= i + k) & (hx + 1 >= i) & (hy <= j + k) & (hy + 1 >= j))
        sel = inside & touch
        for (a, b) in np.argwhere(sel):
            out.append((int(a), int(b), k))
    return out


def solve(L, g, h):
    t0 = time.time()
    M = two_hole_set(L, g, h)
    cells = -np.ones((L, L), dtype=np.int64)
    idx = np.argwhere(M == 1)
    cells[idx[:, 0], idx[:, 1]] = np.arange(len(idx))
    sq = squares(M)
    rows, cols = [], []
    for q, (a, b, k) in enumerate(sq):
        c = cells[a:a + k, b:b + k].ravel()
        assert (c >= 0).all()
        rows.append(c)
        cols.append(np.full(c.size, q, dtype=np.int64))
    rows = np.concatenate(rows)
    cols = np.concatenate(cols)
    A = sp.csr_matrix((np.ones(rows.size), (rows, cols)), shape=(len(idx), len(sq)))
    cost = np.array([k * k for (_, _, k) in sq], dtype=float)
    res = linprog(cost, A_ub=-A, b_ub=-np.ones(len(idx)), bounds=(0, None))
    area = int(M.sum())
    return dict(L=L, g=g, h=h, area=area, n_squares=len(sq), status=res.status, obj=res.fun,
                excess_cells=res.fun - area, sec=round(time.time() - t0, 1))


if __name__ == "__main__":
    for spec in sys.argv[1:]:
        L, g, h = (int(t) for t in spec.split(","))
        print(solve(L, g, h), flush=True)

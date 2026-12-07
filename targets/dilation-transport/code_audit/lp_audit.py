"""Hostile-audit LP tests for P3 / P4 (constructor_A.md, dilation-transport).

Relaxed sets: g_i in [0,1] = fraction of cell i lying in B. Constraints imposed at all cell edges
(a relaxation of the true constraints, so LP values are upper bounds up to the cell-mass error).
Objective weights: w_i = h * max(p on cell)  (upper bound of mu(B cap cell) given |B cap cell| = g_i h).
"""
import numpy as np
import scipy.sparse as sp
from scipy.optimize import linprog


def phi(u, kap, d):
    u = np.asarray(u, float)
    if kap == 0:
        return u ** d
    with np.errstate(divide="ignore"):
        return (d * u ** kap + 1 - d) ** (1 / kap)


def chi(u, kap, d):
    return 1 - phi(1 - u, kap, d)


def lp_gap(edges, w, d, left_end=None, right_end=None, suffix_rhs=None, prefix_rhs=None):
    """Maximize sum w_i g_i over g in [0,1]^N with
    suffix:  sum_{i>=j} h_i g_i <= suffix_rhs[j]   (j = 0..N-1, at edge x_j)
    prefix:  sum_{i<j}  h_i g_i <= prefix_rhs[j]   (j = 1..N,   at edge x_j)
    Implemented with cumulative auxiliary variables (sparse)."""
    N = len(w)
    h = np.diff(edges)
    nv = N  # g
    rows, cols, vals, b_eq = [], [], [], []
    bounds = [(0, 1)] * N
    c = list(-np.asarray(w))
    r = 0
    idxS = idxP = None
    if suffix_rhs is not None:
        idxS = nv  # S_0..S_{N}, S_N = 0
        nv += N + 1
        bounds += [(None, s) for s in suffix_rhs] + [(0, 0)]
        c += [0.0] * (N + 1)
        for j in range(N):  # S_j - S_{j+1} - h_j g_j = 0
            rows += [r, r, r]; cols += [idxS + j, idxS + j + 1, j]; vals += [1, -1, -h[j]]; b_eq.append(0); r += 1
    if prefix_rhs is not None:
        idxP = nv  # P_0..P_N, P_0 = 0
        nv += N + 1
        bounds += [(0, 0)] + [(None, s) for s in prefix_rhs]
        c += [0.0] * (N + 1)
        for j in range(N):  # P_{j+1} - P_j - h_j g_j = 0
            rows += [r, r, r]; cols += [idxP + j + 1, idxP + j, j]; vals += [1, -1, -h[j]]; b_eq.append(0); r += 1
    A = sp.csr_matrix((vals, (rows, cols)), shape=(r, nv))
    res = linprog(c, A_eq=A, b_eq=b_eq, bounds=bounds, method="highs")
    assert res.status == 0, res.message
    return -res.fun, res.x[:N]


def cell_weights(p, edges, nsub=8):
    """upper weights h*max p on cell (sampled), and exact-ish cell masses."""
    xs = np.linspace(0, 1, nsub + 1)
    a, b = edges[:-1], edges[1:]
    pts = a[:, None] + (b - a)[:, None] * xs[None, :]
    vals = p(pts)
    h = b - a
    wmax = h * vals.max(axis=1)
    wmid = h * (vals[:, :-1] + vals[:, 1:]).sum(axis=1) / (2 * nsub)
    return wmax, wmid

"""Nodal-component counting for real spherical harmonics of degree n (evidence only).

g(theta, phi) = sum_l Pbar_n^l(cos theta) (a_l cos(l phi) + b_l sin(l phi)),  l = 0..n  (b_0 unused).
Coefficient vector c = (a_0..a_n, b_1..b_n), length 2n+1.

count(g) labels the sign components on a lat-long grid (periodic in phi, one virtual node per pole),
returns (D, E): D = number of sign components (nodal domains), E = number of distinct adjacent (+,-) pairs.
For a nonsingular, grid-resolved g the adjacency graph is a tree, so E = D - 1 = N(g).
"""
import numpy as np
from scipy import ndimage


def pbar(n, x):
    """Fully normalized associated Legendre functions Pbar_n^m(x), m=0..n, for |x|<=1 (array x).
    Normalization: int_{-1}^1 Pbar^2 dx = 1 (times a constant; irrelevant here). Stable recursion."""
    x = np.asarray(x, dtype=float)
    s = np.sqrt(np.maximum(0.0, 1 - x * x))
    out = np.zeros((n + 1,) + x.shape)
    # Pbar_m^m via recursion in m, then upward in degree to n for each m
    pmm = np.ones_like(x) * np.sqrt(0.5)
    for m in range(0, n + 1):
        if m > 0:
            pmm = -np.sqrt((2 * m + 1) / (2.0 * m)) * s * pmm
        if m == n:
            out[m] = pmm
            continue
        p0 = pmm
        p1 = np.sqrt(2 * m + 3.0) * x * pmm
        if m + 1 == n:
            out[m] = p1
            continue
        for l in range(m + 2, n + 1):
            a = np.sqrt((4.0 * l * l - 1) / (l * l - m * m))
            b = np.sqrt(((l - 1.0) ** 2 - m * m) / (4.0 * (l - 1) ** 2 - 1))
            p2 = a * (x * p1 - b * p0)
            p0, p1 = p1, p2
        out[m] = p1
    return out


class Grid:
    def __init__(self, n, nth=None, nph=None, theta=None):
        self.n = n
        self.nth = nth or 8 * n + 8
        self.nph = nph or 2 * self.nth
        th = theta if theta is not None else (np.arange(self.nth) + 0.5) * np.pi / self.nth
        self.theta = th
        self.phi = np.arange(self.nph) * 2 * np.pi / self.nph
        self.P = pbar(n, np.cos(th)).T            # (nth, n+1)
        self.Ppole = pbar(n, np.array([1.0, -1.0])).T  # (2, n+1)
        l = np.arange(n + 1)
        self.C = np.cos(np.outer(l, self.phi))     # (n+1, nph)
        self.S = np.sin(np.outer(l, self.phi))

    def values(self, c):
        n = self.n
        a = c[: n + 1]
        b = np.concatenate([[0.0], c[n + 1:]])
        G = (self.P * a) @ self.C + (self.P * b) @ self.S
        poles = self.Ppole @ a  # only m=0 survives at the poles
        return G, poles


def count_from_values(G, poles):
    """Return (D, E) for sign pattern of G (nth x nph) with pole values."""
    nth, nph = G.shape
    pos = G > 0
    lab = np.zeros(G.shape, dtype=np.int64)
    lp, npos = ndimage.label(pos)
    ln, nneg = ndimage.label(~pos)
    lab[pos] = lp[pos]
    lab[~pos] = ln[~pos] + npos
    total = npos + nneg
    parent = np.arange(total + 3)

    def find(i):
        while parent[i] != i:
            parent[i] = parent[parent[i]]
            i = parent[i]
        return i

    def union(i, j):
        ri, rj = find(i), find(j)
        if ri != rj:
            parent[ri] = rj

    # periodic seam
    same = pos[:, 0] == pos[:, -1]
    for i in np.nonzero(same)[0]:
        union(lab[i, 0], lab[i, -1])
    # poles: virtual nodes total+1 (north), total+2 (south)
    for k, row in ((0, 0), (1, nth - 1)):
        node = total + 1 + k
        sgn = poles[k] > 0
        for j in np.nonzero(pos[row] == sgn)[0]:
            union(node, lab[row, j])
    roots = np.array([find(i) for i in range(1, total + 3)])
    # pole nodes count only if they have no grid neighbours of their sign (isolated point) - ignore
    D = len(set(roots[: total]))
    # adjacency pairs between opposite-sign cells (theta neighbours, phi neighbours incl. seam)
    r = np.array([find(i) for i in range(total + 3)])
    L = r[lab]
    pairs = []
    a1, a2 = L[:-1, :], L[1:, :]
    m = pos[:-1, :] != pos[1:, :]
    pairs.append(np.stack([a1[m], a2[m]], 1))
    b1, b2 = L, np.roll(L, -1, axis=1)
    m2 = pos != np.roll(pos, -1, axis=1)
    pairs.append(np.stack([b1[m2], b2[m2]], 1))
    P = np.concatenate(pairs)
    P.sort(axis=1)
    E = len(np.unique(P[:, 0] * (total + 5) + P[:, 1]))
    return D, E


def count(grid, c):
    G, poles = grid.values(c)
    return count_from_values(G, poles)


def ncomp(c, n, grids):
    """N(g) if all grids agree and the adjacency graph is a tree, else -1."""
    res = [count(gr, c) for gr in grids]
    D0, E0 = res[0]
    ok = all(D == D0 and E == E0 for D, E in res) and E0 == D0 - 1
    return (E0 if ok else -1), res


def coef_sep(n, m, kind='c', scale=1.0):
    c = np.zeros(2 * n + 1)
    if kind == 'c':
        c[m] = scale
    else:
        c[n + m] = scale
    return c

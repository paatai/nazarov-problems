"""Number of connected components of the zero set of a real function on the flat 2-torus.

The function is sampled on an n x n periodic grid (corners) and at the n x n cell centres.
Each grid edge with a sign change carries one crossing; inside each cell the crossings are
paired as in marching squares, saddle cells being resolved by the sign at the cell centre.
Every crossing then has degree 2, the crossing graph is a disjoint union of cycles, and the
number of cycles is the number of zero-set components (for a grid fine enough to resolve
the topology).
"""

import numpy as np
from scipy.sparse import coo_matrix
from scipy.sparse.csgraph import connected_components


def count_components(c, ctr):
    """c[a, b] = f(x_a, y_b) on the periodic grid, ctr[a, b] = f at the centre of cell
    [x_a, x_{a+1}] x [y_b, y_{b+1}]. Returns the number of zero-set components."""
    n0, n1 = c.shape
    p = c > 0
    pE = np.roll(p, -1, axis=0)          # corner (a+1, b)
    pN = np.roll(p, -1, axis=1)          # corner (a, b+1)
    pNE = np.roll(pE, -1, axis=1)        # corner (a+1, b+1)
    # edge activity: horizontal edge h[a,b] joins (a,b)-(a+1,b); vertical v[a,b] joins (a,b)-(a,b+1)
    h = p != pE
    v = p != pN
    nh = n0 * n1
    ids = np.arange(nh).reshape(n0, n1)
    idS = ids                              # h[a, b]
    idN = np.roll(ids, -1, axis=1)         # h[a, b+1]
    idW = nh + ids                         # v[a, b]
    idE = nh + np.roll(ids, -1, axis=0)    # v[a+1, b]
    aS, aN = h, np.roll(h, -1, axis=1)
    aW, aE = v, np.roll(v, -1, axis=0)
    k = aS.astype(np.int8) + aN + aW + aE
    pc = ctr > 0
    rows, cols = [], []

    def add(mask, i1, i2):
        rows.append(i1[mask])
        cols.append(i2[mask])

    two = k == 2
    add(two & aS & aE, idS, idE)
    add(two & aS & aN, idS, idN)
    add(two & aS & aW, idS, idW)
    add(two & aE & aN, idE, idN)
    add(two & aE & aW, idE, idW)
    add(two & aN & aW, idN, idW)
    four = k == 4
    same = pc == p                         # centre has the sign of the SW (and NE) corner
    add(four & same, idS, idE)             # isolate SE corner
    add(four & same, idN, idW)             # isolate NW corner
    add(four & ~same, idS, idW)            # isolate SW corner
    add(four & ~same, idE, idN)            # isolate NE corner
    r = np.concatenate(rows)
    q = np.concatenate(cols)
    if r.size == 0:
        return 0
    act = np.unique(np.concatenate([r, q]))
    lab = np.full(2 * nh, -1, dtype=np.int64)
    lab[act] = np.arange(act.size)
    g = coo_matrix((np.ones(r.size, dtype=np.int8), (lab[r], lab[q])), shape=(act.size, act.size))
    ncomp, _ = connected_components(g, directed=False)
    return int(ncomp)


def frequency_set(L, cutoff):
    r = np.arange(-L, L + 1)
    K1, K2 = np.meshgrid(r, r, indexing="ij")
    if cutoff == "cube":
        mask = np.ones_like(K1, dtype=bool)
    elif cutoff == "ball":
        mask = K1 ** 2 + K2 ** 2 <= L * L
    else:
        raise ValueError(cutoff)
    return K1[mask], K2[mask]


def sample_pair(L, cutoff, n, rng, freqs=None):
    """Two independent samples of f = Re/Im sum_{k in Lambda_L} g_k e^{i k.x}, g_k iid standard
    complex Gaussian, on the n x n grid x_a = 2 pi a / n and at the cell centres."""
    k1, k2 = freqs if freqs is not None else frequency_set(L, cutoff)
    g = rng.standard_normal(k1.size) + 1j * rng.standard_normal(k1.size)
    G = np.zeros((n, n), dtype=np.complex128)
    G[k1 % n, k2 % n] = g
    corner = np.fft.ifft2(G) * (n * n)
    G2 = np.zeros((n, n), dtype=np.complex128)
    G2[k1 % n, k2 % n] = g * np.exp(1j * np.pi * (k1 + k2) / n)
    centre = np.fft.ifft2(G2) * (n * n)
    return (corner.real, centre.real), (corner.imag, centre.imag)


def grid_values(func, n):
    x = 2 * np.pi * np.arange(n) / n
    X, Y = np.meshgrid(x, x, indexing="ij")
    h = np.pi / n
    return func(X, Y), func(X + h, Y + h)

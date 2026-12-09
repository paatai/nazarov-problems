"""Shared helpers for the blind reconstruction B numerics (evidence only).

Sets E are finite unions of arcs of T = R/Z, described by sorted breakpoints
x_0 < ... < x_{K-1} in [0,1) and values v_i in {0,1} of chi_E on [x_i, x_{i+1}).
For lam != lam' the matrix entry is
    T_{lam',lam} = int_E e((lam-lam')x) dx = sum_i w_i e((lam-lam')x_i) / (2 pi i (lam-lam')),
with w_i = v_{i-1} - v_i (cyclic), and T_{lam,lam} = mu(E).
"""
import numpy as np


def uniform_subset(n, N, rng):
    return np.sort(rng.choice(np.arange(1, n + 1), size=N, replace=False))


def toeplitz_from_breaks(A, x, v):
    """Exact (up to rounding) matrix T_E^A for E given by breakpoints x and values v."""
    A = np.asarray(A, dtype=np.int64)
    x = np.asarray(x, dtype=np.float64)
    v = np.asarray(v, dtype=np.float64)
    K = len(x)
    w = np.roll(v, 1) - v
    keep = w != 0
    xk, wk = x[keep], w[keep]
    # V[i, a] = e(A[a] * x_i); reduce A*x mod 1 in floating point; chunked over breakpoints
    G = np.zeros((len(A), len(A)), dtype=complex)
    Af = A.astype(np.float64)
    for st in range(0, len(xk), 8192):
        ph = np.outer(xk[st:st + 8192], Af)
        ph -= np.floor(ph)
        V = np.exp(2j * np.pi * ph)
        G += (V.conj().T * wk[st:st + 8192]) @ V  # G[a', a] = sum_i w_i e((A[a]-A[a'])x_i)
    diff = A[None, :] - A[:, None]  # lam - lam'
    with np.errstate(divide="ignore", invalid="ignore"):
        T = G / (2j * np.pi * diff)
    seg = np.diff(np.concatenate([x, [x[0] + 1.0]]))
    mu = float(np.sum(v * seg))
    np.fill_diagonal(T, mu)
    T = 0.5 * (T + T.conj().T)
    return T, mu


def chihat_from_breaks(r, x, v):
    """hat chi_E(r) = int_E e(-r x) dx for integer array r (r != 0)."""
    r = np.asarray(r, dtype=np.float64)
    x = np.asarray(x, dtype=np.float64)
    v = np.asarray(v, dtype=np.float64)
    w = np.roll(v, 1) - v
    keep = w != 0
    ph = np.outer(r, x[keep])
    ph -= np.floor(ph)
    # int_E e(-r x) = sum_i w_i e(-r x_i) / (2 pi i (-r))
    return (np.exp(-2j * np.pi * ph) @ w[keep]) / (2j * np.pi * (-r))


def cells_set(G, cells):
    """Union of cells [j/G,(j+1)/G), j in cells: breakpoints j/G, values."""
    x = np.arange(G) / G
    v = np.zeros(G)
    v[list(cells)] = 1.0
    return x, v


def grid_bohr_set(D, parts, cellset):
    """E = {x : (D_1 x, ..., D_K x) in B}, B = union of cells of a product partition.

    parts[j] = sorted left endpoints in [0,1) of the arcs of coordinate j (first = 0 not required);
    cellset = boolean array of shape (k_1, ..., k_K): True if the cell belongs to B.
    Returns breakpoints x and values v of chi_E.
    """
    K = len(D)
    bps = []
    for j in range(K):
        Dj = abs(int(D[j]))
        a = np.asarray(parts[j], dtype=np.float64)
        t = np.arange(Dj)
        # x with D_j x = a + t (mod 1)  ->  x = (a + t)/D_j  (sign of D_j only reflects; use |D_j| and reflect a)
        if D[j] < 0:
            a = np.mod(-a, 1.0)
        bps.append(((a[None, :] + t[:, None]) / Dj).ravel())
    x = np.unique(np.mod(np.concatenate(bps), 1.0))
    x = np.sort(x)
    mid = (x + np.roll(x, -1)) / 2.0
    mid[-1] = (x[-1] + x[0] + 1.0) / 2.0
    mid = np.mod(mid, 1.0)
    idx = []
    for j in range(K):
        y = np.mod(D[j] * mid, 1.0)
        a = np.sort(np.asarray(parts[j], dtype=np.float64))
        # cell index: arc [a_i, a_{i+1}) cyclically; points below a_0 belong to the last arc
        ii = np.searchsorted(a, y, side="right") - 1
        ii[ii < 0] = len(a) - 1
        # map back to the original order of parts[j]
        order = np.argsort(np.asarray(parts[j], dtype=np.float64))
        idx.append(order[ii])
    v = cellset[tuple(idx)].astype(np.float64)
    return x, v


def lam_min(T):
    return float(np.linalg.eigvalsh(T)[0])


def c_J(J, m):
    return (m / 2.0) * (m / 28.0) ** (2 * J - 2)

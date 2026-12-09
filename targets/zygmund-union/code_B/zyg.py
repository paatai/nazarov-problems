"""Core numerics for constructor_B (evidence only, never proof).

Sets E are unions of grid cells [j/G, (j+1)/G).  For a finite spectrum S with diam(S) < G/2:
  * gram(S, fh) is the exact matrix (chi_E^(x - y))_{x, y in S}, chi_E^(r) = int_E e^{-2 pi i r t} dt,
    computed from the exact Fourier coefficients of the cells;
  * cell_integrals(S, C) are the exact integrals over the cells of sum_j |f_j|^2, f_j = sum_x C[x, j] e_x
    (|f|^2 has degree <= diam(S) < G/2, so its grid samples determine it exactly).
Alternating minimization (bathtub step on exact cell integrals, then the bottom eigenvector(s)) is therefore
monotone: lam(E_{j+1}) <= int_{E_{j+1}} |f_j|^2 <= int_{E_j} |f_j|^2 = lam(E_j).
"""
import os
os.environ.setdefault("OMP_NUM_THREADS", "2")
os.environ.setdefault("OPENBLAS_NUM_THREADS", "2")
from collections import Counter
import math
import numpy as np
import scipy.linalg as sla


def erdos_turan(p):
    return np.array(sorted(2 * p * x + (x * x) % p for x in range(p)), dtype=np.int64)


def R_of(S):
    S = np.unique(np.asarray(S, dtype=np.int64))
    d = (S[:, None] - S[None, :]).ravel()
    d = d[d != 0]
    return max(Counter(d.tolist()).values()) if len(d) else 0


class Grid:
    def __init__(self, G):
        self.G = G
        r = np.fft.fftfreq(G, d=1.0 / G).round().astype(np.int64)
        self.r = r
        with np.errstate(divide="ignore", invalid="ignore"):
            # int_0^{1/G} e^{-2 pi i r t} dt
            self.cell = np.where(r == 0, 1.0 / G, (1 - np.exp(-2j * np.pi * r / G)) / (2j * np.pi * r))

    def fhat(self, mask):
        """chi_E^(r) at index r mod G, E = union of cells j with mask[j]."""
        return np.fft.fft(mask.astype(float)) * self.cell

    def gram(self, S, fh):
        D = S[:, None] - S[None, :]
        return fh[D % self.G]

    def samples(self, S, C):
        """f_j(k/G) for all grid points k; C has shape (len(S), J)."""
        G = self.G
        X = np.zeros((G, C.shape[1]), dtype=complex)
        np.add.at(X, S % G, C)
        return np.fft.ifft(X, axis=0) * G

    def cell_integrals(self, S, C):
        """Exact int over each cell of sum_j |f_j|^2."""
        F = self.samples(S, C)
        u = np.sum(np.abs(F) ** 2, axis=1)
        w = np.fft.fft(u) / self.G             # Fourier coefficients of sum |f_j|^2 (exact, no aliasing)
        vals = np.fft.ifft(w * np.conj(self.cell)) * self.G
        return vals.real


def bottom(M, k=1):
    w, V = sla.eigh(M, subset_by_index=[0, k - 1], driver="evr")
    return w, V


def alternate(grid, S, mask0, m_cells, k=1, iters=60, tol=1e-13):
    """Minimize sum of the bottom-k eigenvalues of T_E over E = union of m_cells cells."""
    mask = mask0.copy()
    best = None
    for it in range(iters):
        M = grid.gram(S, grid.fhat(mask))
        w, V = bottom(M, k)
        val = float(np.sum(w))
        if best is not None and val > best[0] - tol * max(1.0, abs(best[0])):
            if val < best[0]:
                best = (val, mask.copy(), w, V)
            break
        best = (val, mask.copy(), w, V)
        ci = grid.cell_integrals(S, V)
        idx = np.argpartition(ci, m_cells - 1)[:m_cells]
        mask = np.zeros(grid.G, dtype=bool)
        mask[idx] = True
    return best


def n_arcs(mask):
    """Number of arcs (cyclic runs of True) of a cell union."""
    if mask.all():
        return 1
    return int(np.sum(mask & ~np.roll(mask, 1)))


def beta(m):
    return m - math.sin(math.pi * m) / math.pi


def starts(grid, S, m_cells, rng, n_random_poly=4, extra=()):
    """Starting masks: an arc, a random set, sublevel sets of random f in L^2_S, plus extras."""
    G = grid.G
    out = []
    arc = np.zeros(G, dtype=bool)
    arc[:m_cells] = True
    out.append(("arc", arc))
    rs = np.zeros(G, dtype=bool)
    rs[rng.choice(G, m_cells, replace=False)] = True
    out.append(("random", rs))
    for t in range(n_random_poly):
        C = (rng.standard_normal((len(S), 1)) + 1j * rng.standard_normal((len(S), 1)))
        ci = grid.cell_integrals(S, C)
        idx = np.argpartition(ci, m_cells - 1)[:m_cells]
        mk = np.zeros(G, dtype=bool)
        mk[idx] = True
        out.append(("poly%d" % t, mk))
    for name, C in extra:
        ci = grid.cell_integrals(S, C)
        idx = np.argpartition(ci, m_cells - 1)[:m_cells]
        mk = np.zeros(G, dtype=bool)
        mk[idx] = True
        out.append((name, mk))
    return out


def periodized_arc(grid, d, m_cells, phase=0):
    """Grid version of {x : d x mod 1 in [phase, phase + m)}: the m_cells cells j with smallest (d*j + phase) mod G."""
    G = grid.G
    j = np.arange(G, dtype=np.int64)
    pos = (d * j + phase) % G
    idx = np.argsort(pos, kind="stable")[:m_cells]
    mk = np.zeros(G, dtype=bool)
    mk[idx] = True
    return mk

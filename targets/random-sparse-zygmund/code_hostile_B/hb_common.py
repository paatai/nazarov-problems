"""Independent helpers for the hostile audit B (no import from code_B)."""
import os

os.environ.setdefault("OMP_NUM_THREADS", "2")
os.environ.setdefault("OPENBLAS_NUM_THREADS", "2")
os.environ.setdefault("MKL_NUM_THREADS", "2")

import numpy as np
from math import comb


def c_turan(J, m):
    """[P, Lemma 2.3]: c_J(m) = (m/2)(m/28)^(2J-2)."""
    return (m / 2.0) * (m / 28.0) ** (2 * J - 2)


def arc_fhat(a, b, r):
    """Fourier coefficients of chi_[a,b) (0 <= b-a <= 1) at integer array r."""
    r = np.asarray(r)
    out = np.empty(r.shape, dtype=complex)
    z = r == 0
    out[z] = b - a
    rr = r[~z].astype(float)
    out[~z] = (np.exp(-2j * np.pi * rr * a) - np.exp(-2j * np.pi * rr * b)) / (2j * np.pi * rr)
    return out


def union_fhat(arcs, r):
    """Fourier coefficients of a disjoint union of half-open arcs [a,b)."""
    r = np.asarray(r)
    out = np.zeros(r.shape, dtype=complex)
    for a, b in arcs:
        out += arc_fhat(a, b, r)
    return out


def random_partition(k, rng):
    """Partition of T into k half-open arcs: sorted cut points in [0,1)."""
    cuts = np.sort(rng.random(k))
    return cuts  # cells [cuts[i], cuts[i+1]) and the wrap cell [cuts[-1], cuts[0]+1)


def partition_cells(cuts):
    k = len(cuts)
    return [(cuts[i], cuts[i + 1]) if i < k - 1 else (cuts[-1], cuts[0] + 1.0) for i in range(k)]


def cell_index(cuts, y):
    """Index of the cell of y in [0,1) for the partition given by cuts."""
    i = np.searchsorted(cuts, y, side="right") - 1
    return np.where(i < 0, len(cuts) - 1, i)


def gridset_arcs(cut_list, B, D):
    """B^{(D)} = {x : (D_j x)_j in B} as a list of disjoint arcs [a,b) in [0,1).

    cut_list: list of K cut arrays; B: boolean array of shape (k_1,...,k_K); D: K nonzero ints.
    """
    pts = [0.0, 1.0]
    for cuts, d in zip(cut_list, D):
        ad = abs(int(d))
        for c in cuts:
            for t in range(ad):
                if d > 0:
                    pts.append(((c + t) / ad) % 1.0)
                else:
                    pts.append(((1.0 - c + t) / ad) % 1.0)
    pts = np.unique(np.array(pts))
    mids = 0.5 * (pts[:-1] + pts[1:])
    idx = []
    for cuts, d in zip(cut_list, D):
        y = (d * mids) % 1.0
        idx.append(cell_index(cuts, y))
    member = B[tuple(idx)]
    arcs = []
    for lo, hi, inside in zip(pts[:-1], pts[1:], member):
        if not inside or hi <= lo:
            continue
        if arcs and abs(arcs[-1][1] - lo) < 1e-15:
            arcs[-1] = (arcs[-1][0], hi)
        else:
            arcs.append((lo, hi))
    return arcs


def random_A(n, p, rng):
    N = int(np.floor(n ** p))
    return np.sort(rng.choice(np.arange(1, n + 1), size=N, replace=False))


def gram_from_fhat(A, fh_fun):
    """T[i,j] = hat chi(A[j]-A[i]); fh_fun maps an integer array to coefficients."""
    diff = A[None, :] - A[:, None]
    return fh_fun(diff)


def clusters(A, S):
    """Components of the graph on A with edges a~a' iff a'-a in S (S symmetric set of ints)."""
    S = set(int(x) for x in S)
    Aset = {int(a): i for i, a in enumerate(A)}
    parent = list(range(len(A)))

    def find(i):
        while parent[i] != i:
            parent[i] = parent[parent[i]]
            i = parent[i]
        return i

    for i, a in enumerate(A):
        for d in S:
            if d > 0 and int(a) + d in Aset:
                ri, rj = find(i), find(Aset[int(a) + d])
                if ri != rj:
                    parent[ri] = rj
    comps = {}
    for i in range(len(A)):
        comps.setdefault(find(i), []).append(i)
    return list(comps.values())


def fejer_weights(L):
    nu = np.arange(-L, L + 1)
    return nu, 1.0 - np.abs(nu) / (L + 1.0)

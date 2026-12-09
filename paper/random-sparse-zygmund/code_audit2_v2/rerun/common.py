"""Shared helpers for the constructor-B numerics (numpy/scipy only, <= 2 threads).

lambda(E, A) = smallest eigenvalue of T_E^A = (chi_E^(a'-a))_{a,a' in A}; it equals
min_{f in L^2_A} int_E |f|^2 / ||f||^2.  All Fourier coefficients below are exact for the set
that is actually used (a finite union of arcs, or a union of grid cells), so every reported
value is the exact constant 1/C(E, A) of an explicit set E (up to floating point).
"""
import os

os.environ.setdefault("OMP_NUM_THREADS", "2")
os.environ.setdefault("OPENBLAS_NUM_THREADS", "2")
os.environ.setdefault("MKL_NUM_THREADS", "2")

import numpy as np
from scipy.linalg import eigh


def random_A(n, p, rng):
    N = int(np.floor(n ** p))
    return np.sort(rng.choice(np.arange(1, n + 1), size=N, replace=False)), N


def arcs_fhat(lo, hi, n):
    """Exact chi_E^(r), 0 <= r < n, for E = union of disjoint arcs [lo_k, hi_k) (lengths < 1)."""
    lo = np.asarray(lo, float)
    hi = np.asarray(hi, float)
    out = np.empty(n, complex)
    out[0] = np.sum(hi - lo)
    r = np.arange(1, n)
    chunk = max(1, int(2e7 // max(1, lo.size)))
    for s in range(0, r.size, chunk):
        rr = r[s:s + chunk, None]
        num = np.exp(-2j * np.pi * rr * lo[None, :]) - np.exp(-2j * np.pi * rr * hi[None, :])
        out[s + 1:s + 1 + rr.shape[0]] = num.sum(axis=1) / (2j * np.pi * rr[:, 0])
    return out


def cells_fhat(mask, n):
    """Exact chi_E^(r), 0 <= r < n, for E = union of cells [j/G,(j+1)/G) with mask[j] True."""
    G = mask.size
    r = np.arange(n)
    with np.errstate(divide="ignore", invalid="ignore"):
        cell = np.where(r == 0, 1.0 / G, (1 - np.exp(-2j * np.pi * r / G)) / (2j * np.pi * r))
    return np.fft.fft(mask.astype(float))[r % G] * cell


def gram(A, fh):
    """T_E^A from chi_E^(r), r >= 0 (chi_E^(-r) = conj chi_E^(r))."""
    D = A[None, :] - A[:, None]
    M = np.where(D >= 0, fh[np.abs(D)], np.conj(fh[np.abs(D)]))
    return M


def lam_min(M, vec=False):
    if vec:
        w, v = eigh(M, subset_by_index=[0, 0])
        return w[0], v[:, 0]
    return eigh(M, eigvals_only=True, subset_by_index=[0, 0])[0]


def periodic_arcs(D, center, half):
    """{x : ||D x - center|| <= half} as sorted disjoint arcs in [0,1) (half < 1/2)."""
    j = np.arange(D)
    lo = ((j + center - half) / D) % 1.0
    hi = lo + 2.0 * half / D
    return normalize_arcs(lo, hi)


def normalize_arcs(lo, hi):
    """Split arcs crossing 1, sort, merge overlaps; returns arrays in [0,1)."""
    lo = np.asarray(lo, float)
    hi = np.asarray(hi, float)
    cross = hi > 1.0
    lo2 = np.concatenate([lo[~cross], lo[cross], np.zeros(cross.sum())])
    hi2 = np.concatenate([hi[~cross], np.ones(cross.sum()), hi[cross] - 1.0])
    order = np.argsort(lo2)
    lo2, hi2 = lo2[order], hi2[order]
    out_lo, out_hi = [], []
    for a, b in zip(lo2, hi2):
        if out_hi and a <= out_hi[-1]:
            out_hi[-1] = max(out_hi[-1], b)
        else:
            out_lo.append(a)
            out_hi.append(b)
    return np.array(out_lo), np.array(out_hi)


def intersect_arcs(lo1, hi1, lo2, hi2):
    """Intersection of two sorted disjoint arc lists in [0,1)."""
    i = j = 0
    lo, hi = [], []
    while i < lo1.size and j < lo2.size:
        a = max(lo1[i], lo2[j])
        b = min(hi1[i], hi2[j])
        if a < b:
            lo.append(a)
            hi.append(b)
        if hi1[i] < hi2[j]:
            i += 1
        else:
            j += 1
    return np.array(lo), np.array(hi)


def bohr2(D1, D2, h1, h2):
    """{x : ||D1 x|| <= h1, ||D2 x|| <= h2} as arcs (a box in T^2 pulled back by (D1, D2))."""
    l1, u1 = periodic_arcs(D1, 0.0, h1)
    l2, u2 = periodic_arcs(D2, 0.0, h2)
    return intersect_arcs(l1, u1, l2, u2)


def c_turan(J, m):
    return 0.5 * m * (m / 28.0) ** (2 * J - 2)

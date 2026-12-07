"""Wiener norm ||c||_W = int_{T^n} |sum_k c_k e(k.x)| dx for finitely supported c on Z^n (n = 1, 2).

Riemann sum on a uniform grid of G points per axis (FFT).  For a trigonometric polynomial F of degree d per axis,
|F| is Lipschitz, and the grid sum converges as G grows; callers compare G and 2G to estimate the quadrature error.
Single-threaded (numpy's pocketfft).  Evidence only.
"""
import os

os.environ.setdefault("OMP_NUM_THREADS", "1")
os.environ.setdefault("OPENBLAS_NUM_THREADS", "1")
os.environ.setdefault("MKL_NUM_THREADS", "1")

import numpy as np


def _grid_size(extent, oversample, minimum=64):
    g = max(minimum, int(oversample * extent))
    return 1 << (g - 1).bit_length()


def wiener_norm_1d(coeffs: dict, oversample=16):
    """coeffs: {k: c_k} with integer keys."""
    if not coeffs:
        return 0.0
    ks = np.fromiter(coeffs.keys(), dtype=np.int64)
    vs = np.array([coeffs[k] for k in ks], dtype=complex)
    lo = ks.min()
    ext = ks.max() - lo + 1
    G = _grid_size(ext, oversample)
    a = np.zeros(G, dtype=complex)
    np.add.at(a, ks - lo, vs)
    return float(np.abs(np.fft.fft(a)).mean())


def wiener_norm_2d(coeffs: dict, oversample=8, max_grid=1 << 13):
    """coeffs: {(k1, k2): c_k}."""
    if not coeffs:
        return 0.0
    ks = np.array(list(coeffs.keys()), dtype=np.int64)
    vs = np.array([coeffs[tuple(k)] for k in ks], dtype=complex)
    lo = ks.min(axis=0)
    ext = ks.max(axis=0) - lo + 1
    G1 = min(max_grid, _grid_size(ext[0], oversample))
    G2 = min(max_grid, _grid_size(ext[1], oversample))
    a = np.zeros((G1, G2), dtype=complex)
    np.add.at(a, (ks[:, 0] - lo[0], ks[:, 1] - lo[1]), vs)
    return float(np.abs(np.fft.fft2(a)).mean())


def set_norm_2d(points, oversample=8):
    return wiener_norm_2d({tuple(p): 1.0 for p in points}, oversample=oversample)


def set_norm_1d(points, oversample=16):
    return wiener_norm_1d({int(p): 1.0 for p in points}, oversample=oversample)

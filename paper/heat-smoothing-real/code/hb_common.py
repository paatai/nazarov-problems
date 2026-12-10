"""Shared helpers for the hostile audit B checks (cube {-1,1}^n, index bit i set <=> x_i = -1)."""
import os

os.environ.setdefault("OMP_NUM_THREADS", "1")
os.environ.setdefault("OPENBLAS_NUM_THREADS", "1")
os.environ.setdefault("MKL_NUM_THREADS", "1")
import numpy as np


def popcounts(n):
    N = 1 << n
    pc = np.zeros(N, dtype=np.int64)
    for i in range(n):
        pc += (np.arange(N) >> i) & 1
    return pc


def wht(v):
    """Unnormalised Walsh-Hadamard transform along the last axis: out[S] = sum_x (-1)^{|S & x|} v[x]."""
    v = np.array(v, copy=True)
    N = v.shape[-1]
    h = 1
    lead = v.shape[:-1]
    while h < N:
        v = v.reshape(lead + (N // (2 * h), 2, h))
        a = v[..., 0, :].copy()
        b = v[..., 1, :]
        v[..., 0, :] = a + b
        v[..., 1, :] = a - b
        v = v.reshape(lead + (N,))
        h *= 2
    return v


def flips(n):
    idx = np.arange(1 << n)
    return [idx ^ (1 << i) for i in range(n)]


def coeffs(g):
    return wht(g) / g.shape[-1]


def from_coeffs(c):
    return wht(c)


def degree(g, tol=1e-9):
    n = int(np.log2(g.shape[-1]))
    c = coeffs(g)
    pc = popcounts(n)
    scale = max(np.max(np.abs(c)), 1e-300)
    nz = np.abs(c) > tol * scale
    return int(pc[nz].max()) if nz.any() else 0


def dirichlet(h):
    """E(h) = sum_S |S| hat h(S)^2 (h real or complex: |hat h|^2)."""
    n = int(np.log2(h.shape[-1]))
    c = coeffs(h)
    return float(np.sum(popcounts(n) * np.abs(c) ** 2))


def D(g, fl, i):
    return (g - g[..., fl[i]]) / 2


def sum_inf_p(g, fl, p):
    return sum(np.mean(np.abs(D(g, fl, i)) ** p, axis=-1) for i in range(len(fl)))


def lap(g, fl):
    return sum(D(g, fl, i) for i in range(len(fl)))


def normp_p(g, p):
    return np.mean(np.abs(g) ** p, axis=-1)

"""Numerical evidence (not proof) for claim T3 of the trig-variance brief.

For the rescaled field F_L(u) = f_L(u/L) with spectral measure mu_L = D^{-1} sum_{k in Lambda_L} delta_{k/L}
(cube or ball cutoff) this script computes, on grids of displacements w in Q_L = [-pi L, pi L]^m,
  - B(w) = Cov(U(0), U(w)), U = (F, grad F), from exact trigonometric sums;
  - S(w) = A - B^T A^{-1} B, S~(w) = A^{-1/2} S A^{-1/2} and its two smallest eigenvalues;
  - the decay constant  max_w |w|_inf * max_{|alpha|<=2} |d^alpha k_L(w)|   (claim T3(c)).
By the hyperoctahedral symmetry of Lambda_L the spectrum of S~(w) is invariant under signed permutations of w,
so only 0 <= w_m <= ... <= w_1 <= pi L is scanned.

Usage: nice -n 10 python3 two_point_scan.py   (uses at most 2 BLAS threads)
"""
import os
os.environ.setdefault("OMP_NUM_THREADS", "2")
os.environ.setdefault("OPENBLAS_NUM_THREADS", "2")
os.environ.setdefault("MKL_NUM_THREADS", "2")
import itertools
import time
import numpy as np


def lattice(m, L, cutoff):
    r = np.arange(-L, L + 1)
    K = np.array(list(itertools.product(r, repeat=m)), dtype=float)
    if cutoff == "ball":
        K = K[(K ** 2).sum(1) <= L * L + 1e-9]
    return K


def kernel_derivs(K, L, W, chunk=1500):
    """Return k (n,), grad (n,m), hess (n,m,m) of k_L at the rows of W."""
    m = K.shape[1]
    D = K.shape[0]
    Ks = K / L
    pairs = [(i, j) for i in range(m) for j in range(i, m)]
    Mcos = np.column_stack([np.ones(D)] + [Ks[:, i] * Ks[:, j] for (i, j) in pairs]) / D
    Msin = Ks / D
    n = W.shape[0]
    k = np.empty(n)
    g = np.empty((n, m))
    h = np.empty((n, m, m))
    for s in range(0, n, chunk):
        ph = W[s:s + chunk] @ Ks.T
        C = np.cos(ph) @ Mcos
        S = np.sin(ph) @ Msin
        k[s:s + chunk] = C[:, 0]
        g[s:s + chunk] = -S
        for c, (i, j) in enumerate(pairs):
            h[s:s + chunk, i, j] = -C[:, 1 + c]
            h[s:s + chunk, j, i] = -C[:, 1 + c]
    return k, g, h


def spectra(K, L, W):
    m = K.shape[1]
    D = K.shape[0]
    lam = (K[:, 0] ** 2).sum() / D / L ** 2
    A = np.diag([1.0] + [lam] * m)
    Ainv = np.linalg.inv(A)
    Aih = np.diag(1 / np.sqrt(np.diag(A)))
    k, g, h = kernel_derivs(K, L, W)
    n = W.shape[0]
    B = np.zeros((n, m + 1, m + 1))
    B[:, 0, 0] = k
    B[:, 0, 1:] = g
    B[:, 1:, 0] = -g
    B[:, 1:, 1:] = -h
    S = A[None] - np.einsum("nji,jk,nkl->nil", B, Ainv, B)
    St = Aih[None] @ S @ Aih[None]
    ev = np.linalg.eigvalsh(St)
    der = np.maximum(np.abs(k), np.maximum(np.abs(g).max(1), np.abs(h).reshape(n, -1).max(1)))
    return ev, der, lam


def grid(m, L, fine=0.05, coarse=0.25, Rmid=12.0):
    """Points with 0 <= w_m <= ... <= w_1 <= pi L: fine spacing for w_1 <= Rmid, coarse beyond,
    plus a log-spaced near-diagonal family along several directions."""
    top = np.pi * L
    a = np.arange(0.0, min(Rmid, top) + 1e-12, fine)
    b = np.arange(Rmid, top + 1e-12, coarse) if top > Rmid else np.array([])
    ax = np.unique(np.concatenate([a, b, [top]]))
    pts = np.array([p for p in itertools.product(ax, repeat=m) if all(p[i] >= p[i + 1] for i in range(m - 1))])
    pts = pts[np.abs(pts).max(1) > 0]
    rng = np.random.default_rng(1)
    dirs = np.abs(rng.normal(size=(12, m)))
    dirs = np.vstack([dirs, np.eye(m)[0], np.ones(m)])
    dirs = -np.sort(-dirs, axis=1)
    dirs /= np.linalg.norm(dirs, axis=1, keepdims=True)
    rs = np.logspace(-3, 0, 25)
    near = (rs[:, None, None] * dirs[None]).reshape(-1, m)
    return np.vstack([pts, near])


def report(m, cutoff, Ls, **gkw):
    print(f"\n=== m={m}, cutoff={cutoff} ===")
    print(" L     D     lam'    min s2/min(|w|,1)^2  argmin|w|   min s1 on |w|>=1   min s2 on |w|>=1   max |w|_inf*maxder   time")
    for L in Ls:
        t0 = time.time()
        K = lattice(m, L, cutoff)
        W = grid(m, L, **gkw)
        ev, der, lam = spectra(K, L, W)
        r = np.linalg.norm(W, axis=1)
        q = ev[:, 1] / np.minimum(r, 1.0) ** 2
        i = np.argmin(q)
        far = r >= 1.0
        s1far = ev[far, 0].min() if far.any() else np.nan
        s2far = ev[far, 1].min() if far.any() else np.nan
        cdec = (np.abs(W).max(1) * der).max()
        print(f"{L:3d} {K.shape[0]:6d} {lam:7.4f}   {q.min():10.4f}          {r[i]:8.4f}   {s1far:12.3e}     {s2far:12.3e}      {cdec:8.4f}      {time.time()-t0:6.1f}s")


def degeneracy_L1():
    print("\n=== L = 1 controls (T3(a) needs L >= 2) ===")
    for m in (2, 3):
        K = lattice(m, 1, "cube")
        W = np.zeros((1, m)); W[0, 0] = np.pi
        ev, _, _ = spectra(K, 1, W)
        print(f"cube  m={m}, L=1, w=(pi,0,..): eigenvalues of S~ = {np.array2string(ev[0], precision=3)}")
        K = lattice(m, 1, "ball")
        W = np.array([[0.7] + [0.3] * (m - 1)])
        ev, _, _ = spectra(K, 1, W)
        print(f"ball  m={m}, L=1, D={K.shape[0]} < 2m+2={2*m+2}: eigenvalues of S~ at w=(0.7,0.3,..) = {np.array2string(ev[0], precision=3)}")
    for m in (2, 3):
        for cutoff in ("cube", "ball"):
            K = lattice(m, 2, cutoff)
            W = np.zeros((1, m)); W[0, 0] = 2 * np.pi
            ev, _, _ = spectra(K, 2, W)
            print(f"{cutoff:4s}  m={m}, L=2, w=(2pi,0,..) [the point x=(pi,0,..) of T^m]: eigenvalues of S~ = {np.array2string(ev[0], precision=3)}")


if __name__ == "__main__":
    np.set_printoptions(linewidth=150)
    degeneracy_L1()
    report(2, "cube", [2, 3, 4, 6, 10, 20, 40])
    report(2, "ball", [2, 3, 4, 6, 10, 20, 40])
    report(3, "cube", [2, 3, 4, 6], fine=0.1, coarse=0.5, Rmid=8.0)
    report(3, "ball", [2, 3, 4, 6, 8], fine=0.1, coarse=0.5, Rmid=8.0)

"""Paper audit 2 (N109, version 1): sup over u of |B(a,b)(u)| / (||a|| ||b||) for the saved pairs (L = 13, 15, 17),
and a robustness check of the computed nu_3.

The paper (Sec. 1.4 and Sec. 6.3) reports the maximum over 300 random directions (1.1e-4 for L = 17) and says that it
estimates the supremum from below.  Here the supremum is estimated by a dense Fibonacci grid on a hemisphere (B(a,b) is
even in u) followed by local maximization from the best grid points.  The basis functions and the pair coefficients
are those of code/code_A (imported read-only); the circle rule uses 4L+8 points (exact for degree <= 2L-2).
Second part: 200 random starts of the alternating minimization for nu_3 (L2-normalized, L = 3).
Run: python3 pair_sup_check.py
"""
import os, sys, time
os.environ.setdefault("OMP_NUM_THREADS", "1"); os.environ.setdefault("OPENBLAS_NUM_THREADS", "1")
import numpy as np
from scipy.optimize import minimize

CODE_A = "/workspace/paper/bonnesen-klee-uniqueness/code/code_A"
sys.dont_write_bytecode = True
sys.path.insert(0, CODE_A)
import bilinear_checks as bc  # noqa: E402


def B_at(U, degs, a, b, n_th):
    out = []
    for i in range(0, len(U), 1500):
        Bs = bc.Basis(degs, U[i:i + 1500], n_th)
        A = np.tensordot(a, Bs.Gc, axes=(0, 0)); Bv = np.tensordot(b, Bs.Gc, axes=(0, 0))
        out.append((2 * np.pi / n_th) * np.sum(A * Bv, 1))
    return np.concatenate(out)


def fib_hemisphere(n):
    i = np.arange(n) + 0.5
    z = i / n                                  # z in (0,1): upper hemisphere
    phi = np.pi * (1 + 5**0.5) * i
    r = np.sqrt(1 - z**2)
    return np.stack([r * np.cos(phi), r * np.sin(phi), z], 1)


def sup_for_pair(L, ngrid=24000, nloc=15):
    t0 = time.time()
    dat = np.loadtxt(os.path.join(CODE_A, f"pair_L{L}.txt"))
    deg, a, b = dat[:, 0].astype(int), dat[:, 1], dat[:, 2]
    degs = sorted(set(deg.tolist()))
    n_th = 4 * L + 8
    U = fib_hemisphere(ngrid)
    vals = np.abs(B_at(U, degs, a, b, n_th))
    na, nb = np.linalg.norm(a), np.linalg.norm(b)
    idx = np.argsort(-vals)[:nloc]

    def negB(x):
        th, ph = x
        u = np.array([[np.sin(th) * np.cos(ph), np.sin(th) * np.sin(ph), np.cos(th)]])
        return -abs(B_at(u, degs, a, b, n_th)[0])

    best = vals[idx[0]]
    for j in idx:
        u = U[j]
        x0 = [np.arccos(np.clip(u[2], -1, 1)), np.arctan2(u[1], u[0])]
        r = minimize(negB, x0, method="Nelder-Mead", options={"xatol": 1e-10, "fatol": 1e-16, "maxiter": 400})
        best = max(best, -r.fun)
    Ur = np.random.default_rng(5).normal(size=(300, 3)); Ur /= np.linalg.norm(Ur, axis=1, keepdims=True)
    samp = np.max(np.abs(B_at(Ur, degs, a, b, n_th)))
    print(f"L={L}: ||a||={na:.4f} ||b||={nb:.4f}; max over 300 random u (seed 5): {samp/(na*nb):.3e}; "
          f"max over {ngrid} grid points: {vals.max()/(na*nb):.3e}; after local maximization: {best/(na*nb):.3e} "
          f"(ratio sup/sampled = {best/samp:.2f}); L2 norm of B(a,b) over S^2 from the grid: "
          f"{np.sqrt(4*np.pi*np.mean(vals**2)):.3e} [{time.time()-t0:.0f}s]", flush=True)


def nu3_restarts(starts=200):
    L = 3
    degs = [3]
    U, W = bc.quad(4 * L + 2, half=True)
    n_th = 2 * L + 2
    Bs = bc.Basis(degs, U, n_th)
    D = len(Bs.deg); sw = np.sqrt(W)
    rng = np.random.default_rng(777)
    vals = []
    for _ in range(starts):
        v, _, _ = bc.alt_min(Bs.Gc, sw, n_th, D, np.ones(D), rng)
        vals.append(v)
    vals = np.sort(vals)
    print(f"nu_3 (L2-normalized), {starts} random starts: min {vals[0]:.5f}, 5th smallest {vals[4]:.5f}, median "
          f"{np.median(vals):.5f}; nu_3/sqrt(4 pi) = {vals[0]/np.sqrt(4*np.pi):.4f}", flush=True)


if __name__ == "__main__":
    for L in (13, 15, 17):
        sup_for_pair(L)
    nu3_restarts()

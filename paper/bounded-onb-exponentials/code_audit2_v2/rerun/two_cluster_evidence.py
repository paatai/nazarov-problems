"""Numerical evidence for Section 6 (the two-cluster problem) with the fixed weight w = 1_[-1,2].

Frequency sets (spacing 0.05 inside clusters):
  two clusters, D = n   : {0.05 j : j < n} u {n + 0.05 j : j < n},     N = 2n
  two clusters, D = n/2 : {0.05 j : j < n} u {n/2 + 0.05 j : j < n},   N = 2n
  progression           : {0.05 j : j < N}
For each set, on grids of I = [0, 1]:
  GS     = sup_I of the frequency-ordered Gram-Schmidt basis of L^2(-1, 2);
  lambda = max_I (K(x, x)/N)^(1/2), where K(x, x) = sum_j |u_j(x)|^2 does not depend on the orthonormal basis; it is a
           lower bound for max_j sup_I |u_j| over all L^2(-1, 2)-orthonormal bases;
  opt    = sup_I of a numerically optimised L^2(-1, 2)-orthonormal basis V U: max_{grid, j} |(V U)(x, j)| is minimised
           over unitary U by Riemannian gradient descent (Cayley retraction) on L^p norms, p = 8, 16, 32, 64, on a coarse
           grid; the optimised U is then evaluated on a finer grid ("opt fine").
The Gram matrices have condition numbers far beyond 1e16, so the Cholesky factorisation and the evaluation of the
Gram-Schmidt basis are done with mpmath (300 or 420 digits); a precision check repeats one evaluation with more digits.
Evidence only.  Run:  nice -n 10 python3 two_cluster_evidence.py
"""
import os

for _v in ("OMP_NUM_THREADS", "OPENBLAS_NUM_THREADS", "MKL_NUM_THREADS"):
    os.environ[_v] = "1"

import time
import numpy as np
import mpmath as mp

T0 = time.time()
OUT = open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "two_cluster_evidence_output.txt"), "w")


def say(s=""):
    print(s, flush=True)
    OUT.write(s + "\n")
    OUT.flush()


def gs_values(xis, ngrid, dps):
    """Values on the grid i/(ngrid-1) of the frequency-ordered Gram-Schmidt basis of span{e^{i xi x}} in L^2(-1, 2)."""
    with mp.workdps(dps):
        X = [mp.mpf(x) for x in xis]
        N = len(X)
        G = mp.matrix(N, N)
        for j in range(N):
            G[j, j] = mp.mpf(3)
            for k in range(j + 1, N):
                t = X[k] - X[j]
                G[j, k] = (mp.expj(2 * t) - mp.expj(-t)) / (mp.mpc(0, 1) * t)   # <e_{xi_k}, e_{xi_j}>
                G[k, j] = mp.conj(G[j, k])
        Linv = mp.inverse(mp.cholesky(G))                                      # u_m = sum_{j<=m} conj(Linv[m, j]) e_{xi_j}
        A = [[mp.conj(Linv[m, j]) for j in range(m + 1)] for m in range(N)]
        vals = np.zeros((ngrid, N), complex)
        for i in range(ngrid):
            x = mp.mpf(i) / (ngrid - 1)
            ex = [mp.expj(X[j] * x) for j in range(N)]
            for m in range(N):
                vals[i, m] = complex(mp.fsum(A[m][j] * ex[j] for j in range(m + 1)))
    return vals


def optimise(V, iters):
    N = V.shape[1]
    U = np.eye(N, dtype=complex)
    best = np.abs(V).max()
    for p in (8, 16, 32, 64):
        lr = 0.5
        for _ in range(iters // 4):
            M = V @ U
            Aabs = np.abs(M)
            s = Aabs.max()
            f0 = np.sum((Aabs / s) ** p) ** (1 / p)
            Gr = V.conj().T @ ((Aabs / s) ** (p - 2) * M)
            Om = U.conj().T @ Gr
            Om = (Om - Om.conj().T) / 2
            Om /= max(np.abs(Om).max(), 1e-300)
            for _ in range(20):
                Un = U @ np.linalg.solve(np.eye(N) + lr / 2 * Om, np.eye(N) - lr / 2 * Om)
                if np.sum((np.abs(V @ Un) / s) ** p) ** (1 / p) < f0:
                    U = Un
                    lr *= 1.2
                    break
                lr /= 2
            best = min(best, np.abs(V @ U).max())
    return best, U


def configs():
    e = mp.mpf("0.05")
    for n in (8, 16, 32):
        yield "two clusters, D = n", [e * j for j in range(n)] + [n + e * j for j in range(n)], 300, 161, 1601, 3000
    for n in (8, 16, 32):
        yield "two clusters, D = n/2", [e * j for j in range(n)] + [mp.mpf(n) / 2 + e * j for j in range(n)], 300, 161, \
            1601, 3000
    for N in (16, 32, 64):
        yield "progression, step 0.05", [e * j for j in range(N)], 300, 161, 1601, 3000
    n = 64
    yield "two clusters, D = n", [e * j for j in range(n)] + [n + e * j for j in range(n)], 420, 241, 1201, 4000


say("two_cluster_evidence.py -- Section 6, weight 1_[-1,2]")
say("=" * 100)
say(f"{'configuration':24s} {'N':>4} {'GS':>7} {'opt':>7} {'opt fine':>9} {'lambda':>7} {'opt/lambda':>10} {'time':>7}")
for name, xis, dps, ncoarse, nfine, iters in configs():
    t0 = time.time()
    Vc = gs_values(xis, ncoarse, dps)
    opt, U = optimise(Vc, iters)
    Vf = gs_values(xis, nfine, dps)
    lam = np.sqrt((np.abs(Vf) ** 2).sum(axis=1).max() / len(xis))
    optf = np.abs(Vf @ U).max()
    say(f"{name:24s} {len(xis):4d} {np.abs(Vf).max():7.4f} {opt:7.4f} {optf:9.4f} {lam:7.4f} {optf / lam:10.4f} "
        f"{time.time() - t0:6.0f}s")

say()
say("precision check: Gram-Schmidt values on a coarse grid with more digits")
e = mp.mpf("0.05")
for n, dps in ((32, 300), (64, 420)):
    xis = [e * j for j in range(n)] + [n + e * j for j in range(n)]
    V1 = gs_values(xis, 41, dps)
    V2 = gs_values(xis, 41, dps + 120)
    say(f"  two clusters, D = n, N = {2 * n}: max |values({dps} digits) - values({dps + 120} digits)| = "
        f"{np.abs(V1 - V2).max():.1e}")
say()
say(f"total time {time.time() - T0:.1f} s")
OUT.close()

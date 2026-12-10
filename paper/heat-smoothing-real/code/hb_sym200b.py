"""Hostile audit B: better-conditioned rerun of the symmetric n=200 search (constructor_B.md section 5).
Coordinates v_j = w_j^{1/p} G(j) (so ||g||_p = ||v||_{l^p}); V_k = {w^{1/p} P(j): deg P <= k} gets an l^2-orthonormal basis by
Lanczos with full reorthogonalization on the nodes j = 0..n with weight w^{2/p}. D_1 and Delta are explicit sparse maps on v.
Values are lower bounds for the maxima (local search).  Usage: nice -n 10 python3 hb_sym200b.py n p k1,k2,... [random_starts]
"""
import os

for _v in ("OMP_NUM_THREADS", "OPENBLAS_NUM_THREADS", "MKL_NUM_THREADS"):
    os.environ[_v] = "1"
import sys
import math
import time
import numpy as np
from scipy.optimize import minimize
from scipy.special import gammaln


def basis(n, p, k):
    j = np.arange(n + 1)
    logw = gammaln(n + 1) - gammaln(j + 1) - gammaln(n - j + 1) - n * math.log(2)
    q0 = np.exp(logw / p)
    x = (j - n / 2) / (n / 2)
    Q = np.zeros((n + 1, k + 1))
    Q[:, 0] = q0 / np.linalg.norm(q0)
    for m in range(k):
        v = x * Q[:, m]
        for _ in range(2):
            v -= Q[:, : m + 1] @ (Q[:, : m + 1].T @ v)
        Q[:, m + 1] = v / np.linalg.norm(v)
    return Q, np.exp(logw)


def ops(n, p):
    j = np.arange(n + 1, dtype=float)
    L = np.zeros((n + 1, n + 1))
    for jj in range(n + 1):
        L[jj, jj] = n / 2
        if jj >= 1:
            L[jj, jj - 1] = -0.5 * jj * ((n - jj + 1) / jj) ** (1 / p)
        if jj <= n - 1:
            L[jj, jj + 1] = -0.5 * (n - jj) * ((jj + 1) / (n - jj)) ** (1 / p)
    M = np.zeros((n, n + 1))
    for jp in range(n):
        M[jp, jp + 1] = 0.5 * (2 * (jp + 1) / n) ** (1 / p)
        M[jp, jp] = -0.5 * (2 * (n - jp) / n) ** (1 / p)
    return L, M


def run(n, p, k, nst, rng):
    Q, w = basis(n, p, k)
    orth = np.max(np.abs(Q.T @ Q - np.eye(k + 1)))
    L, M = ops(n, p)
    A = {"D1": M @ Q, "Lap": L @ Q}

    def f(c, B):
        v = Q @ c
        u = B @ c
        num = np.sum(np.abs(u) ** p)
        den = np.sum(np.abs(v) ** p)
        g = -(B.T @ (np.sign(u) * np.abs(u) ** (p - 1)) / num - Q.T @ (np.sign(v) * np.abs(v) ** (p - 1)) / den)
        return -(math.log(num) - math.log(den)) / p, g

    out = {"orth": orth}
    for mode, B in A.items():
        best = 0.0
        starts = [rng.standard_normal(k + 1) for _ in range(nst)]
        for j0 in np.linspace(0, n // 2, 8).astype(int):
            starts.append(Q[j0, :].copy())
        starts.append(np.eye(k + 1)[k])
        for c0 in starts:
            r = minimize(f, c0 / np.linalg.norm(c0), args=(B,), jac=True, method="L-BFGS-B", options={"maxiter": 20000})
            best = max(best, math.exp(-r.fun))
        out[mode] = best
    return out


if __name__ == "__main__":
    n = int(sys.argv[1])
    p = float(sys.argv[2])
    ks = [int(x) for x in sys.argv[3].split(",")]
    nst = int(sys.argv[4]) if len(sys.argv) > 4 else 12
    rng = np.random.default_rng(4242)
    for k in ks:
        t0 = time.time()
        o = run(n, p, k, nst, rng)
        print(f"n={n} p={p} k={k}: orth_err={o['orth']:.1e}  r_1={o['D1']:.4f} (r_1/sqrt(k/n)={o['D1'] / math.sqrt(k / n):.3f}), "
              f"r_Delta/n={o['Lap'] / n:.4f}, r_Delta/k={o['Lap'] / k:.3f}  [{time.time() - t0:.0f}s]", flush=True)

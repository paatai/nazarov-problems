"""Hostile audit B: independent spot check of the symmetric n=200 numerics of constructor_B.md section 5
(r_1 = max ||D_1 g||_p/||g||_p and r_Delta = max ||Delta g||_p/||g||_p over symmetric g of degree <= k).
Basis: Krawtchouk polynomials orthonormal for Bin(n,1/2) (eigenfunctions of Delta), L-BFGS-B with analytic gradient.
Values are lower bounds for the maxima (local search).  Usage: nice -n 10 python3 hb_sym200.py n p k1,k2,... [starts]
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


def kraw(n, K):
    j = np.arange(n + 1, dtype=float)
    V = np.zeros((K + 1, n + 1))
    V[0] = 1.0
    if K >= 1:
        V[1] = (n - 2 * j) / math.sqrt(n)
    for m in range(1, K):
        V[m + 1] = ((n - 2 * j) * V[m] - math.sqrt(m * (n - m + 1)) * V[m - 1]) / math.sqrt((m + 1) * (n - m))
    return V


def binw(n):
    j = np.arange(n + 1)
    return np.exp(gammaln(n + 1) - gammaln(j + 1) - gammaln(n - j + 1) - n * math.log(2))


def run(n, p, k, nst, rng):
    V = kraw(n, k)
    w = binw(n)
    w1 = binw(n - 1)
    lev = np.arange(k + 1, dtype=float)
    Dif = (V[:, 1:] - V[:, :-1]) / 2  # D_1 g as a function of j' ~ Bin(n-1)

    def lp(G, ww):
        return np.sum(ww * np.abs(G) ** p)

    def neg_log(c, mode):
        G = c @ V
        if mode == "D1":
            H = c @ Dif
            num, ww = lp(H, w1), w1
            dnum = Dif @ (ww * p * np.sign(H) * np.abs(H) ** (p - 1))
        else:
            H = (lev * c) @ V
            num, ww = lp(H, w), w
            dnum = lev * (V @ (ww * p * np.sign(H) * np.abs(H) ** (p - 1)))
        den = lp(G, w)
        dden = V @ (w * p * np.sign(G) * np.abs(G) ** (p - 1))
        return -(math.log(num) - math.log(den)) / p, -(dnum / num - dden / den) / p

    out = {}
    for mode in ("D1", "Lap"):
        best = 0.0
        starts = [rng.standard_normal(k + 1) for _ in range(nst)]
        for j0 in np.linspace(0, n // 2, 8).astype(int):
            starts.append(V[:, j0] * np.sqrt(w[j0]))
        starts.append(np.eye(k + 1)[k])
        for c0 in starts:
            c0 = c0 / np.linalg.norm(c0)
            try:
                r = minimize(neg_log, c0, args=(mode,), jac=True, method="L-BFGS-B", options={"maxiter": 5000})
                best = max(best, math.exp(-r.fun))
            except (FloatingPointError, ValueError, OverflowError):
                pass
        out[mode] = best
    return out


if __name__ == "__main__":
    n = int(sys.argv[1])
    p = float(sys.argv[2])
    ks = [int(x) for x in sys.argv[3].split(",")]
    nst = int(sys.argv[4]) if len(sys.argv) > 4 else 12
    rng = np.random.default_rng(2026)
    np.seterr(over="ignore", invalid="ignore")
    for k in ks:
        t0 = time.time()
        o = run(n, p, k, nst, rng)
        print(f"n={n} p={p} k={k}: r_1={o['D1']:.4f} (r_1/sqrt(k/n)={o['D1'] / math.sqrt(k / n):.3f}), "
              f"r_Delta/n={o['Lap'] / n:.4f}, r_Delta/k={o['Lap'] / k:.3f}  [{time.time() - t0:.0f}s]", flush=True)

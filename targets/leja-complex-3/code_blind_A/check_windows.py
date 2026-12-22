"""
Curated by Paata Ivanisvili

(a) The abstract step of Lemma 3: random non-negative sequences with M_0 = 0 that satisfy all window inequalities
    avg(M_s..M_{s+j-1}) <= M_s + kappa_j must satisfy (3.1).
(b) Sharpness of the step: the linear program  max M_n  subject to all window inequalities, M >= 0, M_0 = 0,
    compared with the right-hand side of (3.1).
(c) Lemma 1 for roots of unity (circle, A = b = c = 1) and for Chebyshev and random points of [-2,2] (c = 1, b = 1/2).
(d) E.3 on the unit circle with d lambda = cos(m theta) d mu (B = 1, U^lambda(e^{i theta}) = -cos(m theta)/(2m)):
    |sum_{m0<=j<n} cos(m theta_j)|/(2m) <= 2 (M_{m0} + M_n), for greedy and adversarial tau-Leja sequences.
(e) Remark (c) of Section 3 on the unit circle: the first m points are clustered near 1, then the sequence is greedy.
    M_n <= M_m + kappa_{n-m+1} + sum_{t<=n-m} kappa_{t+1}/t  for n > m.

Run:  OPENBLAS_NUM_THREADS=1 nice -n 10 python3 check_windows.py
"""
import math

import numpy as np
from scipy.optimize import linprog
from scipy.sparse import coo_matrix

import check_leja as cl

rng = np.random.default_rng(3)


def rhs31(n, k1, q):
    kap = lambda j: k1 + q * math.log(j)
    return kap(n + 1) + sum(kap(t + 1) / t for t in range(1, n + 1))


def random_sequence(n, k1, q):
    """built from the end: M_{n-t} is the smallest value allowed by the windows that start at n-t, plus random noise;
    finally the sequence is shifted so that M_0 = 0."""
    kap = k1 + q * np.log(np.arange(1, n + 2))
    M = [0.0]
    for t in range(1, n + 1):
        # the window that starts at the new first element and has j elements: (m + sum of the next j-1)/j <= m + kappa_j
        s = np.cumsum(M[::-1])
        j = np.arange(2, t + 2)
        need = np.max((s - j * kap[1:t + 1]) / (j - 1))
        M.append(need + (rng.exponential(0.3) if rng.random() < 0.5 else 0.0))
    M = np.array(M[::-1])
    return M - M[0]


def main():
    k1, q = 1.0, 0.5
    worst = -np.inf
    for n in (5, 20, 100, 300):
        for _ in range(30):
            M = random_sequence(n, k1, q)
            worst = max(worst, M[-1] / rhs31(n, k1, q))
    print(f"(a) random window sequences: max M_n / rhs(3.1) = {worst:.4f}")

    for n in (10, 20, 40, 80):
        rows, cols, vals, rhs = [], [], [], []
        r = 0
        for s in range(n + 1):
            for j in range(2, n - s + 2):
                for i in range(j):
                    rows.append(r); cols.append(s + i); vals.append(1.0 / j - (1.0 if i == 0 else 0.0))
                rhs.append(k1 + q * math.log(j)); r += 1
        obj = np.zeros(n + 1); obj[n] = -1
        res = linprog(obj, A_ub=coo_matrix((vals, (rows, cols)), shape=(r, n + 1)).tocsr(), b_ub=rhs,
                      bounds=[(0, 0)] + [(0, None)] * n, method="highs")
        print(f"(b) n={n:3d}  LP max M_n = {-res.fun:.6f}   rhs(3.1) = {rhs31(n, k1, q):.6f}   "
              f"q/2 log^2 n = {q / 2 * math.log(n) ** 2:.3f}")

    A2 = 1.0
    for n in (2, 5, 30, 200):
        def e(y):
            d = np.abs(y[:, None] - y[None, :]) + np.eye(n)
            return float(np.log(d).sum())
        roots = np.exp(2j * math.pi * np.arange(n) / n)
        cheb = 2 * np.cos(math.pi * np.arange(n) / max(n - 1, 1))
        rnd = rng.uniform(-2, 2, n)
        print(f"(c) n={n:3d}  circle: {e(roots):9.2f} <= {n + n * math.log(n):9.2f}   [-2,2]: Chebyshev {e(cheb):9.2f}, "
              f"random {e(rnd):9.2f} <= {A2 * n + 2 * n * math.log(n):9.2f}")

    z = np.exp(2j * math.pi * np.arange(20000) / 20000)
    for kind, tau in (("greedy", 1.0), ("adversary", 0.3), ("adversary", 0.05), ("random", 0.05)):
        idx, M, _ = cl.leja(z, kind, tau, 600, z[0])
        th = np.angle(z[idx])[:600]
        w = 0.0
        for m in (1, 2, 3, 7):
            S = np.concatenate([[0.0], np.cumsum(np.cos(m * th))]) / (2 * m)
            diff = np.abs(S[None, :] - S[:, None]); den = 2 * (M[None, :601] + M[:601, None])
            iu = np.triu_indices(601, 1)
            w = max(w, float(np.max(diff[iu] / np.maximum(den[iu], 1e-12))))
        print(f"(d) circle {kind:9s} tau={tau:4.2f}: max ratio lhs/rhs in E.3 = {w:.3f}")

    for m in (5, 20, 80):
        logw, M, N = np.zeros(z.size), [0.0], 1500
        nxt = lambda k: 7 * k if k < m else int(np.argmax(logw))
        for k in range(N):
            with np.errstate(divide="ignore"):
                logw = logw + np.log(np.abs(z - z[nxt(k)]))
            M.append(float(logw.max()))
        M = np.array(M); t = np.arange(1, N - m + 1)
        kap = lambda j: 0.5 + 0.5 * np.log(j)
        rhs = M[m] + kap(t + 1) + np.cumsum(kap(t + 1) / t)
        print(f"(e) m={m:3d}: M_m={M[m]:6.2f}, max_(n>m) M_n={M[m + 1:].max():6.2f}, M_{N}={M[N]:5.2f}, "
              f"min slack={np.min(rhs - M[m + 1:]):.2f}")


if __name__ == "__main__":
    main()

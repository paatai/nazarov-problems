"""Audit check of the M <= 2N-4 search in Section 8 (evidence only): log-energy minimisers, perturbations,
and a short greedy climb on M.  Usage: python3 search.py Nmin Nmax seed"""
import sys
import numpy as np
from sk import uniform_points, crit_points

Nmin, Nmax, seed = int(sys.argv[1]), int(sys.argv[2]), int(sys.argv[3])
rng = np.random.default_rng(seed)


def log_energy_min(N, rng, iters=1500):
    X = uniform_points(N, rng)
    for k in range(iters):
        d = X[:, None, :] - X[None, :, :]
        r2 = np.sum(d * d, axis=2) + np.eye(N)
        g = np.sum(d / r2[:, :, None], axis=1)  # minus gradient of -sum log|xi-xj|
        g -= np.sum(g * X, axis=1, keepdims=True) * X
        X = X + 0.05 / N * g
        X /= np.linalg.norm(X, axis=1, keepdims=True)
    return X


def count(A):
    crit, adR = crit_points(A, rng, nrot=4, ngrid=1500)
    M, S = int(np.sum(adR < 1)), int(np.sum(adR > 1))
    return M, S


tot_eval, tot_ph = 0, 0
best = {}
for N in range(Nmin, Nmax + 1):
    bM, viol = 0, 0
    for r in range(3):
        X0 = log_energy_min(N, rng)
        cands = [X0] + [X0 + 0.05 * rng.standard_normal(X0.shape) for _ in range(4)]
        for X in cands:
            X = X / np.linalg.norm(X, axis=1, keepdims=True)
            M, S = count(X)
            tot_eval += 1
            if S - M != N - 2:
                tot_ph += 1
                continue
            viol += M > 2 * N - 4
            if M > bM:
                bM, bX = M, X
    cur, curM = bX, bM
    for step in range(60):
        Y = cur + 0.03 * rng.standard_normal(cur.shape)
        Y /= np.linalg.norm(Y, axis=1, keepdims=True)
        M, S = count(Y)
        tot_eval += 1
        if S - M != N - 2:
            tot_ph += 1
            continue
        viol += M > 2 * N - 4
        if M >= curM:
            cur, curM = Y, M
    bM = max(bM, curM)
    best[N] = bM
    print(f"N={N}: best M={bM} (2N-4={2*N-4}), violations={viol}", flush=True)
print(f"evaluations={tot_eval}, Poincare-Hopf failures (discarded)={tot_ph}")
print("best M:", best)

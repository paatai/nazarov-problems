# Curated by Paata Ivanisvili
"""Local search (heuristic) for a large quotient ||T|| / max(testing constant, A) on small separated trees, r = 1 and r = 2.

Points x_1..x_N = leaves of a binary tree with n generations and ratio delta on a line, kernel 1/(x-y).
r = 1: M_A, M_B scalar, disjoint supports.  r = 2: rank one masses M_A({x}) = v v^T, M_B({x}) = w w^T, <v,w> = 0 at every point (real).
Testing is done on ALL intervals of consecutive points, for T and its transpose; A = max over siblings as in testing_notes_A.md.
usage: search_ratio.py seconds_per_case
"""
import sys
import time
import numpy as np

budget = float(sys.argv[1]) if len(sys.argv) > 1 else 20.0


def points(n, delta):
    seg = [(0.0, 1.0)]
    for _ in range(n):
        new = []
        for a, h in seg:
            g = h / (1 + 2 * delta)
            c = delta * g
            new += [(a, c), (a + c + g, c)]
        seg = new
    return np.array([a + h / 2 for a, h in seg])


def quotient(V, W, x, ker):
    """V, W: N x r arrays (rows v_j, w_i); T_ij = <v_j,w_i> ker_ij acts on l^2"""
    T = (W @ V.T) * ker
    N, r = V.shape
    nT = np.linalg.norm(T, 2)
    test = 0.0
    for i in range(N):
        for k in range(i + 1, N + 1):
            for (F, M) in ((V[i:k], T[i:k, i:k]), (W[i:k], T[i:k, i:k].T)):
                Q, s, _ = np.linalg.svd(F, full_matrices=False)
                if s[0] < 1e-150: continue
                Q = Q[:, s > 1e-9 * s[0]]
                MQ = M @ Q
                val = np.linalg.norm(MQ, 2) if r > 1 else np.sqrt((MQ ** 2).sum())
                test = max(test, val)
    A, m = 0.0, N
    while m > 1:
        h = m // 2
        for s in range(0, N, m):
            I, J = slice(s, s + h), slice(s + h, s + m)
            d = x[s + h] - x[s + h - 1]
            for (a, b) in ((I, J), (J, I)):
                A = max(A, np.linalg.norm(W[a] @ np.linalg.svd(V[b], full_matrices=False)[2].T
                                          * np.linalg.svd(V[b], full_matrices=False)[1], 2) / d)
        m = h
    return nT / max(test, A)


def build(par, N, r):
    if r == 1:
        side = par[1] > 0
        a = np.exp(np.clip(par[0], -30, 30))
        return (a * side)[:, None], (a * ~side)[:, None]
    ang = par[2]
    v = np.stack([np.cos(ang), np.sin(ang)], 1) * np.exp(np.clip(par[0], -30, 30))[:, None]
    w = np.stack([-np.sin(ang), np.cos(ang)], 1) * np.exp(np.clip(par[1], -30, 30))[:, None]
    return v, w


print(" r  n   N  delta    best quotient found   evaluations")
for delta in (1 / 8, 1 / 3):
    for n in (2, 3, 4):
        x = points(n, delta)
        N = len(x)
        D = x[:, None] - x[None, :]
        ker = np.where(D == 0, 0.0, 1.0 / np.where(D == 0, 1.0, D))
        for r in (1, 2):
            rng = np.random.default_rng(100 * n + r)
            best_all, cnt, t0 = 0.0, 0, time.time()
            while time.time() - t0 < budget:
                par = np.stack([rng.normal(0, 2, N), rng.normal(0, 2, N), rng.uniform(0, np.pi, N)])
                cur = quotient(*build(par, N, r), x, ker)
                step, fail = 1.0, 0
                while step > 1e-2 and time.time() - t0 < budget:
                    q = par + step * rng.normal(size=par.shape) * (rng.uniform(size=par.shape) < 0.3)
                    val = quotient(*build(q, N, r), x, ker)
                    cnt += 1
                    if np.isfinite(val) and val > cur:
                        par, cur, fail = q, val, 0
                    else:
                        fail += 1
                        if fail > 60: step, fail = step * 0.6, 0
                best_all = max(best_all, cur)
            print(f" {r}  {n}  {N:3d}  {delta:.3f}    {best_all:8.4f}            {cnt}", flush=True)

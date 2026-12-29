# Curated by Paata Ivanisvili
"""Check of Theorem B in testing_notes_A.md (rank two, positive kernels).

mu, nu >= 0 with disjoint finite supports on a separated binary tree; J f(x) = int f dmu(y)/(x-y), J: L^2(mu) -> L^2(nu), F = J 1.
T' = sup over intervals I and phi in span{1,F} of ||J*(1_I phi)||^2 / ||1_I phi||^2   (the only input used in the proof).
Printed: the largest values found by random starts + local search of
   ||J||^2 / T',   sup_S ||1_S J 1_S||^2/(T' mu(S)),   sup_S mu(S) int_{S^c} dnu/|x-x_S|^2 / T'     (S = arcs of the tree).
The theorem says that they are bounded by constants which do not depend on the number n of generations.
usage: check_positive_kernels.py seconds_per_case
"""
import sys, time
import numpy as np

budget = float(sys.argv[1]) if len(sys.argv) > 1 else 15.0


def tree(n, delta):
    lev = [[(0.0, 1.0)]]
    for _ in range(n):
        new = []
        for a, h in lev[-1]:
            g = h / (1 + 2 * delta); c = delta * g
            new += [(a, c), (a + c + g, c)]
        lev.append(new)
    return lev, np.array([a + h / 2 for a, h in lev[-1]])


def quantities(logm, side, lev, x):
    N = len(x); m = np.exp(logm)
    mu, nu = m * side, m * ~side
    if not side.any() or side.all(): return None
    D = x[:, None] - x[None, :]
    K = np.where(D == 0, 0, 1 / np.where(D == 0, 1, D))
    J = np.sqrt(nu)[:, None] * K * np.sqrt(mu)[None, :]          # l^2 picture
    F = K @ mu
    Tp = 0.0
    B = np.stack([np.sqrt(nu), np.sqrt(nu) * F], 1)
    for i in range(N):
        for k in range(i + 1, N + 1):
            U, s, _ = np.linalg.svd(B[i:k] / np.maximum(np.abs(B).max(0), 1e-300), full_matrices=False)
            if s[0] == 0: continue
            U = U[:, s > 1e-9 * s[0]]
            Tp = max(Tp, np.linalg.norm(J[i:k].T @ U, 2) ** 2)
    n = len(lev) - 1; direct = tail = 0.0
    for k in range(n + 1):
        w = N >> k
        for j in range(1 << k):
            S = slice(j * w, (j + 1) * w); ms = mu[S].sum()
            if ms == 0: continue
            v = J[S, S] @ np.sqrt(mu[S])
            direct = max(direct, (v ** 2).sum() / ms)
            c = lev[k][j][0] + lev[k][j][1] / 2
            out = np.ones(N, bool); out[S] = False
            tail = max(tail, ms * (nu[out] / (x[out] - c) ** 2).sum())
    return np.linalg.norm(J, 2) ** 2 / Tp, direct / Tp, tail / Tp


print(" n   N   delta   max ||J||^2/T'   max direct/T'   max tail/T'   evaluations")
for delta in (1 / 8, 1 / 20):
    for n in (2, 3, 4, 5):
        lev, x = tree(n, delta); N = len(x)
        rng = np.random.default_rng(n); best = np.zeros(3); cnt = 0; t0 = time.time()
        for target in range(3):
            t1 = time.time()
            while time.time() - t1 < budget / 3:
                scale = rng.uniform(0.5, 1.0) * np.log(1 / delta) * n
                par, side = rng.normal(0, scale, N), rng.uniform(size=N) < rng.uniform(0.2, 0.8)
                cur = quantities(par, side, lev, x)
                if cur is None: continue
                step, fail = 2.0, 0
                while step > 0.05 and time.time() - t1 < budget / 3:
                    q = par + step * rng.normal(size=N) * (rng.uniform(size=N) < 0.4)
                    s2 = side ^ (rng.uniform(size=N) < 0.03)
                    val = quantities(q, s2, lev, x); cnt += 1
                    if val is not None:
                        best = np.maximum(best, val)
                        if val[target] > cur[target]: par, side, cur, fail = q, s2, val, 0; continue
                    fail += 1
                    if fail > 40: step, fail = step * 0.6, 0
        print(f" {n}  {N:3d}  {delta:.3f}   {best[0]:10.4f}      {best[1]:10.4f}     {best[2]:10.4f}     {cnt}", flush=True)

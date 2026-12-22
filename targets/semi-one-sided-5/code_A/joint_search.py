# Curated by Paata Ivanisvili
# Joint search for violations of  log cost_mu(K) <= log D(M,|K|).  The measure lives on the m-th roots of unity (all masses free, total M).
# Exponentiated gradient: d/de log cost(mu + e nu) = int |v|^2 dnu / |v|^2 - nu(T), v the optimal certificate. The head K changes by random swaps.
# Double precision. Usage: joint_search.py seconds seed
import sys, time, math
import numpy as np
from random_test import logD

def delta(muh, Q):
    d = np.zeros(Q + 1, complex); d[0] = 1; a = -2 * np.arange(Q + 1) * muh[:Q + 1]
    for k in range(1, Q + 1): d[k] = np.dot(a[1:k + 1], d[k - 1::-1][:k]) / k
    return d
def cert(d, K):
    # returns log cost and the optimal certificate v (v_0 = 1)
    N = K[-1]; C = np.zeros((N + 1, len(K)), complex)
    for j, k in enumerate(K): C[:k + 1, j] = np.conj(d[k::-1])
    C /= np.linalg.norm(C, axis=0); q, _ = np.linalg.qr(C); e0 = np.zeros(N + 1, complex); e0[0] = 1
    r = e0 - q @ (q.conj().T @ e0); r -= q @ (q.conj().T @ r); s = np.linalg.norm(r) ** 2
    if s < 1e-22: return None, None
    return -0.5 * math.log(s), r / s

if __name__ == "__main__":
    T, seed = float(sys.argv[1]), int(sys.argv[2]); rng = np.random.default_rng(seed); t0 = time.time()
    best = []; runs = 0
    while time.time() - t0 < T:
        runs += 1; n = int(rng.integers(1, 8)); m = int(rng.choice([6, 8, 12, 24, 30, 48])); M = float(np.exp(rng.uniform(math.log(0.3), math.log(8))))
        Qmax = int(rng.choice([12, 24, 48])); K = sorted(rng.choice(np.arange(1, Qmax + 1), n, replace=False).tolist()); lD = logD(M, n)
        F = np.exp(-2j * np.pi * np.outer(np.arange(Qmax + 1), np.arange(m)) / m)     # mu^(q) = F p
        p = rng.dirichlet(np.ones(m) * rng.choice([0.1, 1.0])) * M; eta = 1.0; cur = None
        for it in range(120):
            d = delta(F @ p, K[-1]); lc, v = cert(d, K)
            if lc is None: break
            if cur is not None and lc < cur[0] - 1e-9: eta *= 0.6
            if cur is None or lc > cur[0]: cur = (lc, p.copy(), list(K))
            g = np.abs(np.exp(2j * np.pi * np.outer(np.arange(m), np.arange(len(v))) / m) @ v) ** 2 / (np.abs(v) ** 2).sum()
            p = p * np.exp(eta * (g - (g * p).sum() / M) / max(1.0, g.max())); p *= M / p.sum()
            if it % 10 == 9:                                 # head moves: try random swaps, keep improvements
                for _ in range(6):
                    K2 = K.copy(); i = int(rng.integers(0, n)); k2 = int(rng.integers(1, Qmax + 1))
                    if k2 in K2: continue
                    K2[i] = k2; K2.sort(); lc2, _ = cert(delta(F @ p, K2[-1]), K2)
                    if lc2 is not None and lc2 > cur[0]: K = K2; cur = (lc2, p.copy(), list(K))
        best.append((cur[0] - lD, M, n, m, cur[2], [(int(j), round(float(q), 3)) for j, q in enumerate(cur[1]) if q > 0.02 * M])); best.sort(key=lambda r: -r[0]); best = best[:8]
    print("%d joint runs (seed %d, %.0f s). Largest log cost - log D:" % (runs, seed, time.time() - t0))
    for r in best: print("  %+.6f  M = %.3f n = %d grid %d K = %s, masses (index on the grid, mass) %s" % r)

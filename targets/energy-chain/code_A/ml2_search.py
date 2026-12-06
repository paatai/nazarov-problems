"""Adversarial test of ML2: maximize  m = min_{t in [t_a, t_b]} S_1(t)  over data u(0) with S_1(u(0)) <= K
(values from a discrete alphabet on L sites, zeros after) and bang-bang forcing (Kb blocks).
ML2 with (K, tau_0=t_a, T_0=t_b) predicts m <= K always.
usage: python3 ml2_search.py seed K t_a t_b L Kb restarts
"""
import numpy as np, sys
from numba import njit
from chain import rhs
from excess import kadane


@njit(cache=True)
def min_S_window(u0, fvals, dt, ia, ib, nmax):
    N = u0.shape[0]; u = u0.copy()
    k1 = np.empty(N); k2 = np.empty(N); k3 = np.empty(N); k4 = np.empty(N); tmp = np.empty(N)
    m = 1e9; smax = 0.0; umax = 0.0
    for n in range(ib):
        s = np.sqrt(fvals[n])
        rhs(u, s, k1)
        for i in range(N): tmp[i] = u[i] + 0.5 * dt * k1[i]
        rhs(tmp, s, k2)
        for i in range(N): tmp[i] = u[i] + 0.5 * dt * k2[i]
        rhs(tmp, s, k3)
        for i in range(N): tmp[i] = u[i] + dt * k3[i]
        rhs(tmp, s, k4)
        for i in range(N): u[i] += dt / 6.0 * (k1[i] + 2 * k2[i] + 2 * k3[i] + k4[i])
        if n % 5 == 0:
            S = kadane(u, 1.0, nmax)
            if S > smax: smax = S
            mu = u[:nmax].max()
            if mu > umax: umax = mu
            if n >= ia and S < m: m = S
    return m, smax, umax


seed, K, ta, tb, L, Kb, R = int(sys.argv[1]), float(sys.argv[2]), float(sys.argv[3]), float(sys.argv[4]), int(sys.argv[5]), int(sys.argv[6]), int(sys.argv[7])
A = np.sqrt(1 + K)
alpha = np.array([0.0, 0.5, 0.8, 1.0, 1.1, 1.2, 1.3, 1.4, A])
dt = 0.02; ia, ib = int(ta / dt), int(tb / dt)
N = L + int(4 * A * tb) + 80; nmax = N - 40
blk = ib // Kb
rng = np.random.default_rng(seed)


def obj(idx, fb):
    d = alpha[idx]
    if kadane(d, 1.0, L) > K + 1e-12: return -1.0, 0, 0
    u0 = np.zeros(N); u0[:L] = d
    f = np.repeat(fb, blk); f = np.concatenate([f, np.full(ib - f.size + 1, fb[-1])])
    return min_S_window(u0, f, dt, ia, ib, nmax)


best = -1
for rep in range(R):
    idx = rng.integers(0, 4, L); fb = rng.integers(0, 2, Kb).astype(float)
    val, sm, um = obj(idx, fb)
    improved = True
    while improved:
        improved = False
        for pos in rng.permutation(L + Kb):
            if pos < L:
                old = idx[pos]
                for c in rng.permutation(alpha.size):
                    if c == old: continue
                    idx[pos] = c
                    v, s2, u2 = obj(idx, fb)
                    if v > val + 1e-9:
                        val, sm, um, old = v, s2, u2, c; improved = True
                idx[pos] = old
            else:
                fb[pos - L] = 1 - fb[pos - L]
                v, s2, u2 = obj(idx, fb)
                if v > val + 1e-9: val, sm, um = v, s2, u2; improved = True
                else: fb[pos - L] = 1 - fb[pos - L]
    if val > best:
        best = val
        print(rep, "min_{t in [%.0f,%.0f]} S_1 = %.4f   (sup_t S_1 = %.4f, sup u = %.4f)" % (ta, tb, val, sm, um),
              "data=", np.round(alpha[idx], 2).tolist(), "f=", "".join(str(int(a)) for a in fb), flush=True)
print("best:", best, " K =", K)

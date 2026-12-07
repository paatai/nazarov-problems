"""Evidence for the Lemma Q construction of blind_reconstruction_L2_R.md (Section 2).

Construction (parameters N0, K, c=K, delta=1/(2 N0), cycle length L=2K^2):
  theta_i = 1/2 + delta * W_{i ^ tau},  W = simple random walk, tau = first hit of |W| = N0;
  d_i = delta * 1{tau >= i}.
  Forward bookkeeping process Zf = delta * z (z integer), Zf_0 = 0:
    steps 1..N0 (descent):  X_i = +delta (lambda_i = 1), z -= 1        -> Zf = -1/2
    cycles of length L:     active phase (X_i = 0, e_i = c delta, z += c s_i) while |w'| < K and
                            fewer than K^2 active steps; then passive (X_i = delta sgn(z+N0),
                            lambda_i = sgn(z+N0), z -= sgn(z+N0)) until z = -N0; then idle.
    after tau: everything frozen (d_i = 0 forces X_i = 0).
  Claims: E[sum_{i>l} X_i | F_l] = Zf_l - E[Zf_n | F_l] in [-1,1];
          E[sum theta_{i-1} X_i] = -E[theta_n Zf_n] + E[sum d_i e_i] >= E[sum d_i e_i].
Part 1: exact enumeration on a toy instance (identities and (a)).
Part 2: Monte Carlo of (b)/n^{1/4} for n = 2^10 .. 2^16.
"""
import itertools
import math
import sys

import numpy as np


def run_paths(S, N0, K, n):
    """S: array (P, n) of +-1. Returns per-path arrays and per-step X, theta_{i-1}."""
    P = S.shape[0]
    c = K
    delta = 1.0 / (2 * N0)
    L = 2 * K * K
    Qc = (n - N0) // L
    W = np.zeros(P, dtype=np.int64)
    alive = np.ones(P, dtype=bool)
    z = np.zeros(P, dtype=np.int64)
    active = np.zeros(P, dtype=bool)
    wp = np.zeros(P, dtype=np.int64)
    acnt = np.zeros(P, dtype=np.int64)
    X = np.zeros((P, n))
    TH = np.zeros((P, n))  # theta_{i-1}
    Zf = np.zeros((P, n + 1))
    gain = np.zeros(P)
    for i in range(1, n + 1):
        s = S[:, i - 1]
        th_prev = 0.5 + delta * W
        TH[:, i - 1] = th_prev
        Xi = np.zeros(P)
        if i <= N0:
            m = alive
            Xi[m] = delta
            z[m] -= 1
        else:
            j = i - N0 - 1
            q, pos = divmod(j, L)
            if q < Qc:
                if pos == 0:
                    active[:] = True
                    wp[:] = 0
                    acnt[:] = 0
                act = alive & active
                gain[act] += c * delta * delta
                z[act] += c * s[act]
                wp[act] += s[act]
                acnt[act] += 1
                stop = act & ((np.abs(wp) == K) | (acnt == K * K))
                pas = alive & (~active) & (z + N0 != 0)
                sg = np.sign(z + N0)
                Xi[pas] = delta * sg[pas]
                z[pas] -= sg[pas]
                active[stop] = False
        X[:, i - 1] = Xi
        W[alive] += s[alive]
        alive = alive & (np.abs(W) < N0)
        Zf[:, i] = delta * z
    theta_n = 0.5 + delta * W
    return X, TH, Zf, gain, theta_n


def exact_toy():
    n, N0, K = 16, 4, 2
    paths = np.array(list(itertools.product([1, -1], repeat=n)), dtype=np.int64)
    X, TH, Zf, gain, theta_n = run_paths(paths, N0, K, n)
    assert Zf.min() >= -1 - 1e-12 and Zf.max() <= 1e-12, (Zf.min(), Zf.max())
    worst = 0.0
    worst_id = 0.0
    for l in range(n + 1):
        tail = X[:, l:].sum(axis=1)
        key = paths[:, :l]
        # group by prefix: prefix index = integer from first l signs
        idx = np.zeros(paths.shape[0], dtype=np.int64)
        for j in range(l):
            idx = 2 * idx + (key[:, j] < 0)
        cnt = np.bincount(idx)
        Zl = np.bincount(idx, weights=tail) / cnt
        EZn = np.bincount(idx, weights=Zf[:, n]) / cnt
        Zfl = np.bincount(idx, weights=Zf[:, l]) / cnt  # constant on atoms
        worst = max(worst, np.abs(Zl).max())
        worst_id = max(worst_id, np.abs(Zl - (Zfl - EZn)).max())
    b = (TH * X).sum(axis=1).mean()
    rhs = -(theta_n * Zf[:, n]).mean() + gain.mean()
    print(f"toy n={n}: max_l,atom |E[sum_(i>l) X_i | F_l]| = {worst:.6f} (claim <= 1)")
    print(f"toy: identity Z_l = Zf_l - E[Zf_n|F_l] max error = {worst_id:.2e}")
    print(f"toy: E[sum theta X] = {b:.6f},  -E[theta_n Zf_n] + E[gain] = {rhs:.6f},  E[gain] = {gain.mean():.6f}")


def monte_carlo(n, P, rng):
    N0 = 2 * math.ceil(math.sqrt(n))
    K = math.isqrt(N0)
    S = rng.choice(np.array([1, -1], dtype=np.int64), size=(P, n))
    X, TH, Zf, gain, theta_n = run_paths(S, N0, K, n)
    b = (TH * X).sum(axis=1)
    lb = (math.sqrt(2) * n ** 0.25 - 1) * (n / 8 - 1.5 * math.sqrt(n) - 1.5) / (16 * (math.sqrt(n) + 1) ** 2)
    print(f"n={n}: N0={N0} K={K}  E[b]={b.mean():.4f} +- {2*b.std()/math.sqrt(P):.4f}  "
          f"E[gain]={gain.mean():.4f}  E[b]/n^(1/4)={b.mean()/n**0.25:.5f}  proven lower bound/n^(1/4)={lb/n**0.25:.5f}  "
          f"Zf range [{Zf.min():.3f},{Zf.max():.3f}]")


if __name__ == "__main__":
    exact_toy()
    rng = np.random.default_rng(1)
    for e in [10, 12, 14, 16]:
        monte_carlo(2 ** e, 4000 if e < 16 else 1500, rng)
    sys.stdout.flush()

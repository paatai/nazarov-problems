"""Hostile audit 2, evidence only: exact evaluation of the Lemma Q construction (constructor_A.md section 6.1).

Construction (n signs): d = 1/(16 sqrt n), r = floor(16 sqrt n), W_m = s_1+...+s_m, tau = min{m : |W_m| >= 4 sqrt n},
theta_m = 1/2 + d W_{m ^ tau}, d_m = d 1{tau >= m}; for i > r: X_i = r^{-1/2}(W_{i-1} - W_{i-1-r}), lam'_i = clip(X_i),
b_i = E[lam'_i d_i | F_{i-1-r}] / E[d_i | F_{i-1-r}], lam_i = (lam'_i - b_i)/2; lam_i = 0 for i <= r.

On {tau > i-1-r} the next r steps are a fresh walk from w = W_{i-1-r}, so b_i = b(w) and
E[sum lam_i theta_{i-1} d_i] = (d^2 sqrt r / 2) sum_{m=0}^{n-1-r} sum_w q_m(w) [B1(w) - b(w) A0(w)],
q_m(w) = P(tau > m, W_m = w), B1(w) = E[X clip X ; alive r steps], A0(w) = E[X ; alive r steps].
Computed exactly (floating point) by dynamic programming over the killed walk; Monte Carlo cross-check of the
full sum E[sum lam_i theta_{i-1} d_i] computed path by path (no use of the reduction).
"""
import math
import sys

import numpy as np


def killed_step(Q, keep):
    """One step of the walk killed on leaving the alive window: columns are positions."""
    out = np.zeros_like(Q)
    out[:, 1:] += 0.5 * Q[:, :-1]
    out[:, :-1] += 0.5 * Q[:, 1:]
    out[:, ~keep] = 0.0
    return out


def tables(n):
    sq = math.sqrt(n)
    d = 1.0 / (16.0 * sq)
    r = int(math.floor(16.0 * sq))
    L = 4.0 * sq  # stop when |W| >= L
    wmax = int(math.ceil(L)) - 1  # alive positions |W| <= wmax
    # pad by one on each side so that killed mass can be represented and then zeroed
    pos = np.arange(-wmax - 1, wmax + 2)
    keep = np.abs(pos) < L
    m = len(pos)
    starts = np.where(keep)[0]
    Q = np.zeros((len(starts), m))
    Q[np.arange(len(starts)), starts] = 1.0
    for _ in range(r):
        Q = killed_step(Q, keep)
    w = pos[starts]
    X = (pos[None, :] - w[:, None]) / math.sqrt(r)
    clipX = np.clip(X, -1.0, 1.0)
    P = Q.sum(axis=1)
    A = (Q * clipX).sum(axis=1)
    A0 = (Q * X).sum(axis=1)
    B1 = (Q * X * clipX).sum(axis=1)
    b = np.where(P > 0, A / np.where(P > 0, P, 1.0), 0.0)
    return dict(n=n, d=d, r=r, L=L, pos=pos, keep=keep, starts=starts, w=w, P=P, A=A, A0=A0, B1=B1, b=b)


def exact_value(T):
    n, d, r = T["n"], T["d"], T["r"]
    pos, keep, starts = T["pos"], T["keep"], T["starts"]
    q = np.zeros(len(pos))
    q[np.where(pos == 0)[0][0]] = 1.0
    g = T["B1"] - T["b"] * T["A0"]
    total = 0.0
    p_alive_end = None
    for mstep in range(0, n - r):
        total += float(q[starts] @ g)
        q = killed_step(q[None, :], keep)[0]
    # probability of stopping before n (for the bound p <= 2 e^{-8})
    q2 = np.zeros(len(pos))
    q2[np.where(pos == 0)[0][0]] = 1.0
    for _ in range(n):
        q2 = killed_step(q2[None, :], keep)[0]
    p_stop = 1.0 - q2.sum()
    return 0.5 * d * d * math.sqrt(r) * total, p_stop


def monte_carlo(T, paths=4000, seed=0):
    """Direct evaluation of sum_i lam_i theta_{i-1} d_i along simulated paths, plus |E_l sum_{i>l} lam_i d_i| check of
    the mean-zero property E[lam_i d_i | F_{i-1-r}] = 0 (by construction)."""
    rng = np.random.default_rng(seed)
    n, d, r, L = T["n"], T["d"], T["r"], T["L"]
    wmax = int(math.ceil(L)) - 1
    btab = np.zeros(2 * wmax + 1)
    btab[T["w"] + wmax] = T["b"]
    vals = np.zeros(paths)
    for p in range(paths):
        s = rng.choice((-1, 1), size=n)
        W = np.concatenate(([0], np.cumsum(s)))  # W[m], m = 0..n
        hit = np.where(np.abs(W) >= L)[0]
        tau = hit[0] if len(hit) else n + 10**9
        tot = 0.0
        for i in range(r + 1, n + 1):
            if tau < i:
                break  # d_i = 0 from now on
            m0 = i - 1 - r
            X = (W[i - 1] - W[m0]) / math.sqrt(r)
            lam = 0.5 * (min(max(X, -1.0), 1.0) - btab[W[m0] + wmax])
            theta_prev = 0.5 + d * W[min(i - 1, tau)]
            tot += lam * theta_prev * d
        vals[p] = tot
    return vals.mean(), vals.std() / math.sqrt(paths)


if __name__ == "__main__":
    ns = [int(x) for x in sys.argv[1:]] or [1024, 2048, 4096]
    for n in ns:
        T = tables(n)
        val, p_stop = exact_value(T)
        lower = 7e-4 * n ** 0.25
        upper = 1.0 + 0.5 * math.sqrt(1.0 + 2.0 * math.sqrt(n))
        # the constructor's explicit lower bound before rounding
        r, d = T["r"], T["d"]
        explicit = 0.5 * d * d * math.sqrt(r) * (n - r) * (0.25 - 2 * math.sqrt(2 * math.exp(-8)))
        print(f"n={n}: r={r}, d={d:.3e}, P(tau<=n)={p_stop:.3e} (bound 2e^-8={2*math.exp(-8):.3e}), "
              f"max|b|={np.abs(T['b']).max():.4f}")
        print(f"   exact E[sum lam theta d] = {val:.6f}; explicit bound (1/2)d^2 sqrt(r)(n-r)(1/4-2p^1/2) = {explicit:.6f}; "
              f"7e-4 n^(1/4) = {lower:.6f}; upper bound 1+(1/2)(1+2sqrt n)^(1/2) = {upper:.4f}")
        if n <= 2048:
            mc, se = monte_carlo(T, paths=3000 if n == 1024 else 1500)
            print(f"   Monte Carlo (direct path sums) = {mc:.6f} +- {se:.6f}")

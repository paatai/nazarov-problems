"""Numerical evidence for Section 8 (the terminal diagonal); toy sizes, exact label laws.  Not used in any proof.

Phase construction of Section 4 at toy size: phase k (k = 1..m) has n_k = s_k^2 binary digits of weight 2 s_k,
with s_k = s_m * 2^(m-k); then L digits of weight 1 (L even).  Labels tau = sum_i w_i b_i, E_t = {tau = t}.
pi_j is the exact law of R_j = sum_{i>j} w_i beta_i (backward recursion, tails below 1e-15 dropped).
For random x (i.i.d. fair digits) the terminal diagonal is a* = J_{m+1} - mu_{J_{m+1}}(x) - L/2, and its gain in
phase k is g_k = sum_{J_k <= j < J_{k+1}} pi_j(j - a* - mu_j(x)).  The script prints the mean of g_k for each k
(standard error in brackets) and the mean and quartiles of sum_k g_k, which is a lower bound for S(x).

Usage: python3 terminal_toy.py s_m m L npaths seed
"""
import sys
import numpy as np


def main():
    s_m, m, L, npaths, seed = map(int, sys.argv[1:6])
    assert L % 2 == 0
    s = [s_m * 2 ** (m - k) for k in range(1, m + 1)]
    n = [x * x for x in s]
    w = np.concatenate([np.full(nk, 2 * sk, dtype=np.int64) for sk, nk in zip(s, n)] + [np.ones(L, dtype=np.int64)])
    J = np.concatenate([[0], np.cumsum(n)])          # J[k-1] = J_k, J[m] = J_{m+1}
    D = len(w)
    rng = np.random.default_rng(seed)
    b = rng.integers(0, 2, size=(npaths, D), dtype=np.int8)
    mu_end = b @ w                                     # mu_D
    mu_J = b[:, :J[m]] @ w[:J[m]]                      # mu_{J_{m+1}}
    a_star = J[m] - mu_J - L // 2
    phase_of = np.full(D + 1, -1)
    for k in range(m):
        phase_of[J[k]:J[k + 1]] = k
    gains = np.zeros((npaths, m))
    pmf, lo = np.array([1.0]), 0                       # law of R_D
    mu = mu_end.copy()                                 # mu_j, updated backwards
    for j in range(D, -1, -1):
        k = phase_of[j]
        if k >= 0:
            z = j - a_star - mu - lo
            ok = (z >= 0) & (z < len(pmf))
            vals = np.zeros(npaths)
            vals[ok] = pmf[z[ok]]
            gains[:, k] += vals
        if j == 0:
            break
        wj = int(w[j - 1])                             # weight of digit j: R_{j-1} = R_j + w_j beta_j
        new = np.zeros(len(pmf) + wj)
        new[:len(pmf)] += 0.5 * pmf
        new[wj:] += 0.5 * pmf
        cs = np.cumsum(new)
        a0 = int(np.searchsorted(cs, 1e-15))
        a1 = int(np.searchsorted(cs, 1 - 1e-15)) + 1
        pmf, lo = new[a0:a1], lo + a0
        mu = mu - w[j - 1] * b[:, j - 1]
    tot = gains.sum(axis=1)
    se = gains.std(axis=0) / np.sqrt(npaths)
    per = ' '.join(f'{g:.3f}({e:.3f})' for g, e in zip(gains.mean(axis=0), se))
    q1, q2, q3 = np.quantile(tot, [0.25, 0.5, 0.75])
    print(f's={s} L={L} depth={D} paths={npaths} seed={seed}: mean gain of a* per phase: {per}; '
          f'total: mean {tot.mean():.6f} ({tot.std() / np.sqrt(npaths):.3f}), quartiles {q1:.3f} {q2:.3f} {q3:.3f}, '
          f'min {tot.min():.3f}')


if __name__ == '__main__':
    main()

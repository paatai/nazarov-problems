"""Curated by Paata Ivanisvili.

Sanity check of Lemma 3.3 (selection lemma) on random ultrametric point sets
(evidence only; the lemma is proved in the report).

A point set is encoded by a rooted tree.  Two points whose paths split at level l
are at distance in [r_{l+1}, r_l), r_l = (rho_0/4) exp(-2^l); we charge them the
largest admissible pair energy log(rho_0/(4|z_i-z_j|)) = 2^{l+1}.
n_l(i) = number of points in the level-l ball of i (level 0 = everything).

Values v_i: the smallest values compatible with (S1), (S2) for a random ranking of
the points in every ball: rank rho >= (2k)^d forces v >= 2^l k, and v >= 2^l if the
level-l ball has >= 2 points.

Checked:
 (A) Step 1: number of i violating v_i >= c_1 2^{2l/3} n_l(i)^{1/d} for some l with n_l(i) >= 2, against N/2;
 (B) Step 2: max_i e_i / (N V_i^{3/2}) <= 14, with V_i the smallest value allowed by Step 1;
 (C) Step 3: the mean of the functional  sum v - C_1 E(S) - c_3 N^{1/d}|S|  divided by c_4 N^{2/d}, computed
     exactly from the inclusion probabilities p_i.
"""
import numpy as np

rng = np.random.default_rng(3)
C1BIG = 5.0


def random_tree(N, depth, mode):
    """labels[l][i] = id of the level-l ball of point i, l = 0..depth."""
    lab = [np.zeros(N, dtype=np.int64)]
    for l in range(1, depth + 1):
        prev = lab[-1]
        if mode == "binary":
            split = rng.integers(0, 2, N)
        elif mode == "one_heavy":
            split = (rng.random(N) < 0.15).astype(np.int64) * rng.integers(1, 6, N)
        elif mode == "mixed":
            q = rng.random() * 0.9
            split = (rng.random(N) < q).astype(np.int64) * rng.integers(1, 2 + rng.integers(1, 8), N)
        elif mode == "balanced":
            # exact halving inside every ball
            split = np.zeros(N, dtype=np.int64)
            order = np.argsort(prev, kind="stable")
            _, start = np.unique(prev[order], return_index=True)
            end = np.append(start[1:], N)
            for a, b in zip(start, end):
                split[order[a:b]] = (np.arange(b - a) >= (b - a) / 2).astype(np.int64)
        lab.append(np.unique(prev * 16 + split, return_inverse=True)[1].reshape(-1))
    # finally all points are separated
    lab.append(np.arange(N))
    return lab


def analyse(lab, d):
    N = lab[0].size
    L = len(lab)
    n = np.array([np.bincount(x)[x] for x in lab])  # n[l, i]
    c1 = 1.0 / 84
    v = np.zeros(N)
    for l in range(L):
        order = np.lexsort((rng.random(N), lab[l]))
        x = lab[l][order]
        _, start = np.unique(x, return_index=True)
        rank = np.arange(N) - np.repeat(start, np.diff(np.append(start, N)))
        k = np.floor((rank + 1e-9) ** (1.0 / d) / 2 + 1e-12)
        vv = np.where(n[l][order] >= 2, np.maximum(1.0, k), 0.0) * 2.0**l
        w = np.zeros(N)
        w[order] = vv
        v = np.maximum(v, w)
    # (A)
    need = np.zeros(N)
    for l in range(L):
        need = np.maximum(need, np.where(n[l] >= 2, 2.0 ** (2 * l / 3) * n[l] ** (1.0 / d), 0.0))
    bad = v < c1 * need
    # (B) pair energies: pairs split below level l (same ball at l, not at l+1) cost 2^{l+1}
    e = np.zeros(N)
    for l in range(L):
        nxt = n[l + 1] if l + 1 < L else np.ones(N)
        e += 2.0 ** (l + 1) * (n[l] - nxt)
    Vmin = need / N ** (1.0 / d)
    ratio = (e / (N * Vmin**1.5)).max()
    # (C) exact mean of the functional for the selection of Step 3 (all pairs charged through e_i)
    good = ~bad
    V = v[good] / (c1 * N ** (1.0 / d))
    gam = c1 / (56 * C1BIG)
    p = gam * N ** (1.0 / d - 1) / np.sqrt(V)
    gain = (p * v[good]).sum()
    energy = 0.0
    P = np.zeros(N)
    P[good] = p
    for l in range(L):
        S = np.bincount(lab[l], weights=P)[lab[l]]
        S2 = np.bincount(lab[l + 1], weights=P)[lab[l + 1]] if l + 1 < L else P
        energy += 2.0 ** (l + 1) * (P * (S - S2)).sum() / 2
    c3, c4 = 1.0 / 336, 1.0 / (224 * 84**2 * C1BIG)
    val = gain - C1BIG * energy - c3 * N ** (1.0 / d) * p.sum()
    return bad.mean(), ratio, val / (c4 * N ** (2.0 / d))


print("%-10s %6s %2s %6s | %9s %12s %12s" % ("mode", "N", "d", "depth", "bad frac", "max e/NV^1.5", "mean/c4N^2/d"))
worst = 0.0
low = np.inf
for mode in ("binary", "balanced", "one_heavy", "mixed"):
    for N in (64, 1024, 16384):
        for d in (2, 3, 5):
            for depth in (3, 8, 14):
                b, r, val = analyse(random_tree(N, depth, mode), d)
                worst, low = max(worst, r), min(low, val)
                if N == 16384:
                    print("%-10s %6d %2d %6d | %9.4f %12.3f %12.2f" % (mode, N, d, depth, b, r, val))
print("over all runs: max of (B) = %.3f (bound 14), min of (C) = %.3f (bound 1)" % (worst, low))

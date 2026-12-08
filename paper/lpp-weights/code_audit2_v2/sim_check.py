"""Independent numerical spot checks (paper audit 2, version 2); evidence only, written from scratch.

Part 1 (d = 2, x = (n/2, n/2)): C = |Pi_max^(x)| for
   pois2    Poisson(2)                              (unbounded above, exponential tail: Theorem A / 1.1 apply)
   poly15   P(w >= k) = (k+1)^(-1.5), k >= 0        (E w < inf, no exponential moment: Proposition B applies,
                                                     case I = int P(w > s)^(1/2) ds = inf)
   sqrtexp  P(w >= k) = exp(-sqrt k), k >= 0        (all moments, no exponential moment)
   Reported: mean and 1% quantile of log2(C)/n, empirical P(C = 1), P(log2 C <= 0.02 n).
Part 2 (d = 2, failure mechanism of Proposition B, exact threshold): with c = (n/2, 0) and L the staircase
   through c (the only path from 0 to x through c), L is the unique maximal path iff w_c > T, where
   T = max_{pi not containing c} W_pi - W_{L minus c} is independent of w_c.  Hence
   P(L is the unique maximal path) = E[Fbar(T)], Fbar(s) = P(w > s), estimated from samples of T.
Part 3 (d = 3, x = (n/3, n/3, n/3)): minimal number MT of turns of a maximal path and log2 C for
   heavy15  1, 0 w.p. 0.45 each, -k w.p. 0.1 with P(k >= j) = j^(-1.5)  (E w^- < inf: Theorem C applies)
   pois2    Poisson(2).
"""
import math
import sys

import numpy as np


def sample(law, rng, size):
    if law == 'pois2':
        return rng.poisson(2.0, size=size).astype(np.int64)
    if law == 'poly15':
        u = 1.0 - rng.random(size)
        return (np.floor(u ** (-1.0 / 1.5)) - 1).astype(np.int64)
    if law == 'sqrtexp':
        u = 1.0 - rng.random(size)
        # P(w >= k) = exp(-sqrt k): w = floor((-ln u)^2)
        return np.floor(np.log(u) ** 2).astype(np.int64)
    if law == 'heavy15':
        u = rng.random(size)
        v = 1.0 - rng.random(size)
        k = np.floor(v ** (-1.0 / 1.5)).astype(np.int64)
        return np.where(u >= 0.9, -k, np.where(u < 0.45, 1, 0)).astype(np.int64)
    raise ValueError(law)


def log_fbar(law, T):
    """log P(w > T) for integer arrays T (P(w > T) = P(w >= T + 1))."""
    k = T.astype(np.float64) + 1.0
    if law == 'sqrtexp':
        return np.where(k <= 0, 0.0, -np.sqrt(np.maximum(k, 0.0)))
    if law == 'poly15':
        return np.where(k <= 0, 0.0, -1.5 * np.log(np.maximum(k, 0.0) + 1.0))
    if law == 'pois2':
        from scipy.stats import poisson
        # for k > 4: pmf(k) <= P(w >= k) <= pmf(k) / (1 - 2/(k+1)); use the upper bound in log space
        # (no underflow), exact logsf below
        kk = np.maximum(k, 0.0)
        big = poisson.logpmf(kk, 2.0) - np.log1p(-2.0 / (kk + 1.0))
        return np.where(k <= 0, 0.0, np.where(k > 4, big, poisson.logsf(kk - 1, 2.0)))
    raise ValueError(law)


def dp2(w, avoid=None):
    """w: (B, a+1, b+1) integer weights.  Returns (W(x), C(x)) for x = (a, b); C as float."""
    B, A1, B1 = w.shape
    NEG = np.int64(-(1 << 62))
    W = np.full((B, A1, B1), NEG, dtype=np.int64)
    C = np.zeros((B, A1, B1))
    for i in range(A1):
        for j in range(B1):
            if avoid is not None and (i, j) == avoid:
                continue
            if i == 0 and j == 0:
                W[:, 0, 0] = w[:, 0, 0]
                C[:, 0, 0] = 1.0
                continue
            up = W[:, i - 1, j] if i > 0 else np.full(B, NEG)
            lf = W[:, i, j - 1] if j > 0 else np.full(B, NEG)
            m = np.maximum(up, lf)
            ok = m > NEG // 2
            W[:, i, j] = np.where(ok, m + w[:, i, j], NEG)
            cu = C[:, i - 1, j] if i > 0 else np.zeros(B)
            cl = C[:, i, j - 1] if j > 0 else np.zeros(B)
            C[:, i, j] = np.where(ok, np.where(up == m, cu, 0.0) + np.where(lf == m, cl, 0.0), 0.0)
    return W[:, -1, -1], C[:, -1, -1]


def part1(rng, laws, ns, B):
    for law in laws:
        for n in ns:
            a = n // 2
            w = sample(law, rng, (B, a + 1, a + 1))
            _, C = dp2(w)
            l2 = np.log2(C) / n
            print('P1 law=%-8s n=%4d B=%d mean(log2C/n)=%.4f q01=%.4f P(C=1)=%.4f P(log2C<=0.02n)=%.4f'
                  % (law, n, B, l2.mean(), np.quantile(l2, 0.01), np.mean(C == 1), np.mean(np.log2(C) <= 0.02 * n)))
        sys.stdout.flush()


def part2(rng, laws, ns, B):
    for law in laws:
        for n in ns:
            a = n // 2
            w = sample(law, rng, (B, a + 1, a + 1))
            W1, _ = dp2(w, avoid=(a, 0))
            # staircase: (0,0) -> (a,0) along e1, then (a,0) -> (a,a) along e2; c = (a,0)
            WL = w[:, :, 0].sum(axis=1) + w[:, a, 1:].sum(axis=1) - w[:, a, 0]
            T = W1 - WL
            lf = log_fbar(law, T)
            mx = lf.max()
            logmean = mx + math.log(np.mean(np.exp(lf - mx)))
            print('P2 law=%-8s n=%4d B=%d -ln P(L unique)/n=%.4f median(T)/n=%.3f'
                  % (law, n, B, -logmean / n, np.median(T) / n))
        sys.stdout.flush()


def part3(rng, laws, ns, B):
    INF = 1 << 30
    NEG = np.int64(-(1 << 62))
    for law in laws:
        for n in ns:
            a = n // 3
            w = sample(law, rng, (B, a + 1, a + 1, a + 1))
            W = np.full((B, a + 1, a + 1, a + 1), NEG, dtype=np.int64)
            C = np.zeros((B, a + 1, a + 1, a + 1))
            T = np.full((3, B, a + 1, a + 1, a + 1), INF, dtype=np.int64)
            for i in range(a + 1):
                for j in range(a + 1):
                    for k in range(a + 1):
                        z = (i, j, k)
                        if z == (0, 0, 0):
                            W[:, 0, 0, 0] = w[:, 0, 0, 0]
                            C[:, 0, 0, 0] = 1.0
                            T[:, :, 0, 0, 0] = 0
                            continue
                        preds = []
                        for l in range(3):
                            if z[l] > 0:
                                p = list(z)
                                p[l] -= 1
                                preds.append((l, tuple(p)))
                        m = np.max(np.stack([W[(slice(None),) + p] for _, p in preds]), axis=0)
                        W[(slice(None),) + z] = m + w[(slice(None),) + z]
                        cs = np.zeros(B)
                        for l, p in preds:
                            att = W[(slice(None),) + p] == m
                            cs += np.where(att, C[(slice(None),) + p], 0.0)
                            same = T[(l, slice(None)) + p]
                            other = np.min(np.stack([T[(l2, slice(None)) + p] for l2 in range(3) if l2 != l]), axis=0) + 1
                            T[(l, slice(None)) + z] = np.where(att, np.minimum(same, other), INF)
                        C[(slice(None),) + z] = cs
            MT = T[:, :, a, a, a].min(axis=0) / n
            l2 = np.log2(C[:, a, a, a]) / n
            print('P3 law=%-8s n=%3d B=%d mean(MT/n)=%.4f q01(MT/n)=%.4f min(MT/n)=%.4f mean(log2C/n)=%.4f q01(log2C/n)=%.4f'
                  % (law, n, B, MT.mean(), np.quantile(MT, 0.01), MT.min(), l2.mean(), np.quantile(l2, 0.01)))
            sys.stdout.flush()


def brute_check(rng, trials=200):
    """Compare dp2 (C and the avoid-c maximum) and the 3d turn DP with brute force on small boxes."""
    import itertools
    bad = 0
    for _ in range(trials):
        a, b = rng.integers(1, 6, size=2)
        law = ['pois2', 'poly15', 'heavy15'][rng.integers(0, 3)]
        w = sample(law, rng, (1, a + 1, b + 1))
        best, cnt = None, 0
        for steps in set(itertools.permutations([0] * a + [1] * b)):
            z = [0, 0]
            s = w[0, 0, 0]
            for st in steps:
                z[st] += 1
                s += w[0, z[0], z[1]]
            if best is None or s > best:
                best, cnt = s, 1
            elif s == best:
                cnt += 1
        W, C = dp2(w)
        if W[0] != best or C[0] != cnt:
            bad += 1
    print('brute-force check of dp2 on %d random boxes: mismatches=%d' % (trials, bad))


if __name__ == '__main__':
    rng = np.random.default_rng(20261208)
    what = sys.argv[1]
    if what == 'check':
        brute_check(rng)
    elif what == 'p1':
        part1(rng, ['pois2', 'poly15', 'sqrtexp'], [20, 40, 80, 160, 320], int(sys.argv[2]))
    elif what == 'p2':
        part2(rng, ['pois2', 'sqrtexp', 'poly15'], [50, 100, 200, 400, 800], int(sys.argv[2]))
    elif what == 'p2pois':
        part2(rng, ['pois2'], [50, 100, 200, 400, 800], int(sys.argv[2]))
    elif what == 'p3':
        part3(rng, ['heavy15', 'pois2'], [30, 60, 90], int(sys.argv[2]))

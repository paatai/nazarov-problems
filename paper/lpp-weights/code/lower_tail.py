"""Turns and numbers of maximal paths for laws with a heavy lower tail, d = 2 (numerical evidence only).

For x = (n/2, n/2) and B independent environments, dynamic programming over the box [0, x], processed along
anti-diagonals and vectorised over the samples, computes
    W(z)  = w_z + max(W(z - e1), W(z - e2)),
    C(z)  = sum of C(z') over the predecessors z' attaining the maximum   (number of maximal paths from 0 to z),
    T1(z) = minimal number of turns of a maximal path from 0 to z whose last step is e1 (+infinity if none),
    T2(z) = the same for the last step e2,
where T1(z) = min(T1(z - e1), T2(z - e1) + 1) if z - e1 attains the maximum, symmetrically for T2, and the origin
is not a turn.  MT = min(T1(x), T2(x)) is the minimal number of turns of a maximal path from 0 to x, and C = C(x)
is the number of maximal paths.  All weights are exact integers, so ties are exact.

Reported for each (law, n): mean, 1% quantile and minimum of MT/n, and mean and 1% quantile of log2(C)/n.

Laws (integer valued):
  heavy15  1 w.p. 0.45, 0 w.p. 0.45, -k w.p. 0.1, with P(k >= j) = j^(-1.5), j >= 1   (E w^- < inf, E (w^-)^2 = inf)
  heavy11  the same with P(k >= j) = j^(-1.1)                                          (E w^- < inf)
  bern     fair {0, 1}                                                                 (reference)
k is sampled as floor(V^(-1/alpha)) with V uniform on (0, 1] (in steps of 2^-53), so k < 2^49 and all path weights
fit in int64.

Usage:
  python3 lower_tail.py LAWS NS B SEED      e.g.  python3 lower_tail.py heavy15,bern 50,100 2000 1
  python3 lower_tail.py validate            comparison with brute-force enumeration on small boxes
"""
import itertools
import sys

import numpy as np

NEG = -(1 << 62)
BIG = 1 << 30


def sample(law, rng, size):
    if law == "bern":
        return rng.integers(0, 2, size=size).astype(np.int64)
    if law in ("heavy15", "heavy11"):
        alpha = 1.5 if law == "heavy15" else 1.1
        u = rng.random(size)
        v = 1.0 - rng.random(size)
        k = np.floor(v ** (-1.0 / alpha)).astype(np.int64)
        top = np.where(u < 0.45, 1, 0).astype(np.int64)
        return np.where(u >= 0.9, -k, top)
    raise ValueError(law)


def turns_from_weights(get_diag, a, b, B):
    """DP along anti-diagonals.  get_diag(s, idx) returns the (B, len(idx)) weights of the cells (i, s - i), i in idx.
    Returns C(x) and MT for x = (a, b)."""
    W = np.full((B, a + 1), NEG, dtype=np.int64)
    C = np.zeros((B, a + 1))
    T1 = np.full((B, a + 1), BIG, dtype=np.int64)
    T2 = np.full((B, a + 1), BIG, dtype=np.int64)
    W[:, 0] = get_diag(0, np.array([0]))[:, 0]
    C[:, 0] = 1.0
    T1[:, 0] = 0
    T2[:, 0] = 0
    for s in range(1, a + b + 1):
        lo, hi = max(0, s - b), min(a, s)
        idx = np.arange(lo, hi + 1)
        k = len(idx)
        up = np.full((B, k), NEG, dtype=np.int64)  # predecessor (i-1, j), left by the step e1
        cu = np.zeros((B, k))
        tu = np.full((B, k), BIG, dtype=np.int64)
        m1 = idx >= 1
        up[:, m1] = W[:, idx[m1] - 1]
        cu[:, m1] = C[:, idx[m1] - 1]
        tu[:, m1] = np.minimum(T1[:, idx[m1] - 1], T2[:, idx[m1] - 1] + 1)
        left = np.full((B, k), NEG, dtype=np.int64)  # predecessor (i, j-1), left by the step e2
        cl = np.zeros((B, k))
        tl = np.full((B, k), BIG, dtype=np.int64)
        m2 = idx <= s - 1
        left[:, m2] = W[:, idx[m2]]
        cl[:, m2] = C[:, idx[m2]]
        tl[:, m2] = np.minimum(T2[:, idx[m2]], T1[:, idx[m2]] + 1)
        mx = np.maximum(up, left)
        newW = np.full((B, a + 1), NEG, dtype=np.int64)
        newC = np.zeros((B, a + 1))
        newT1 = np.full((B, a + 1), BIG, dtype=np.int64)
        newT2 = np.full((B, a + 1), BIG, dtype=np.int64)
        newW[:, idx] = mx + get_diag(s, idx)
        newC[:, idx] = np.where(up == mx, cu, 0.0) + np.where(left == mx, cl, 0.0)
        newT1[:, idx] = np.where(up == mx, tu, BIG)
        newT2[:, idx] = np.where(left == mx, tl, BIG)
        W, C, T1, T2 = newW, newC, newT1, newT2
    return C[:, a], np.minimum(T1[:, a], T2[:, a])


def run(law, n, B, rng):
    a = n // 2
    b = n - a
    C, MT = turns_from_weights(lambda s, idx: sample(law, rng, (B, len(idx))), a, b, B)
    r = MT / n
    lg = np.log2(C) / n
    return r.mean(), np.quantile(r, 0.01), r.min(), lg.mean(), np.quantile(lg, 0.01)


def brute(w):
    """Maximal weight, number of maximal paths and minimal number of turns of a maximal path, by enumeration."""
    a, b = w.shape[0] - 1, w.shape[1] - 1
    best, cnt, mt = None, 0, None
    for ups in itertools.combinations(range(a + b), a):
        ups = set(ups)
        i = j = 0
        tot = int(w[0, 0])
        steps = []
        for t in range(a + b):
            if t in ups:
                i += 1
                steps.append(1)
            else:
                j += 1
                steps.append(2)
            tot += int(w[i, j])
        turns = sum(1 for t in range(1, a + b) if steps[t] != steps[t - 1])
        if best is None or tot > best:
            best, cnt, mt = tot, 1, turns
        elif tot == best:
            cnt += 1
            mt = min(mt, turns)
    return best, cnt, mt


def validate(trials=300, seed=11):
    rng = np.random.default_rng(seed)
    bad = 0
    total = 0
    for law in ["heavy15", "heavy11", "bern"]:
        for _ in range(trials):
            a, b = int(rng.integers(1, 7)), int(rng.integers(1, 7))
            w = sample(law, rng, (a + 1, b + 1))
            C, MT = turns_from_weights(lambda s, idx: w[idx, s - idx][None, :], a, b, 1)
            _, cnt, mt = brute(w)
            total += 1
            if int(round(C[0])) != cnt or int(MT[0]) != mt:
                bad += 1
        print(f"validate law={law:8s} trials={trials} mismatches so far={bad}", flush=True)
    print(f"validation: {total} random boxes with sides 1..6, mismatches (C or MT) = {bad}", flush=True)


if __name__ == "__main__":
    if sys.argv[1] == "validate":
        validate()
        sys.exit(0)
    laws = sys.argv[1].split(",")
    ns = [int(t) for t in sys.argv[2].split(",")]
    B = int(sys.argv[3])
    seed = int(sys.argv[4])
    for law in laws:
        for n in ns:
            rng = np.random.default_rng([seed, n, sum(map(ord, law))])
            rm, rq, rmin, lm, lq = run(law, n, B, rng)
            print(f"{law:8s} n={n:4d} B={B}  mean(MT/n)={rm:.4f}  q01(MT/n)={rq:.4f}  min(MT/n)={rmin:.4f}  "
                  f"E[log2 C]/n={lm:.4f}  q01(log2 C/n)={lq:.4f}", flush=True)

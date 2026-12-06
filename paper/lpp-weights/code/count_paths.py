"""Numbers of maximal point-to-point paths in directed last-passage percolation, d = 2 (numerical evidence only).

For x = (n/2, n/2) and B independent environments, dynamic programming over the box [0, x], processed along
anti-diagonals and vectorised over the samples:
    W(z) = w_z + max(W(z - e1), W(z - e2)),   C(z) = sum of C(z') over the predecessors z' attaining the maximum.
All weights are exact integers, so ties are exact.  C(x) is the number of maximal paths from 0 to x.

Reported for each (law, n): mean of log2(C)/n, the 1% quantile of log2(C)/n, P(C = 1) and P(log2 C <= 0.02 n).

Laws (all integer valued; ties are exact):
  bern        fair {0, 1}                                        (finite Theta: the setting of DKNPS)
  geom        P(w = k) = 2^{-k-1}, k >= 0                       (Case I: unbounded above)
  twosided    G - G', G, G' independent geometric(0.4) on {1,2,..} (Case I: unbounded in both directions)
  nonatomsup  w = 2^40 - 2^(40-k), P(k) = 2^{-k}, k >= 1          (Case I: bounded, supremum 2^40 not an atom;
                                                                    k is truncated at 40, see the paper)
  acc0.2      w = 2^40 with probability 0.2, else 2^40 - 2^(40-k) (Case II: atoms accumulating at the attained
  acc0.5      as acc0.2 with probability 0.5                       top, where the gap of DKNPS Lemma 10 is absent)
  sqrtexp     P(w >= k) = exp(-sqrt(k)), k >= 0                   (no exponential moment: Proposition B)
  poly3       P(w >= k) = (k+1)^{-3}, k >= 0                      (no exponential moment: Proposition B)

Usage:
  python3 count_paths.py LAWS NS B SEED      e.g.  python3 count_paths.py bern,geom 50,100 2000 1
  python3 count_paths.py validate            comparison with brute-force enumeration on small boxes
"""
import itertools
import sys

import numpy as np

NEG = -(1 << 62)
TOP = 1 << 40


def sample(law, rng, size):
    if law == "bern":
        return rng.integers(0, 2, size=size).astype(np.int64)
    if law == "geom":
        return (rng.geometric(0.5, size=size) - 1).astype(np.int64)
    if law == "twosided":
        return (rng.geometric(0.4, size=size) - rng.geometric(0.4, size=size)).astype(np.int64)
    if law == "nonatomsup":
        k = np.minimum(rng.geometric(0.5, size=size), 40).astype(np.int64)
        return TOP - np.left_shift(np.int64(1), 40 - k)
    if law.startswith("acc"):
        p = float(law[3:])
        k = np.minimum(rng.geometric(0.5, size=size), 40).astype(np.int64)
        below = TOP - np.left_shift(np.int64(1), 40 - k)
        return np.where(rng.random(size) < p, np.int64(TOP), below).astype(np.int64)
    if law == "sqrtexp":
        e = -np.log(rng.random(size))
        return np.floor(e * e).astype(np.int64)
    if law == "poly3":
        return (np.floor(rng.random(size) ** (-1.0 / 3.0)) - 1).astype(np.int64)
    raise ValueError(law)


def count_from_weights(get_diag, a, b, B):
    """DP along anti-diagonals.  get_diag(s, idx) returns the (B, len(idx)) weights of the cells (i, s - i), i in idx."""
    W = np.full((B, a + 1), NEG, dtype=np.int64)
    C = np.zeros((B, a + 1))
    W[:, 0] = get_diag(0, np.array([0]))[:, 0]
    C[:, 0] = 1.0
    for s in range(1, a + b + 1):
        lo, hi = max(0, s - b), min(a, s)
        idx = np.arange(lo, hi + 1)
        k = len(idx)
        up = np.full((B, k), NEG, dtype=np.int64)  # predecessor (i-1, j): index i-1 on diagonal s-1
        cu = np.zeros((B, k))
        m1 = idx >= 1
        up[:, m1] = W[:, idx[m1] - 1]
        cu[:, m1] = C[:, idx[m1] - 1]
        left = np.full((B, k), NEG, dtype=np.int64)  # predecessor (i, j-1): index i on diagonal s-1
        cl = np.zeros((B, k))
        m2 = idx <= s - 1
        left[:, m2] = W[:, idx[m2]]
        cl[:, m2] = C[:, idx[m2]]
        mx = np.maximum(up, left)
        newW = np.full((B, a + 1), NEG, dtype=np.int64)
        newC = np.zeros((B, a + 1))
        newW[:, idx] = mx + get_diag(s, idx)
        newC[:, idx] = np.where(up == mx, cu, 0.0) + np.where(left == mx, cl, 0.0)
        W, C = newW, newC
    return C[:, a]


def run(law, n, B, rng):
    a = n // 2
    b = n - a
    C = count_from_weights(lambda s, idx: sample(law, rng, (B, len(idx))), a, b, B)
    lg = np.log2(C)
    return lg.mean() / n, np.quantile(lg / n, 0.01), (C == 1).mean(), (lg <= 0.02 * n).mean()


def brute(w):
    """Maximal weight and number of maximal paths from (0,0) to (a,b) by enumeration of all paths."""
    a, b = w.shape[0] - 1, w.shape[1] - 1
    best, cnt = None, 0
    for ups in itertools.combinations(range(a + b), a):
        i = j = 0
        tot = int(w[0, 0])
        ups = set(ups)
        for t in range(a + b):
            if t in ups:
                i += 1
            else:
                j += 1
            tot += int(w[i, j])
        if best is None or tot > best:
            best, cnt = tot, 1
        elif tot == best:
            cnt += 1
    return best, cnt


def validate(trials=300, seed=7):
    rng = np.random.default_rng(seed)
    laws = ["bern", "geom", "twosided", "nonatomsup", "acc0.5", "sqrtexp", "poly3"]
    bad = 0
    total = 0
    for law in laws:
        for _ in range(trials):
            a, b = int(rng.integers(1, 7)), int(rng.integers(1, 7))
            w = sample(law, rng, (a + 1, b + 1))
            C = count_from_weights(lambda s, idx: w[idx, s - idx][None, :], a, b, 1)[0]
            _, cnt = brute(w)
            total += 1
            if int(round(C)) != cnt:
                bad += 1
        print(f"validate law={law:11s} trials={trials} mismatches so far={bad}", flush=True)
    print(f"validation: {total} random boxes with sides 1..6, mismatches = {bad}", flush=True)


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
            m, q01, p1, psmall = run(law, n, B, rng)
            print(f"{law:11s} n={n:4d} B={B}  E[log2 C]/n={m:.4f}  q01(log2 C/n)={q01:.4f}  "
                  f"P(C=1)={p1:.4f}  P(log2 C<=0.02n)={psmall:.4f}", flush=True)

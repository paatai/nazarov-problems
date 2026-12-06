"""The mechanism of Proposition B (numerical evidence only).

Part 1 (deterministic step).  For balanced x in Z_+^d (d = 2, 3), corners c_j = x_1 e_1 + ... + x_j e_j (j < d) and the
staircase L through them, put
    A = max over paths pi: 0 -> x of sum_{pi minus corners} w^+  +  sum_{L minus corners} w^-,
set every corner weight to A + 1 and check that L is the unique maximal path (exact integer dynamic programming).

Part 2 (probability of the defeating event, d = 2).  With one corner c = (n/2, 0) and x = (n/2, n/2), A_n depends only on the
weights off c, so  P(|Pi_max^(x)| = 1) >= P(w_c > A_n) = E[Fbar(A_n)],  Fbar(s) = P(w_0 > s).  We estimate LB_n = E[Fbar(A_n)]
by Monte Carlo over A_n (exact Fbar for each sample, averaged in log space) and report -ln(LB_n)/n and the median of A_n/n.
Laws (nonnegative, so the w^- term vanishes): geom P(w = k) = 2^{-k-1}; sqrtexp P(w >= k) = exp(-sqrt k);
poly3 P(w >= k) = (k+1)^{-3}.

Usage: python3 propB_mechanism.py
"""
import itertools

import numpy as np

NEG = -(1 << 62)


def sample(law, rng, size):
    if law == "geom":
        return (rng.geometric(0.5, size=size) - 1).astype(np.int64)
    if law == "sqrtexp":
        e = -np.log(rng.random(size))
        return np.floor(e * e).astype(np.int64)
    if law == "poly3":
        return (np.floor(rng.random(size) ** (-1.0 / 3.0)) - 1).astype(np.int64)
    if law == "twosided":
        return (rng.geometric(0.4, size=size) - rng.geometric(0.4, size=size)).astype(np.int64)
    if law == "heavy2":  # heavy upper tail, geometric lower tail
        return (np.floor(rng.random(size) ** (-2.0 / 3.0)) - rng.geometric(0.4, size=size)).astype(np.int64)
    raise ValueError(law)


def log_fbar(law, A):
    A = A.astype(np.float64)
    if law == "geom":
        return -(A + 1.0) * np.log(2.0)
    if law == "sqrtexp":
        return -np.sqrt(A + 1.0)
    if law == "poly3":
        return -3.0 * np.log(A + 2.0)
    raise ValueError(law)


# ---------------------------------------------------------------- Part 1: deterministic uniqueness, d = 2, 3

def box_dp(w):
    """Max weight from 0 to every z of the box, and number of maximal paths (exact Python integers)."""
    shape = w.shape
    F = np.zeros(shape, dtype=object)
    C = np.zeros(shape, dtype=object)
    for z in itertools.product(*[range(s) for s in shape]):
        best, cnt = None, 0
        for i in range(len(shape)):
            if z[i] > 0:
                zz = list(z)
                zz[i] -= 1
                zz = tuple(zz)
                if best is None or F[zz] > best:
                    best, cnt = F[zz], C[zz]
                elif F[zz] == best:
                    cnt += C[zz]
        if best is None:
            F[z], C[z] = int(w[z]), 1
        else:
            F[z], C[z] = best + int(w[z]), cnt
    return F, C


def staircase(x):
    path = [tuple([0] * len(x))]
    cur = [0] * len(x)
    for i, xi in enumerate(x):
        for _ in range(xi):
            cur[i] += 1
            path.append(tuple(cur))
    return path


def part1(rng, d, n, law, trials):
    x = [n // d + (1 if i < n % d else 0) for i in range(d)]
    L = staircase(x)
    corners = [tuple(sum(([x[k]] if k <= j else [0] for k in range(d)), [])) for j in range(d - 1)]
    cset = set(corners)
    ok = 0
    for _ in range(trials):
        w = sample(law, rng, tuple(xi + 1 for xi in x))
        wp = np.maximum(w, 0)
        for c in corners:
            wp[c] = 0
        Fp, _ = box_dp(wp)
        A = int(Fp[tuple(x)]) + sum(max(-int(w[z]), 0) for z in L if z not in cset)
        for c in corners:
            w[c] = A + 1
        F, C = box_dp(w)
        WL = sum(int(w[z]) for z in L)
        if C[tuple(x)] == 1 and F[tuple(x)] == WL:
            ok += 1
    return x, ok


# ---------------------------------------------------------------- Part 2: E[Fbar(A_n)], d = 2

def A_samples(law, n, B, rng):
    """A_n = max over paths 0 -> (a, b) of the sum of w^+ off the corner c = (a, 0); anti-diagonal DP over B samples."""
    a, b = n // 2, n - n // 2
    W = np.full((B, a + 1), NEG, dtype=np.int64)
    W[:, 0] = np.maximum(sample(law, rng, B), 0)
    for s in range(1, a + b + 1):
        lo, hi = max(0, s - b), min(a, s)
        idx = np.arange(lo, hi + 1)
        k = len(idx)
        up = np.full((B, k), NEG, dtype=np.int64)
        m1 = idx >= 1
        up[:, m1] = W[:, idx[m1] - 1]
        left = np.full((B, k), NEG, dtype=np.int64)
        m2 = idx <= s - 1
        left[:, m2] = W[:, idx[m2]]
        w = np.maximum(sample(law, rng, (B, k)), 0)
        if s == a:  # the corner (a, 0) lies on diagonal a, at index a
            w[:, idx == a] = 0
        newW = np.full((B, a + 1), NEG, dtype=np.int64)
        newW[:, idx] = np.maximum(up, left) + w
        W = newW
    return W[:, a]


def part2(law, n, B, rng):
    A = A_samples(law, n, B, rng)
    lf = log_fbar(law, A)
    m = lf.max()
    logLB = m + np.log(np.mean(np.exp(lf - m)))
    return -logLB / n, float(np.median(A)) / n


if __name__ == "__main__":
    rng = np.random.default_rng(20261206)
    print("Part 1: corners set to A + 1; number of trials in which the staircase is the unique maximal path")
    for d, n, trials in [(2, 20, 200), (2, 40, 200), (3, 15, 60), (3, 24, 30)]:
        for law in ["twosided", "heavy2"]:
            x, ok = part1(rng, d, n, law, trials)
            print(f"  d={d} x={x} law={law:8s} trials={trials:3d} staircase unique maximal path in {ok}/{trials}",
                  flush=True)
    print()
    print("Part 2: d = 2, x = (n/2, n/2), one corner; LB_n = E[Fbar(A_n)] <= P(|Pi_max^(x)| = 1)")
    for law in ["geom", "sqrtexp", "poly3"]:
        for n, B in [(50, 400), (100, 400), (200, 400), (400, 400), (800, 400)]:
            rate, medA = part2(law, n, B, rng)
            print(f"  law={law:8s} n={n:4d} B={B}  -ln(LB_n)/n={rate:.4f}  median(A_n)/n={medA:.3f}", flush=True)

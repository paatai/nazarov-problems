"""Numerical sanity checks for blind_reconstruction.md (evidence only, not proof).

Exact rational arithmetic (fractions.Fraction); single-threaded; no data files written.

Checks:
  1. Lemma C (nested intervals): for sequences with k_1 >= 9W, k_{j+1} >= (4d+1) k_j, build P with
     0 < P <= 1/(8W) and ||P k_j|| <= 1/(8d) for all j <= N; then verify ||P lam|| + P W <= 1/4 for every
     lam in the truncated set Lambda^{[d]}_{<=N}, i.e. P*Q mod 1 misses (1/4, 3/4).
  2. Density of Q = Lambda^{[d]} + [-W, W] (truncated): exact sup over windows of length L = k_J/2 of
     |Q cap window| / L, compared with the bound 4 W (2J-1)^d / k_J.
  3. Riesz skeleton with (S1): Lambda + Lambda = Lambda_{2A} is > 4W separated; density bound 16 W C_J / k_J.
  4. Corollary E: skeleton with k_{j+1} >= 9 j^2 A_j k_j, P with ||P k_j|| <= 1/(16 j^2 A_j); check sup ||P lam|| <= 1/8.
"""
from fractions import Fraction as Fr
from itertools import product
import random


def dist_int(t):
    """||t|| = distance from t to the nearest integer (exact for Fractions)."""
    f = t - (t.numerator // t.denominator)
    return min(f, 1 - f)


def ceil_frac(t):
    return -((-t.numerator) // t.denominator)


def nested_P(ks, etas, W, start_upper):
    """Nested-interval construction. ks[0..N-1], etas[0..N-1].
    V_j = {P : ||P k_j|| <= eta_j}; start with component n=1 of V_1, which must lie in (0, start_upper].
    Returns (P, list of intervals)."""
    a = (1 - etas[0]) / ks[0]
    b = (1 + etas[0]) / ks[0]
    assert b <= start_upper, "start condition fails"
    intervals = [(a, b)]
    for j in range(1, len(ks)):
        k, eta = ks[j], etas[j]
        n = ceil_frac(a * k + eta)  # smallest n with (n - eta)/k >= a
        na, nb = (n - eta) / k, (n + eta) / k
        assert na >= a and nb <= b, "nesting fails at j=%d" % (j + 1)
        a, b = na, nb
        intervals.append((a, b))
    return a, intervals


def lattice_points(ks, d):
    """All sums sum m_j k_j with sum |m_j| <= d (as a set of Fractions)."""
    pts = {Fr(0)}
    frontier = {Fr(0)}
    for _ in range(d):
        new = set()
        for x in frontier:
            for k in ks:
                new.add(x + k)
                new.add(x - k)
        pts |= new
        frontier = new
    return pts


def max_window_measure(centers, W, L):
    """sup_x |(centers + [-W, W]) cap [x, x+L]| for a finite set of centers (exact)."""
    ivs = sorted((c - W, c + W) for c in centers)
    merged = []
    for lo, hi in ivs:
        if merged and lo <= merged[-1][1]:
            merged[-1] = (merged[-1][0], max(merged[-1][1], hi))
        else:
            merged.append((lo, hi))
    ends = []
    for lo, hi in merged:
        ends += [lo, hi]
    cands = set(ends) | set(e - L for e in ends)

    def meas(x):
        y = x + L
        s = Fr(0)
        for lo, hi in merged:
            if hi <= x or lo >= y:
                continue
            s += min(hi, y) - max(lo, x)
        return s
    return max(meas(x) for x in cands)


def check_lemma_C(d, W, N, ratio_mode, seed):
    rng = random.Random(seed)
    eta = Fr(1, 8 * d)
    ks = []
    if ratio_mode == "L1":       # k_{j+1} = 32 d (sum_{i<=j} k_i + W) * (1 + random), k_1 = 32 d W * (1 + random)
        s = Fr(0)
        for j in range(N):
            k = 32 * d * (s + W) * (1 + Fr(rng.randint(1, 10 ** 6), 10 ** 7))
            ks.append(k)
            s += k
    else:                         # minimal ratios: k_1 = 9W(1+eps), k_{j+1} = (4d+1) k_j (1+eps)
        k = 9 * W * (1 + Fr(rng.randint(1, 10 ** 6), 10 ** 9))
        for j in range(N):
            ks.append(k)
            k = (4 * d + 1) * k * (1 + Fr(rng.randint(1, 10 ** 6), 10 ** 9))
    P, _ = nested_P(ks, [eta] * N, W, Fr(1) / (8 * W))
    assert 0 < P <= Fr(1) / (8 * W)
    worst_kj = max(dist_int(P * k) for k in ks)
    assert worst_kj <= eta
    Jmax = min(N, {1: 25, 2: 9, 3: 6}[d])
    pts = lattice_points(ks[:Jmax], d)
    worst_lam = max(dist_int(P * lam) for lam in pts)
    assert worst_lam + P * W <= Fr(1, 4)
    return float(P), float(worst_kj), float(worst_lam), float(P * W), len(pts)


def check_density(d, W, N, seed):
    rng = random.Random(seed)
    ks, s = [], Fr(0)
    for j in range(N):
        k = 32 * d * (s + W) * (1 + Fr(rng.randint(1, 10 ** 6), 10 ** 7))
        ks.append(k)
        s += k
    pts = lattice_points(ks, d)
    out = []
    for J in range(2, N + 1):
        L = ks[J - 1] / 2
        m = max_window_measure(pts, W, L)
        bound = 4 * W * (2 * J - 1) ** d / ks[J - 1]
        assert m / L <= bound
        out.append((J, float(m / L), float(bound)))
    return out


def check_skeleton(W, As, seed):
    rng = random.Random(seed)
    ks = []
    for J in range(len(As)):
        r = sum(A * k for A, k in zip(As[:J], ks))
        C = 1
        for A in As[:J]:
            C *= 2 * A + 1
        ks.append((4 * (r + W) + (J + 1) * C) * (1 + Fr(rng.randint(1, 1000), 10 ** 5)))
    lam2 = sorted({sum(n * k for n, k in zip(ns, ks)) for ns in product(*[range(-2 * A, 2 * A + 1) for A in As])})
    gap = min(b - a for a, b in zip(lam2, lam2[1:]))
    assert gap > 4 * W
    lam = {sum(m * k for m, k in zip(ms, ks)) for ms in product(*[range(-A, A + 1) for A in As])}
    res = []
    for J in range(2, len(As) + 1):
        C = 1
        for A in As[:J - 1]:
            C *= 2 * A + 1
        L = ks[J - 1] / 4
        m = max_window_measure(lam, W, L)
        assert m / L <= 16 * W * C / ks[J - 1]
        res.append((J, float(m / L), float(16 * W * C / ks[J - 1])))
    return float(gap), res


def check_corollary_E(W, As, seed):
    rng = random.Random(seed)
    N = len(As)
    etas = [Fr(1, 16 * (j + 1) ** 2 * As[j]) for j in range(N)]
    ks = [9 * W * (1 + Fr(rng.randint(1, 1000), 10 ** 6))]
    for j in range(1, N):
        ks.append(9 * j ** 2 * As[j - 1] * ks[-1] * (1 + Fr(rng.randint(1, 1000), 10 ** 6)))
    P, _ = nested_P(ks, etas, W, Fr(1) / (8 * W))
    assert all(dist_int(P * k) <= e for k, e in zip(ks, etas))
    worst = max(dist_int(P * sum(m * k for m, k in zip(ms, ks)))
                for ms in product(*[range(-A, A + 1) for A in As]))
    assert worst <= Fr(1, 8) and P * W <= Fr(1, 8)
    return float(P), float(worst)


if __name__ == "__main__":
    W = Fr(1)
    print("1. Lemma C: (d, mode, seed) -> P, max||P k_j||, max||P lam||, P W, #lam checked")
    for d in (1, 2, 3):
        for mode in ("L1", "minimal"):
            for seed in range(3):
                print("  ", d, mode, seed, check_lemma_C(d, W, 30, mode, seed))
    print("2. density of truncated Lambda^[d] + [-W, W] on windows of length k_J/2: (J, ratio, bound)")
    for d in (1, 2):
        for row in check_density(d, W, 7 if d == 1 else 5, seed=11):
            print("   d=%d" % d, row)
    print("3. Riesz skeleton (S1): min gap of Lambda+Lambda, and (J, density ratio, bound 16 W C_J / k_J)")
    print("  ", check_skeleton(W, [1, 2, 1, 3], seed=5))
    print("4. Corollary E: P, max ||P lam|| over the skeleton (<= 1/8 required)")
    print("  ", check_corollary_E(W, [1, 2, 1, 3, 1], seed=7))
    print("all assertions passed")

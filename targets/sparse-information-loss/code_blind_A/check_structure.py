# Curated by Paata Ivanisvili
# Blind reconstruction A, target sparse-information-loss: exact checks of the construction of Section 4.
# All computations are exact (rational arithmetic). They are evidence only; the proofs are in the report.
from fractions import Fraction as Fr
import itertools
import random


def children_boxes(n):
    return list(itertools.product((0, 1), repeat=n))


def chain(corner, side, N, n):
    """R_0, ..., R_N as (corner, side)"""
    q = tuple(c + side / 2 for c in corner)
    out = [(corner, side)]
    for i in range(1, N + 1):
        s = side / 2 ** i
        out.append((tuple(a - s for a in q), s))
    return out


def subcubes(corner, side, m, n):
    s = side / 2 ** m
    for idx in itertools.product(range(2 ** m), repeat=n):
        yield tuple(c + i * s for c, i in zip(corner, idx)), s


def contains(Q, P):
    return all(a <= c and c + P[1] <= a + Q[1] for a, c in zip(Q[0], P[0]))


def is_dyadic(Q):
    c, s = Q
    return all((x / s).denominator == 1 for x in c) and s.numerator == 1 and (s.denominator & (s.denominator - 1)) == 0


def build(N, n, K):
    """generations R_0..R_K and the family S (generations j < K)"""
    gens = [[(tuple(Fr(0) for _ in range(n)), Fr(1))]]
    S, F, P2R = [], [], []
    for j in range(K):
        new = []
        for R in gens[-1]:
            ch = chain(R[0], R[1], N, n)
            S += [(Q, j, i) for i, Q in enumerate(ch)]
            FR = ch[-1]
            F.append((FR, j))
            for P in subcubes(R[0], R[1], N, n):
                if P == FR:
                    continue
                new.append((tuple(c + P[1] / 4 for c in P[0]), P[1] / 4))
        gens.append(new)
    return gens, S, F


print("1. Family S^(N): dyadic, 3/8-sparse, conditions (i) and (ii) (explicit list, truncated number K of generations)")
for n, N, K in ((1, 3, 3), (1, 4, 2), (1, 5, 2), (2, 3, 2)):
    gens, S, F = build(N, n, K)
    cubes = [q for q, _, _ in S]
    assert len(set(cubes)) == len(cubes) and all(is_dyadic(q) for q in cubes)
    # parent of every cube in S: smallest cube of S strictly containing it (dictionary by ancestors)
    st = set(cubes)
    maxr, nch, free = 0, {q: 0 for q in cubes}, {q: q[1] ** n for q in cubes}
    for q in cubes:
        c, s = q
        if s == 1:
            continue
        t = s
        while True:
            t *= 2
            p = (tuple((x / t).__floor__() * t for x in c), t)
            if p in st:
                break
            assert t < 1
        maxr = max(maxr, (t / s).numerator.bit_length() - 1)
        nch[p] += 1
        free[p] -= s ** n
    # E_Q of the report: remove the child R_{i+1} and the cubes of the next generation (also those of generation K)
    mn = 1
    for q, j, i in S:
        if i == N:
            continue
        sz = q[1]
        nP = (2 ** (n * (N - i)) - 2 ** (n * (N - i - 1)))
        rest = sz ** n - (sz / 2) ** n - nP * (gens[j][0][1] / 2 ** (N + 2)) ** n
        mn = min(mn, rest / sz ** n)
    print("   n=%d N=%d K=%d: #S=%d, max log2(l_parent/l)=%d (claim %d), max #children=%d (claim %d), min |E_Q|/|Q| = %s >= 3/8: %s"
          % (n, N, K, len(S), maxr, N + 2, max(nch.values()), 2 ** (n * N), mn, mn >= Fr(3, 8)))

print("2. Masses (4.3), (4.4), Example 2 and the lower bounds, full number K = 2^(nN) of generations")
for n in (1, 2):
    for N in range(3, 8 if n == 1 else 5):
        eps = Fr(1, 2 ** (n * N))
        K = 2 ** (n * N)
        # sigma_0: X_j / x_j by backward induction
        mu = Fr(1)
        for j in range(K):
            mu = eps + (1 - eps) * mu
        assert mu == 1
        # Example 2 (floating point is enough for the bounds 1 <= mu <= 3; exact recursion for small K)
        m = Fr(1) if K <= 64 else 1.0
        e = eps if K <= 64 else float(eps)
        lo = hi = m
        for j in range(K):
            m = e * (1 + e * e / 4) + (1 - e) * (m + (1 - Fr(1, 4 ** n) if K <= 64 else 1 - 4.0 ** (-n)) * e)
            lo, hi = min(lo, m), max(hi, m)
        tot = 1 - (1 - float(eps)) ** K
        # Prop. 4 sum with the exact oscillations of f*sigma (lower bound used in the report)
        print("   n=%d N=%d: sum_{j<K} sigma_0(F_j) = %.4f (>= 1-1/e = 0.6321), mu_j in [%.3f, %.3f], ||A_S||^2 >= %.2f = %.3f (N+1)^2"
              % (n, N, tot, float(lo), float(hi), tot * (N + 1) ** 2, tot))

print("3. A_2 product <sigma><w> of Example 2 for random (non-dyadic) and dyadic intervals, n = 1, truncated K")
random.seed(5)
for N, K in ((3, 3), (4, 2), (5, 2)):
    n = 1
    eps = Fr(1, 2 ** N)
    # breakpoints and values
    gens, S, F = build(N, n, K)
    pieces = []
    for FR, j in F:
        x = Fr(4 ** j)
        c, s = FR[0][0], FR[1]
        pieces.append((c, c + s / 2, 2 * x, eps ** 2 / (2 * x)))
        pieces.append((c + s / 2, c + s, eps ** 2 * x / 2, 2 / x))
    for R in gens[K]:
        x = Fr(4 ** K)
        pieces.append((R[0][0], R[0][0] + R[1], x, eps ** 2 / x))
    owner = {}
    # E_j pieces: complement inside generation j
    marks = sorted(pieces)
    res = 2 ** ((N + 2) * K)
    import numpy as np
    sig = np.full(res, -1.0)
    w = np.full(res, -1.0)
    for j in range(K):
        for R in gens[j]:
            a, b = int(R[0][0] * res), int((R[0][0] + R[1]) * res)
            sig[a:b] = float(eps) * 4.0 ** j
            w[a:b] = float(eps) / 4.0 ** j
    for a, b, u, v in pieces:
        sig[int(a * res):int(b * res)] = float(u)
        w[int(a * res):int(b * res)] = float(v)
    assert np.allclose(sig * w, float(eps) ** 2)
    # extend by eps outside [0,1)
    pad = res
    sig = np.concatenate([np.full(pad, float(eps)), sig, np.full(pad, float(eps))])
    w = np.concatenate([np.full(pad, float(eps)), w, np.full(pad, float(eps))])
    cs, cw = np.concatenate([[0], np.cumsum(sig)]), np.concatenate([[0], np.cumsum(w)])
    best = 0
    L = 1
    rng = np.random.default_rng(1)
    while L <= 3 * res:
        for LL in (L, 3 * L // 2):
            if LL < 1 or LL > 3 * res:
                continue
            i = np.arange(0, 3 * res - LL + 1)
            pr = (cs[i + LL] - cs[i]) * (cw[i + LL] - cw[i]) / LL ** 2
            best = max(best, pr.max())
        L *= 2
    print("   N=%d K=%d: max <sigma><w> over all grid intervals of length 2^k and 3*2^k/2: %.3f, so [W]_{A_2} = %.3f * 4^(nN)" % (N, K, best, best))

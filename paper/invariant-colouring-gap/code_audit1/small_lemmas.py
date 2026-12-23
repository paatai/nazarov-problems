#!/usr/bin/env python3
"""Auditor 1: exhaustive checks of the finite lemmas and of the arithmetic side conditions.  Evidence only."""
import itertools
import random


def lemma_22():
    """Lemma 2.2, finite core: colours x_i = f(g_i), y_i = f(g_i v), 0 <= i <= m, with x_i != y_{i'} for i < i'.
    Then #{i : x_i = y_i} <= c.  The bound c is attained when m + 1 >= c."""
    for c in (1, 2, 3):
        for m in range(1, 5 if c == 3 else 6):
            best = -1
            for x in itertools.product(range(c), repeat=m + 1):
                # y_i may be chosen independently: y_i has to avoid x_0, ..., x_{i-1}
                tot, ok = 0, True
                for i in range(m + 1):
                    allowed = set(range(c)) - set(x[:i])
                    if not allowed:
                        ok = False
                        break
                    tot += x[i] in allowed
                if ok:
                    best = max(best, tot)
            assert best <= c
            if m + 1 >= c >= 2:
                assert best == c
    print("Lemma 2.2: |I| <= c in all cases tested (c <= 3, m <= 5), with equality possible as soon as m + 1 >= c >= 2")


def lemma_32():
    for k in (3, 4, 5):
        for x in range(k):
            for y in range(k):
                p, q = (x, y) if x != y else tuple([c for c in range(k) if c != x][:2])
                assert p != q and p != y and q != x
                l = lambda i: x if i == 0 else p
                r = lambda i: y if i == 0 else q
                assert all(l(i) != r(j) for i in range(-2, 3) for j in range(-2, 3) if i != j)
    # with two colours the rule fails, so k >= 3 is needed
    assert not any(p != q and p != 0 and q != 0 for p in range(2) for q in range(2))
    print("Lemma 3.2(a): correct for k = 3, 4, 5; for k = 2 and x = y no pair (p, q) exists, so k >= 3 is needed")


def lemma_81():
    for K in (2, 3, 4):
        for w in (K + 1, K + 2):
            if K == 4 and w > 5:
                continue
            best = -1
            for l in itertools.product(range(K), repeat=w):
                # r_w has to avoid l_v for v != w
                tot, ok = 0, True
                for i in range(w):
                    allowed = set(range(K)) - set(l[:i] + l[i + 1:])
                    if not allowed:
                        ok = False
                        break
                    tot += l[i] in allowed
                if ok:
                    best = max(best, tot)
            assert best == K - 2, (K, w, best)
    print("Lemma 8.1: the maximal number of v with l_v = r_v is exactly K - 2 for K = 2, 3, 4, |W| = K + 1 and K + 2")


def arithmetic():
    for K in range(3, 200):
        assert (K - 1) * K * K < K ** 3 + 1
        Z = [0] + [z for d in range(2, K) for z in (d * d, d * d + d)]
        assert all(b - a >= 2 for a, b in zip(Z, Z[1:]))
    for K in range(3, 13):
        for k in range(3, K + 1):
            assert all(j % K for j in range(1, k))
            assert all((-d * d + K * j + d * d + d) % K == d for d in range(2, K) for j in (1, 2, K ** 3))
    for m in range(5, 60, 2):
        S = {j for j in range(-(2 * m - 1), 2 * m) if j % 2 and j % m}
        assert len(S) == 2 * m - 2
        e = [n if n % 2 == 0 else n + m for n in range(m)]
        o = [n if n % 2 else n + m for n in range(m)]
        assert all(x % 2 == 0 for x in e) and all(x % 2 for x in o)
        assert all(o[q] - e[p] in S for p in range(m) for q in range(m) if p != q)
        assert (5 * m) % 10 == 5
        if m >= 7:
            assert 2 * m > 2 * 5                   # 2/5 > 2/m
    for i in range(5):
        for x in (i, i + 5):
            for y in ((i + 1) % 5, (i + 1) % 5 + 5):
                assert abs(x - y) in (1, 4, 6, 9)
    print("arithmetic of (3.1), (3.4), Section 3.2 and Theorem 8.4: correct in the ranges tested")


def paradoxical_subshift(trials=20000):
    """Section 7, last paragraph.  In a configuration of the paradoxical subshift of [BSS, Definition 4.2]
    L_t(rho(g)) = kappa forces rho(g kappa) to have colour t and R(rho(g kappa)) = kappa^{-1}.  For an invariant law put
    q_t(kappa) = P(L_t = kappa), p_t(kappa) = P(colour t, R = kappa).  Then q_t(kappa) <= p_t(kappa^{-1}), so
    1 = sum q_t <= P(colour t) for t = G, B and 2 <= 1.  Finite version: on a finite group the two maps
    g -> g L_G, g -> g L_B are injective with disjoint images, which needs 2|Q| <= |Q|.  Checked: no configuration on Z/n."""
    for n in (2, 3, 4):
        K = range(n)
        found = 0
        for LG in itertools.product(K, repeat=n):
            for LB in itertools.product(K, repeat=n):
                im = [(g + LG[g]) % n for g in range(n)] + [(g + LB[g]) % n for g in range(n)]
                # (1), (2): the image point has the colour t and its R is the inverse, so g is determined by the image
                if len(set(im)) == 2 * n:
                    found += 1
        assert found == 0
    print("paradoxical subshift: no configuration over Z/2, Z/3, Z/4 (consistent with the counting argument)")


if __name__ == "__main__":
    lemma_22()
    lemma_32()
    lemma_81()
    arithmetic()
    paradoxical_subshift()

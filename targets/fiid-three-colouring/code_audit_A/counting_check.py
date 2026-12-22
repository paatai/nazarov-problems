# Curated by Paata Ivanisvili
"""Hostile audit of constructor_A.md, Section 2 (Theorem 2): exact enumeration of the two counting formulas for small n, the
exponent of the first moment, and a random search against the inequality of Step 2 (zero entries included)."""
from fractions import Fraction as Fr
from itertools import permutations, product
from math import factorial, log, lgamma
import random


def dfact(m):                                     # (m)!! for odd m, (-1)!! = 1
    r = 1
    while m > 1: r *= m; m -= 2
    return r


def involutions(s):                               # fixed-point-free involutions of the list s, as lists of pairs
    if not s: yield []; return
    a = s[0]
    for i in range(1, len(s)):
        for rest in involutions(s[1:i] + s[i + 1:]): yield [(a, s[i])] + rest


def prob_perm(ni, N):
    num = 1; den = factorial(sum(ni))
    for x in ni: num *= factorial(x) ** 2
    for r in N:
        for x in r: den *= factorial(x)
    return Fr(num, den)


def prob_inv(ni, N):
    n = sum(ni); k = len(ni); r = Fr(1, dfact(n - 1))
    for i in range(k):
        r *= factorial(ni[i])
        for j in range(k): r /= factorial(N[i][j])
        for j in range(i + 1, k): r *= factorial(N[i][j])
        r *= dfact(N[i][i] - 1)
    return r


def table(c, k, image):
    N = [[0] * k for _ in range(k)]
    for v, w in enumerate(image): N[c[v]][c[w]] += 1
    return tuple(map(tuple, N))


def check_counts():
    for n, k, cs in ((4, 2, [(0, 0, 1, 1), (0, 0, 0, 1)]), (6, 3, [(0, 0, 1, 1, 2, 2), (0, 0, 0, 1, 1, 2), (0, 0, 0, 0, 0, 0)]), (6, 2, [(0, 0, 0, 1, 1, 1), (0, 0, 0, 0, 1, 1)])):
        for c in cs:
            ni = [c.count(i) for i in range(k)]; cnt = {}; tot = 0
            for p in permutations(range(n)): N = table(c, k, p); cnt[N] = cnt.get(N, 0) + 1; tot += 1
            assert all(Fr(m, tot) == prob_perm(ni, N) for N, m in cnt.items())
            cnt = {}; tot = 0
            for pairs in involutions(list(range(n))):
                im = [0] * n
                for a, b in pairs: im[a] = b; im[b] = a
                N = table(c, k, im); cnt[N] = cnt.get(N, 0) + 1; tot += 1
            assert tot == dfact(n - 1) and all(Fr(m, tot) == prob_inv(ni, N) for N, m in cnt.items())
            assert all(N[i][i] % 2 == 0 for N in cnt for i in range(k))
    n, k = 8, 3; c = (0, 0, 0, 1, 1, 1, 2, 2); ni = [3, 3, 2]; cnt = {}; tot = 0
    for pairs in involutions(list(range(n))):
        im = [0] * n
        for a, b in pairs: im[a] = b; im[b] = a
        N = table(c, k, im); cnt[N] = cnt.get(N, 0) + 1; tot += 1
    assert tot == 105 and all(Fr(m, tot) == prob_inv(ni, N) for N, m in cnt.items())
    print("counting formulas for permutations and fixed-point-free involutions: exact agreement with enumeration")


def H(v): return -sum(x * log(x) for x in v if x > 0)


def check_exponent():
    """log of the expected number of c with given frequencies divided by n, against Psi, for growing n (with zero diagonal)"""
    lf = lambda m: lgamma(m + 1)
    k = 3
    for a, b in ((4, 0), (0, 3), (1, 2)):         # a involutions, b permutations
        d = a + 2 * b; out = []
        for m in (10, 100, 1000, 10000):
            n = 6 * m; ni = [2 * m] * 3; N = [[0 if i == j else m for j in range(3)] for i in range(3)]
            lp = 2 * sum(lf(x) for x in ni) - lf(n) - sum(lf(x) for r in N for x in r)
            ldf = lambda t: 0.0 if t <= 0 else lf(t + 1) - (t + 1) / 2 * log(2) - lf((t + 1) / 2)      # log t!! for odd t
            li = sum(lf(x) for x in ni) - sum(lf(x) for r in N for x in r) + sum(lf(N[i][j]) for i in range(3) for j in range(i + 1, 3)) + sum(ldf(N[i][i] - 1) for i in range(3)) - ldf(n - 1)
            out.append((lf(n) - sum(lf(x) for x in ni) + b * lp + a * li) / n)
        psi = (b + a / 2) * log(6) - (d - 1) * log(3); assert abs(out[-1] - psi) < 2e-3
        print(f"a = {a}, b = {b}: (1/n) log E = {[round(x, 5) for x in out]} -> Psi = {psi:.5f} = log(k(1-1/k)^(d/2)) = {log(3 * (2 / 3) ** (d / 2)):.5f}")


def check_step2(trials=40000):
    """random q (symmetric or not) with zero diagonal and equal marginals: (d/2) H(q) - (d-1) H(p) <= log(k (1-1/k)^(d/2));
    also the short proof: I(q) >= -log(1 - sum p_i^2) >= log(k/(k-1)) and H(p) <= log k."""
    rng = random.Random(3); worst = -9
    for _ in range(trials):
        k = rng.randint(2, 6); d = rng.randint(3, 16)
        # circulation = positive combination of directed cycles (length >= 2), so both marginals agree and the diagonal is zero
        q = [[0.0] * k for _ in range(k)]
        for _ in range(rng.randint(1, 8)):
            L = rng.randint(2, k); cyc = rng.sample(range(k), L); w = rng.random() ** 3
            for i in range(L): q[cyc[i]][cyc[(i + 1) % L]] += w
        s = sum(map(sum, q)); q = [[x / s for x in r] for r in q]; p = [sum(r) for r in q]
        Hq, Hp = H([x for r in q for x in r]), H(p); bound = log(k) + d / 2 * log(1 - 1 / k)
        v = d / 2 * Hq - (d - 1) * Hp - bound; worst = max(worst, v); assert v < 1e-9
        mi = 2 * Hp - Hq; assert mi >= -log(1 - sum(x * x for x in p)) - 1e-9 and -log(1 - sum(x * x for x in p)) >= log(k / (k - 1)) - 1e-9 and Hp <= log(k) + 1e-9
    print(f"Step 2: no violation in {trials} random edge laws; largest value of (left side - bound) {worst:.2e}")


if __name__ == "__main__":
    check_counts(); check_exponent(); check_step2()

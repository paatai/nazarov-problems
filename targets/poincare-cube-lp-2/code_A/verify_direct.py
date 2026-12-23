# Curated by Paata Ivanisvili
"""Exact test of the sum-of-squares identity (3.4) of constructor_A.md, straight from the definitions (table (3.3) of the vectors phi).

For random integer-valued g on {-1,1}^n (n = 1,...,4) the left side
    E g^3 Delta g - E |b|^2 b.Delta b + 4 (E g^4 - (E g)^4 - E |b|^4),    b = grad Delta^{-1}(g - E g),
is computed pointwise, the right side as a sum over U, blocks and index sets.  They must agree exactly.  The script also tests
Theorem 2, Theorem 1 and (for some p) Theorem 3 numerically.  This is a check of the formulas; the proof uses verify_polynomials.py.
usage: python3 verify_direct.py
"""
import math
import random
from fractions import Fraction as Fr
from itertools import combinations, permutations

from certificate_data import G


def phi(A, B):
    out = {}
    if not A and not B:
        return out
    if not A or not B:
        S = A | B
        n = len(S)
        out["0", ()] = (0, n)
        for i in S:
            out["1o", (i,)] = (n, 0, 0, 1)
        for I in permutations(sorted(S), 2):
            out["2oo", I] = (0, 0, 1)
        return out
    P, U, a, b = A & B, A ^ B, len(A), len(B)
    p = len(P)
    o = {i: (b if i in A else a) for i in U}
    tog = lambda i, j: (i in A) == (j in A)
    out["0", ()] = (a * b - p, 0)
    for i in P:
        out["1e", (i,)] = (a * b - 1, p - 1, len(U))
        for j in P:
            if i != j:
                out["2ee", (i, j)] = (1, a + b)
    for i in U:
        out["1o", (i,)] = (a * b, p, o[i] - p, 0)
        for j in U:
            if i != j:
                out["2oo", (i, j)] = (o[i], 0, 0) if tog(i, j) else (0, 1, 0)
        for j in P:
            out["2oe", (i, j)] = (1, o[i])
        for j, k in combinations(sorted(P), 2):
            out["3oee", (i, j, k)] = (1,)
    for i, j in combinations(sorted(U), 2):
        for k in P:
            out["3ooe", (i, j, k)] = (1, 0) if tog(i, j) else (0, 1)
    for i, j, k in combinations(sorted(U), 3):
        if tog(i, j) and not tog(i, k):
            out["3ooo", (i, j, k)] = (0, 0, 1)
        elif tog(i, k) and not tog(i, j):
            out["3ooo", (i, j, k)] = (0, 1, 0)
        elif tog(j, k) and not tog(i, j):
            out["3ooo", (i, j, k)] = (1, 0, 0)
    for I in combinations(sorted(P), 3):
        out["3eee", I] = (1,)
    return out


def analyse(n, g):
    """g: list indexed by bit masks x (bit j set: x_j = -1); returns Walsh coefficients, b, Delta g, Delta b as exact numbers"""
    N = 1 << n
    par = [bin(m).count("1") for m in range(N)]
    w = lambda S, x: -1 if par[S & x] & 1 else 1
    hat = [Fr(sum(g[x] * w(S, x) for x in range(N)), N) for S in range(N)]
    b = [[sum((hat[S] / par[S] * w(S, x) for S in range(1, N) if S >> j & 1), Fr(0)) for x in range(N)] for j in range(n)]
    lap = lambda f: [sum((f[x] - f[x ^ (1 << j)] for j in range(n)), Fr(0)) / 2 for x in range(N)]
    return hat, b, lap(g), [lap(c) for c in b]


def test(n, g):
    N = 1 << n
    hat, b, Lg, Lb = analyse(n, [Fr(v) for v in g])
    E = lambda f: sum(f, Fr(0)) / N
    b2 = [sum(b[j][x] ** 2 for j in range(n)) for x in range(N)]
    F = E([Fr(v) ** 4 for v in g]) - hat[0] ** 4 - E([v * v for v in b2])
    left = E([g[x] ** 3 * Lg[x] for x in range(N)]) - E([b2[x] * sum(b[j][x] * Lb[j][x] for j in range(n)) for x in range(N)]) + 4 * F
    sets = [frozenset(j for j in range(n) if m >> j & 1) for m in range(N)]
    v = [hat[m] / max(1, len(sets[m])) for m in range(N)]
    right = Fr(0)
    for U in range(N):
        acc = {}
        for A in range(N):
            for key, vec in phi(sets[A], sets[A ^ U]).items():
                t = acc.setdefault(key, [Fr(0)] * len(vec))
                for i, u in enumerate(vec):
                    t[i] += v[A] * v[A ^ U] * u
        for key, t in acc.items():
            M = G[key[0]]
            sq = sum(t[i] * M[i][j] * t[j] for i in range(len(t)) for j in range(len(t)))
            assert sq >= 0
            right += sq
    assert left == right
    assert F >= 0
    m = max(abs(x) for x in g)
    assert max(math.sqrt(x) for x in b2) <= math.sqrt(math.pi / 2) * m + 1e-12
    for p in (1.0, 1.05, 1.1, 1.2, 1.3, 4 / 3):
        f, Ef = [float(x) for x in g], float(hat[0])
        gr = [math.sqrt(sum(((f[x] - f[x ^ (1 << j)]) / 2) ** 2 for j in range(n))) for x in range(N)]
        assert sum(abs(t) ** p for t in f) / N - abs(Ef) ** p <= (math.pi / 2) ** ((4 - 3 * p) / 2) * sum(t ** p for t in gr) / N + 1e-9


random.seed(12345)
print("Curated by Paata Ivanisvili")
print("Output of verify_direct.py")
for n, reps in ((1, 200), (2, 200), (3, 60), (4, 12)):
    for r in range(reps):
        if r % 2:
            g = [random.randint(-5, 5) for _ in range(1 << n)]
        else:
            g = [random.choice((-1, 1)) for _ in range(1 << n)]
        test(n, g)
    print("n = %d: identity (3.4) holds exactly for %d random integer-valued functions; F(g) >= 0, Theorems 1 and 3 not violated" % (n, reps))
print("ALL CHECKS PASSED")

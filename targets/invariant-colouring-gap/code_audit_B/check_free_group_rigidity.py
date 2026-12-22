# Curated by Paata Ivanisvili
"""Checks for insertion1_F2.tex: every automorphism of Cay(F_2,S_{k,K}) is a left multiplication (3 <= k <= K).
Evidence only, not used in the proof.  Exact computation in F_2 with the true sets S_{k,K}, m = K^3.

Part 1 (Step 1 of the proof): all 3-cycles and all 4-cycles of the Cayley graph.
    3-cycles <-> products t1*t2 in S;  4-cycles <-> elements p != 1 with two representations p = t1*t2, t_i in S.
Part 2 (Step 2): inside a block all edges are connected by 4-cycles (finite window, small m).
Part 3 (Steps 3, 4): the numbers of common neighbours in Cay(Z,{+-1,...,+-(k-1)}), and the identities used for the
    blocks with delta = 2.
The program ball_rigidity.cpp gives independent certificates for the infinite graph with small m.
Usage: python3 check_free_group_rigidity.py
"""
import random
import sys

random.seed(7)


def mul(x, y):
    """product of reduced words, written as tuples of syllables (letter, exponent)"""
    x = list(x)
    y = list(y)
    while x and y and x[-1][0] == y[0][0]:
        e = x[-1][1] + y[0][1]
        c = x[-1][0]
        x.pop()
        y.pop(0)
        if e:
            x.append((c, e))
            break
    return tuple(x + y)


def prod(*ws):
    r = ()
    for w in ws:
        r = mul(r, w)
    return r


def inv(x):
    return tuple((c, -e) for (c, e) in reversed(x))


def a(n):
    return (('a', n),) if n else ()


def b(n):
    return (('b', n),) if n else ()


def gens(k, K, m):
    """dictionary element -> type; types: ('a',), ('b',), ('s',delta,+1 or -1)"""
    S = {a(1): ('a',), a(-1): ('a',)}
    for j in range(1, k):
        S[b(j)] = ('b',)
        S[b(-j)] = ('b',)
    for d in range(2, K):
        for j in range(1, m + 1):
            s = prod(a(-d * d), b(K * j), a(d * d + d))
            assert s not in S and inv(s) not in S
            S[s] = ('s', d, 1)
            S[inv(s)] = ('s', d, -1)
    assert len(S) == 2 + 2 * (k - 1) + 2 * (K - 2) * m
    return S


def part1(k, K, m):
    S = gens(k, K, m)
    D = sorted([0] + [d * d for d in range(2, K)] + [d * d + d for d in range(2, K)])
    assert all(y - x >= 2 for x, y in zip(D, D[1:]))
    items = list(S.items())
    reps = {}
    ntri = 0
    in4 = set()
    for (t1, c1) in items:
        for (t2, c2) in items:
            p = mul(t1, t2)
            if not p:
                continue
            if p in S:
                ntri += 1
                assert c1 == c2 == S[p] == ('b',), (t1, t2)
            reps.setdefault(p, []).append((c1, c2))
    n4s = 0
    for p, L in reps.items():
        if len(L) >= 2:
            kinds = set(L)
            for (c1, c2) in kinds:
                in4.add(c1)
                in4.add(c2)
            if kinds == {(('b',), ('b',))}:
                continue
            assert len(kinds) == 1, kinds
            (c1, c2), = kinds  # both edges of type s, same delta, opposite directions: same block
            assert c1[0] == 's' and c2[0] == 's' and c1[1] == c2[1] and c1[2] == -c2[2]
            n4s += 1
    assert ('a',) not in in4 and all(('s', d, e) in in4 for d in range(2, K) for e in (1, -1))
    print(f"part 1: k={k} K={K} m={m} |S|={len(S)}: 3-cycles only of type b ({ntri} ordered products), "
          f"4-cycles only of type b or inside one block ({n4s} distance-2 classes), none with an a-edge")
    sys.stdout.flush()


def part2(m, R=12):
    """edges (i,j) = {l_i, r_{i+j}}, 1 <= j <= m, joined through the 4-cycles l_i, r_{i+j}, l_{i+1}, r_{i+j+1}"""
    par = {(i, j): (i, j) for i in range(R) for j in range(1, m + 1)}

    def find(x):
        while par[x] != x:
            x = par[x]
        return x
    for i in range(R - 1):
        for j in range(2, m):
            for e in [(i, j + 1), (i + 1, j - 1), (i + 1, j)]:
                assert e in par
                par[find(e)] = find((i, j))
    inner = {find((i, j)) for i in range(1, R - 1) for j in range(1, m + 1)}
    assert len(inner) == 1
    print(f"part 2: m={m}: all edges of a block are connected by 4-cycles")


def part3(k, K):
    N = set(range(-(k - 1), k)) - {0}
    for j in range(1, k):
        assert len(N & {j + x for x in N}) == 2 * k - 3 - j
    beta = prod(a(-4), b(K), a(4))
    for _ in range(200):
        g = ()
        for _ in range(random.randrange(6)):
            g = prod(g, a(random.randrange(-9, 10)), b(random.randrange(-9, 10)))
        for i in range(-4, 5):
            bi = ()
            for _ in range(abs(i)):
                bi = mul(bi, beta if i > 0 else inv(beta))
            assert prod(g, a(4), bi) == prod(g, b(K * i), a(4))
        for u in range(-3, 4):
            if u:
                w = prod(a(-10), b(K * u), a(10))
                assert len(w) == 3  # not in <b>
    print(f"part 3: k={k} K={K}: common neighbours 2k-3-j; identities for the blocks with delta=2")


for (k, K) in [(3, 3), (3, 4), (4, 4), (3, 5), (5, 5), (3, 6), (6, 6)]:
    part1(k, K, K ** 3)
for m in (3, 4, 5, 27):
    part2(m)
for (k, K) in [(3, 3), (3, 4), (4, 4), (5, 7), (7, 7)]:
    part3(k, K)
print("ALL OK")

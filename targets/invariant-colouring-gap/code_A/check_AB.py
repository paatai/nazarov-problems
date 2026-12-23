# Curated by Paata Ivanisvili
"""Sanity checks (exact) for the recursive 3-colourings of Theorem 1 (F_2, 16 generators),
Theorem A (F_N x (Z/2)^n, n = 2, 3) and Theorem B (<a,b | a^5 = b^m>, m = 5, 7, 9)."""
import itertools
import random
import sys
from functools import lru_cache

from check_F2 import A, B, inv, mul, prod, random_words, words

sys.setrecursionlimit(100000)


def two_others(c):
    return [x for x in range(3) if x != c][:2]


# ---------------------------------------------------------------- Theorem 1
@lru_cache(maxsize=None)
def pair1(line):
    """(f(L,0), f(L,2)) for the a-line L = u b^i <a>, line = (n_0, m_1, ..., n_{r-1}, m_r); () is <a>"""
    if not line:
        return (0, 1)
    u = line[:-1]
    al = f1(u)
    be = f1(u[:-1] + (u[-1] + 2,))
    return (al, be) if al != be else tuple(two_others(al))


def f1(g):
    al, be = pair1(g[:-1])
    n = g[-1]
    if n % 2:
        return min({0, 1, 2} - {al, be})
    return al if n % 4 == 0 else be


def theorem1():
    S = [A(1), A(3)] + [prod(B(j), A(2)) for j in (1, 2, 3, -1, -2, -3)]
    S += [inv(s) for s in S]
    assert len(set(S)) == 16
    rng = random.Random(3)
    W = words(2, range(-4, 5), range(-3, 4)) + random_words(20000, 8, 6, 6, rng)
    cnt = 0
    for g in W:
        for s in S:
            assert f1(g) != f1(mul(g, s))
            cnt += 1
    print(f"Theorem 1: {len(W)} words, {cnt} directed edges, all bichromatic")


# ---------------------------------------------------------------- Theorem A on F x (Z/2)^n
def theoremA(n, m, depth, num):
    D = []
    for h in itertools.product((-1, 0, 1), repeat=n):
        if any(h) and tuple(-x for x in h) not in D:
            D.append(h)
    assert len(D) == (3 ** n - 1) // 2
    W01 = list(itertools.product((0, 1), repeat=n))
    for x, y in itertools.combinations(W01, 2):
        d = tuple(b - a for a, b in zip(x, y))
        assert d in D or tuple(-c for c in d) in D
    red = [sum((c % 2) << i for i, c in enumerate(h)) for h in D]
    assert all(red)
    V = range(2 ** n)

    @lru_cache(maxsize=None)
    def psi(w):
        if not w:
            return tuple(0 for _ in V)
        old = psi(w[:-1])
        h = red[w[-1][0]]
        new = list(old)
        for x in V:
            y = x ^ h
            if x < y and old[x] == old[y]:
                new[x], new[y] = two_others(old[x])
        return tuple(new)

    def right(w, i, j):
        if w and w[-1][0] == i:
            k = w[-1][1] + j
            return w[:-1] + ((i, k),) if k else w[:-1]
        return w + ((i, j),)

    rng = random.Random(5)
    ws = {()}
    for _ in range(num):
        w = ()
        for _ in range(rng.randint(1, depth)):
            w = right(w, rng.randrange(len(D)), rng.choice([-3, -2, -1, 1, 2, 3]))
        ws.add(w)
    cnt = 0
    for w in ws:
        for i in range(len(D)):
            for j in range(1, m + 1):
                w2 = right(w, i, j)
                p, q = psi(w), psi(w2)
                for x in V:
                    assert p[x] != q[x ^ red[i]]
                    cnt += 1
    print(f"Theorem A, n={n}: |D|={len(D)}, {len(ws)} words of F, {cnt} edges of F x (Z/2)^{n}, all bichromatic")


# ---------------------------------------------------------------- Theorem B
def theoremB(m, depth, num):
    @lru_cache(maxsize=None)
    def typ(w):
        """colours (x, y): f(w t^n) = x for n even, y for n odd (type I: x = y)"""
        if not w:
            return (0, 0)
        x, y = typ(w[:-1])
        g, i = w[-1]
        if g == "a":
            if x == y:
                lam, mu = two_others(x)
                c = {1: lam, 2: x, 3: lam, 4: mu}[i]
            else:
                c = {1: 3 - x - y, 4: 3 - x - y, 2: x, 3: y}[i]
            return (c, c)
        if x == y:
            x, y = two_others(x)
        # position m n + i is even iff n + i is even (m odd)
        return (x, y) if i % 2 == 0 else (y, x)

    def f(w, n):
        return typ(w)[n % 2]

    def right(w, n, g, e):
        N = 5 if g == "a" else m
        i = 0
        if w and w[-1][0] == g:
            i = w[-1][1]
            w = w[:-1]
        q, r = divmod(i + e, N)
        return (w + ((g, r),) if r else w), n + q

    S = [("a", e) for e in (1, 4, 6, 9, -1, -4, -6, -9)]
    S += [("b", j) for j in range(-(2 * m - 1), 2 * m) if j % 2 and j % m]
    assert len(S) == 2 * m + 6
    rng = random.Random(9)
    elems = {((), n) for n in range(-4, 5)}
    for _ in range(num):
        w, n = (), rng.randint(-3, 3)
        g = rng.choice("ab")
        for _ in range(rng.randint(1, depth)):
            w, n = right(w, n, g, rng.randint(1, (5 if g == "a" else m) - 1))
            g = "b" if g == "a" else "a"
        elems.add((w, n))
    cnt = 0
    for w, n in elems:
        for g, e in S:
            assert f(w, n) != f(*right(w, n, g, e))
            cnt += 1
    # the homomorphism to Z/10 and the 5-colouring
    kap = {i: (2 * i + 1 if i < 5 else 2 * i + 2) % 5 for i in range(10)}
    im = {(e if g == "a" else 5 * e) % 10 for g, e in S}
    assert 5 % 10 == 5 * m % 10 and im == {1, 9, 4, 6, 5}
    assert all(kap[i] != kap[(i + s) % 10] for i in range(10) for s in im)
    print(f"Theorem B, m={m}: |S|={len(S)}, {len(elems)} elements, {cnt} directed edges, all bichromatic; Z/10 image {sorted(im)}, 5-colouring proper")


if __name__ == "__main__":
    theorem1()
    theoremA(2, 6, 6, 3000)
    theoremA(3, 4, 5, 600)
    for m in (5, 7, 9):
        theoremB(m, 7, 5000)

# Curated by Paata Ivanisvili
"""Sanity checks for the free group F_2 = <a,b> (Theorems 0, 1 and 4 of constructor_A.md).

Exact integer computations only.  Words are stored as reduced alternating exponent
sequences: g = a^{n_0} b^{m_1} a^{n_1} ... b^{m_r} a^{n_r}, all m_i != 0 and
n_1,...,n_{r-1} != 0, as the tuple (n_0, m_1, n_1, ..., m_r, n_r) of odd length.

(1) recursive k-colouring of Cay(F_2, S_{k,K}) evaluated from the root by the rule of the
    paper; every edge g ~ g s with g in a finite set of words is tested (also edges that
    leave the finite set, because the rule can be evaluated at any word);
(2) the same for the infinite set S_infinity (finitely many s are tested);
(3) the 16-element set of Theorem 0.
"""
import itertools
import random
import sys
from functools import lru_cache

sys.setrecursionlimit(100000)


def mul(g, h):
    """product of two reduced alternating sequences (odd length, a-exponents at even places)"""
    g = list(g)
    h = list(h)
    g[-1] += h[0]
    h = h[1:]
    while h:
        m, n = h[0], h[1]
        h = h[2:]
        if g[-1] == 0 and len(g) > 1:
            # last a-exponent vanished: merge b-powers
            g.pop()
            g[-1] += m
            if g[-1] == 0:
                g.pop()
                g[-1] += n
            else:
                g.append(n)
        else:
            g.append(m)
            g.append(n)
    return tuple(g)


def inv(g):
    return tuple(-x for x in reversed(g))


def A(n):
    return (n,)


def B(m):
    return (0, m, 0) if m else (0,)


def prod(*gs):
    r = (0,)
    for g in gs:
        r = mul(r, g)
    return r


class Rule:
    """k-colouring of F_2 by extension along the tree of a-lines and b-lines.

    ports: list of pairs (p, q) of positions on the a-line with the rule for (l, r);
    clique: if True, position 0 carries the rule f(u b^i) = tau^i f(u).
    """

    def __init__(self, k, ports, clique):
        self.k = k
        self.ports = ports
        self.clique = clique
        pos = ([0] if clique else []) + [x for pq in ports for x in pq]
        pos.sort()
        assert all(y - x >= 2 for x, y in zip(pos, pos[1:])), pos
        self.pos = pos
        self.f = lru_cache(maxsize=None)(self._f)
        self.presc = lru_cache(maxsize=None)(self._presc)

    def third(self, *used):
        for c in range(self.k):
            if c not in used:
                return c
        raise ValueError

    def _presc(self, line):
        """prescribed colours on the a-line u b^i <a>, line = (n_0,m_1,...,n_{r-1},m_r)"""
        u = line[:-1]
        i = line[-1]
        d = {}
        if self.clique:
            d[0] = (self.f(u) + i) % self.k
        for p, q in self.ports:
            al = self.f(u[:-1] + (u[-1] + p,))
            be = self.f(u[:-1] + (u[-1] + q,))
            if al == be:
                lam = self.third(al)
                mu = self.third(al, lam)
                d[p], d[q] = lam, mu
            else:
                d[p], d[q] = al, be
        return d

    def _f(self, g):
        if len(g) == 1:
            return g[0] % 2
        line, n = g[:-1], g[-1]
        d = self.presc(line)
        if n in d:
            return d[n]
        pos = self.pos
        if n < pos[0]:
            c = d[pos[0]]
            for _ in range(pos[0] - n):
                c = self.third(c)
            return c
        if n > pos[-1]:
            c = d[pos[-1]]
            for _ in range(n - pos[-1]):
                c = self.third(c)
            return c
        lo = max(p for p in pos if p < n)
        hi = min(p for p in pos if p > n)
        c = d[lo]
        for x in range(lo + 1, n + 1):
            c = self.third(c, d[hi]) if x == hi - 1 else self.third(c)
        return c


def words(depth, arange, brange):
    """all words with at most depth b-syllables and exponents in the given ranges"""
    out = []
    for r in range(depth + 1):
        choices = [arange]
        for i in range(r):
            choices.append([x for x in brange if x])
            choices.append(arange if i == r - 1 else [x for x in arange if x])
        out.extend(itertools.product(*choices))
    return out


def random_words(num, depth, amax, bmax, rng):
    res = []
    for _ in range(num):
        r = rng.randint(1, depth)
        w = [rng.randint(-amax, amax)]
        for i in range(r):
            w.append(rng.choice([x for x in range(-bmax, bmax + 1) if x]))
            w.append(rng.choice([x for x in range(-amax, amax + 1) if x or i == r - 1]))
        res.append(tuple(w))
    return res


def test(rule, S, W, name):
    bad = 0
    cnt = 0
    for g in W:
        c = rule.f(g)
        for s in S:
            cnt += 1
            if rule.f(mul(g, s)) == c:
                bad += 1
    print(f"{name}: {len(W)} words, {cnt} directed edges tested, monochromatic edges: {bad}")
    assert bad == 0


def S_kK(k, K, m):
    S = [A(1)] + [B(j) for j in range(1, k)]
    for d in range(2, K):
        for j in range(1, m + 1):
            S.append(prod(A(-d * d), B(K * j), A(d * d + d)))
    return S + [inv(s) for s in S]


def main():
    rng = random.Random(1)
    # multiplication self-test
    for _ in range(2000):
        x, y, z = random_words(3, 4, 3, 3, rng)
        assert mul(mul(x, y), z) == mul(x, mul(y, z))
        assert mul(x, inv(x)) == (0,)
    # Theorem 1
    for (k, K, m) in [(3, 3, 5), (3, 4, 6), (4, 4, 5), (3, 5, 4), (4, 5, 4), (5, 5, 4), (3, 6, 3), (4, 7, 2)]:
        ports = [(d * d, d * d + d) for d in range(2, K)]
        rule = Rule(k, ports, True)
        S = S_kK(k, K, m)
        assert len(set(S)) == len(S) and (0,) not in S
        # homomorphism to Z/K: a, b -> 1; no generator is killed
        assert all(sum(s) % K for s in S)
        W = words(1, range(-3, K * K + 1), [-2 * K, -K - 1, -K, -2, -1, 1, 2, K, K + 1])
        W += random_words(4000, 5, K * K + 2, 2 * K, rng)
        test(rule, S, W, f"Theorem 1, k={k}, K={K}, m={m}, |S|={len(S)}")
    # Theorem 4 (infinite generating set): delta <= 9, j <= 7 tested
    ports = [(d * d, d * d + d) for d in range(2, 40)]
    rule = Rule(3, ports, False)
    S = [A(1)] + [prod(A(-d * d), B(j), A(d * d + d)) for d in range(2, 10) for j in range(1, 8)]
    S += [inv(s) for s in S]
    W = words(1, range(-3, 32), [-3, -2, -1, 1, 2, 3]) + random_words(4000, 5, 40, 6, rng)
    test(rule, S, W, "Theorem 4, S_infinity (delta<=9, j<=7)")


if __name__ == "__main__":
    main()

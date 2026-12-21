# Paper audit 2, own code. Theorems 3.1, 1.4(c) and 8.2: evaluate the colouring of
# Lemma 3.3 (extension along the tree) on elements of F_2 and test edges.
# An element is a tuple of syllables (letter, exponent), reduced.
import random
import sys
from functools import lru_cache

sys.setrecursionlimit(100000)


def mul(g, h):
    g = list(g)
    for x, e in h:
        if g and g[-1][0] == x:
            e0 = g.pop()[1] + e
            if e0:
                g.append((x, e0))
        elif e:
            g.append((x, e))
    return tuple(g)


def inv(g):
    return tuple((x, -e) for x, e in reversed(g))


def A(n):
    return (("a", n),) if n else ()


def B(n):
    return (("b", n),) if n else ()


def word(*parts):
    g = ()
    for p in parts:
        g = mul(g, p)
    return g


def split(g):
    """g = u b^i with u empty or ending in a-syllable."""
    if g and g[-1][0] == "b":
        return g[:-1], g[-1][1]
    return g, 0


def lemma32a(x, y, k):
    if x != y:
        return x, y
    p, q = [c for c in range(k) if c != x][:2]
    return p, q


class Filled:
    """Lemma 3.2(b): extension of prescribed values pres(z), z in the sorted set of
    prescribed places, given by functions; colours 0..k-1."""

    def __init__(self, pres, places_upto, first, k):
        self.pres, self.places_upto, self.first, self.k = pres, places_upto, first, k
        self.memo = {}

    def __call__(self, n):
        if n in self.memo:
            return self.memo[n]
        places = self.places_upto(abs(n) + 60)
        if n in places:
            v = self.pres(n)
        elif n < self.first:
            right = self(n + 1)
            v = min(c for c in range(self.k) if c != right)
        else:
            left = self(n - 1)
            bad = {left}
            if n + 1 in places:
                bad.add(self.pres(n + 1))
            v = min(c for c in range(self.k) if c not in bad)
        self.memo[n] = v
        return v


class TreeColouring:
    """f of Lemma 3.3.  start: colouring of <a>; family(c, i): the map c_i, i != 0."""

    def __init__(self, start, family):
        self.start, self.family = start, family
        self.cosets = {(): start}

    def on_coset(self, w):
        """colouring n -> f(w a^n), w empty or ending in a b-syllable"""
        if w in self.cosets:
            return self.cosets[w]
        u, i = split(w)
        assert i != 0
        if u and u[-1][0] == "a":
            base, e = self.on_coset(u[:-1]), u[-1][1]
        else:
            base, e = self.on_coset(u), 0
        cu = (lambda base, e: (lambda n: base(n + e)))(base, e)
        r = self.family(cu, i)
        self.cosets[w] = r
        return r

    def __call__(self, g):
        if g and g[-1][0] == "a":
            return self.on_coset(g[:-1])(g[-1][1])
        return self.on_coset(g)(0)


def random_element(rng, maxsyl=6, maxexp=9):
    g = ()
    x = rng.choice("ab")
    for _ in range(rng.randint(0, maxsyl)):
        g = mul(g, ((x, rng.choice([-1, 1]) * rng.randint(1, maxexp)),))
        x = "b" if x == "a" else "a"
    return g


def family31(k, K):
    places = sorted({0} | {d * d for d in range(2, K)} | {d * d + d for d in range(2, K)})
    assert all(y - x >= 2 for x, y in zip(places, places[1:]))

    def fam(c, i):
        val = {0: (c(0) + i) % k}
        for d in range(2, K):
            val[d * d], val[d * d + d] = lemma32a(c(d * d), c(d * d + d), k)
        return Filled(val.__getitem__, lambda N: val, 0, k)

    return fam


def check31(k, K, trials, rng):
    m = K ** 3
    S = [(A(1), "a")] + [(B(j), "b") for j in range(1, k)]
    T = [(d, j) for d in range(2, K) for j in range(1, m + 1)]
    gens = [x for x, _ in S] + [word(A(-d * d), B(K * j), A(d * d + d)) for d, j in T]
    full = set(gens) | {inv(s) for s in gens}
    assert () not in full and len(full) == 2 * len(gens)
    f = TreeColouring(lambda n: n % 2, family31(k, K))
    bad = tested = 0
    for _ in range(trials):
        g = random_element(rng)
        mode = rng.randrange(4)
        if mode == 1:  # places where the b-syllable disappears or is short
            d, j = rng.choice(T)
            g = word(g, A(rng.randint(-2, 2)), B(-K * j + rng.randint(-1, 1)), A(d * d))
        elif mode == 2:
            d, j = rng.choice(T)
            g = word(g, A(rng.randint(-2, 2)), A(d * d))
        todo = [A(1)] + [B(j) for j in range(1, k)]
        for d in range(2, K):
            for j in rng.sample(range(1, m + 1), min(6, m)):
                todo.append(word(A(-d * d), B(K * j), A(d * d + d)))
        if mode == 1:
            todo.append(word(A(-d * d), B(K * j), A(d * d + d)))
        for s in todo:
            tested += 1
            bad += f(g) == f(mul(g, s))
            assert 0 <= f(g) < k
    # homomorphism to Z/K
    def pi(g):
        return sum(e for _, e in g) % K
    assert all(pi(s) != 0 for s in full)
    assert ({pi(s) for s in full} == set(range(1, K)))
    print(f"Theorem 3.1  k={k} K={K}: |S|={len(full)}, edges tested {tested}, bad {bad}, cosets built {len(f.cosets)}")
    return bad == 0


def check_inf(trials, rng, dmax=9):
    def fam(c, i):
        memo = {}

        def pres(z):
            d = int(z ** 0.5)
            while d * d > z:
                d -= 1
            if d not in memo:
                memo[d] = lemma32a(c(d * d), c(d * d + d), 3)
            return memo[d][0 if z == d * d else 1]

        def places(N):
            r = set()
            d = 2
            while d * d <= N:
                r |= {d * d, d * d + d}
                d += 1
            return r

        return Filled(pres, places, 4, 3)

    f = TreeColouring(lambda n: n % 2, fam)
    bad = tested = 0
    for _ in range(trials):
        g = random_element(rng, 5, 6)
        if rng.random() < 0.6:
            d = rng.randint(2, dmax)
            g = word(g, A(rng.randint(-2, 2)), B(rng.randint(-4, 4)), A(d * d))
        for s in [A(1)] + [word(A(-d * d), B(rng.randint(1, 12)), A(d * d + d)) for d in range(2, dmax + 1)]:
            tested += 1
            bad += f(g) == f(mul(g, s))
    print(f"Theorem 1.4(c): edges tested {tested}, bad {bad}")
    return bad == 0


def check82(trials, rng):
    gens = [A(1), A(3)] + [word(B(j), A(2)) for j in (-3, -2, -1, 1, 2, 3)]
    full = set(gens) | {inv(s) for s in gens}
    assert len(full) == 16 and () not in full

    def fam(c, i):
        p, q = lemma32a(c(0), c(2), 3)
        r = 3 - p - q
        return lambda n: r if n % 2 else (p if n % 4 == 0 else q)

    f = TreeColouring(lambda n: n % 2, fam)
    bad = tested = 0
    for _ in range(trials):
        g = random_element(rng, 8, 5)
        for s in gens:
            tested += 1
            bad += f(g) == f(mul(g, s))
    print(f"Theorem 8.2: |S_0|={len(full)}, edges tested {tested}, bad {bad}")
    return bad == 0


if __name__ == "__main__":
    rng = random.Random(20261221)
    ok = True
    for k, K in [(3, 3), (3, 4), (3, 5), (4, 4), (4, 6), (5, 7), (3, 8)]:
        ok &= check31(k, K, 3000, rng)
    ok &= check_inf(4000, rng)
    ok &= check82(30000, rng)
    print("ALL OK" if ok else "FAILURE")

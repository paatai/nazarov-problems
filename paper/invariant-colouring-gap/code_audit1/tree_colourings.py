#!/usr/bin/env python3
"""Auditor 1: finite test of the colourings of F_2 built with Lemma 3.3 (evidence only).

Written from the text of the paper.  Every free choice in the proofs (the pair p, q of Lemma 3.2(a), the
filling of the gaps in Lemma 3.2(b), the colouring of <a>) is made at random, so that the test covers
"for any choice" and not one canonical rule.

Tested: Theorem 3.1 (S_{k,K}), Theorem 1.4(c) (S_infinity), Theorem 8.2 (S_0).
Elements of F_2 are tuples of syllables ((letter, exponent), ...), letter 0 = a, letter 1 = b.
"""
import random
import sys


def mul(x, y):
    x = list(x)
    for (l, e) in y:
        if x and x[-1][0] == l:
            s = x[-1][1] + e
            x.pop()
            if s:
                x.append((l, s))
        else:
            x.append((l, e))
    return tuple(x)


def A(n):
    return ((0, n),) if n else ()


def B(n):
    return ((1, n),) if n else ()


def prod(*xs):
    r = ()
    for x in xs:
        r = mul(r, x)
    return r


def pair_pq(x, y, k, rnd):
    """Lemma 3.2(a): random p, q with p != q, p != y, q != x."""
    sols = [(p, q) for p in range(k) for q in range(k) if p != q and p != y and q != x]
    assert sols
    return rnd.choice(sols)


class Line:
    """A map c: Z -> [k] with c(n) != c(n+1), prescribed on a set of places with gaps >= 2, filled lazily."""

    def __init__(self, k, prescribed, places, rnd):
        self.k, self.pre, self.places, self.rnd = k, prescribed, places, rnd
        self.val = {}

    def __call__(self, n):
        if n in self.val:
            return self.val[n]
        lo, hi = self.places(n)          # consecutive prescribed places lo <= n < hi (None = none)
        if lo == n:
            self.val[n] = self.pre(n)
            return self.val[n]
        if lo is None and hi is None:    # no prescribed places at all
            raise RuntimeError
        if lo is None:                   # left of the smallest place: go left one point at a time
            t = hi
            self(hi)
            while t > n:
                if t - 1 not in self.val:
                    self.val[t - 1] = self.rnd.choice([c for c in range(self.k) if c != self.val[t]])
                t -= 1
            return self.val[n]
        if hi is None:                   # right of the largest place
            t = lo
            self(lo)
            while t < n:
                if t + 1 not in self.val:
                    self.val[t + 1] = self.rnd.choice([c for c in range(self.k) if c != self.val[t]])
                t += 1
            return self.val[n]
        assert hi - lo >= 2
        self(lo), self(hi)
        for t in range(lo + 1, hi):      # Lemma 3.2(b), from left to right
            bad = {self.val[t - 1]}
            if t == hi - 1:
                bad.add(self.val[hi])
            self.val[t] = self.rnd.choice([c for c in range(self.k) if c not in bad])
        return self.val[n]


class TreeColouring:
    """The map f of Lemma 3.3.  family(c, i) returns c_i for i != 0."""

    def __init__(self, base, family):
        self.family = family
        self.lines = {(): base}
        self.shared = {}

    def line(self, w):
        """colouring n -> f(w a^n), w empty or ending with b"""
        if w in self.lines:
            return self.lines[w]
        assert w[-1][0] == 1
        u, i = w[:-1], w[-1][1]
        if u:
            assert u[-1][0] == 0
            e, wp = u[-1][1], u[:-1]
        else:
            e, wp = 0, ()
        parent = self.line(wp)
        key = u
        if key not in self.shared:       # the data p_delta, q_delta depend on u only, not on i
            self.shared[key] = self.family(lambda n, P=parent, s=e: P(n + s))
        self.lines[w] = self.shared[key](i)
        return self.lines[w]

    def __call__(self, g):
        if g and g[-1][0] == 0:
            return self.line(g[:-1])(g[-1][1])
        return self.line(g)(0)


def places_from(sorted_list):
    import bisect

    def places(n):
        j = bisect.bisect_right(sorted_list, n) - 1
        lo = sorted_list[j] if j >= 0 else None
        hi = sorted_list[j + 1] if j + 1 < len(sorted_list) else None
        return lo, hi
    return places


def make_SkK(k, K, rnd):
    Z = [0]
    for d in range(2, K):
        Z += [d * d, d * d + d]
    assert all(y - x >= 2 for x, y in zip(Z, Z[1:]))
    places = places_from(Z)

    def family(c):
        pq = {}
        for d in range(2, K):
            p, q = pair_pq(c(d * d), c(d * d + d), k, rnd)
            pq[d * d], pq[d * d + d] = p, q
        c0 = c(0)

        def ci(i):
            assert i != 0
            pre = dict(pq)
            pre[0] = (c0 + i) % k
            return Line(k, lambda n: pre[n], places, rnd)
        return ci
    base = Line(k, lambda n, t={}: t.setdefault(n, rnd.randrange(k)), places, rnd)
    return TreeColouring(base, family)


def make_Sinf(rnd, Dmax):
    k = 3
    Z = []
    for d in range(2, Dmax + 3):
        Z += [d * d, d * d + d]
    assert all(y - x >= 2 for x, y in zip(Z, Z[1:]))
    places = places_from(Z)

    def family(c):
        pq = {}

        def pre(n):
            if n not in pq:
                d = int(n ** 0.5)
                while d * d > n:
                    d -= 1
                while (d + 1) * (d + 1) <= n:
                    d += 1
                p, q = pair_pq(c(d * d), c(d * d + d), k, rnd)
                pq[d * d], pq[d * d + d] = p, q
            return pq[n]
        star = Line(k, pre, places, rnd)

        def ci(i):
            assert i != 0
            return star
        return ci
    base = Line(k, lambda n, t={}: t.setdefault(n, rnd.randrange(k)), places, rnd)
    return TreeColouring(base, family)


def make_S0(rnd):
    def family(c):
        p, q = pair_pq(c(0), c(2), 3, rnd)
        r = 3 - p - q

        def ci(i):
            assert i != 0
            return lambda n: r if n % 2 else (p if n % 4 == 0 else q)
        return ci
    x, y = rnd.sample(range(3), 2)
    return TreeColouring(lambda n: x if n % 2 else y, family)


def ball(R):
    gens = [A(1), A(-1), B(1), B(-1)]
    seen, front = {()}, [()]
    for _ in range(R):
        new = []
        for g in front:
            for s in gens:
                h = mul(g, s)
                if h not in seen:
                    seen.add(h)
                    new.append(h)
        front = new
    return seen


def random_element(rnd, nsyl, special_a, bmax):
    g = ()
    for _ in range(rnd.randint(0, nsyl)):
        g = mul(g, A(rnd.choice(special_a) if rnd.random() < .7 else rnd.randint(-30, 30)))
        g = mul(g, B(rnd.choice([1, -1]) * rnd.randint(1, bmax)))
    if rnd.random() < .7:
        g = mul(g, A(rnd.choice(special_a)))
    return g


def test(f, gens, elems, name):
    bad = edges = 0
    for g in elems:
        c = f(g)
        for s in gens:
            edges += 1
            if f(mul(g, s)) == c:
                bad += 1
    print(f"{name}: {edges} edges tested, {bad} monochromatic")
    return bad


def main():
    rnd = random.Random(20261221)
    total = 0
    for (k, K) in [(3, 3), (3, 4), (4, 4), (3, 5), (4, 5), (5, 5), (3, 6), (4, 7), (7, 7)]:
        m = K ** 3
        js = sorted(set(list(range(1, 4)) + [m - 1, m] + [rnd.randint(1, m) for _ in range(6)]))
        if K <= 4:
            js = list(range(1, m + 1))
        gens = [A(1)] + [B(j) for j in range(1, k)]
        S = [prod(A(-d * d), B(K * j), A(d * d + d)) for d in range(2, K) for j in js]
        assert all(s != () for s in S)
        gens += S
        f = make_SkK(k, K, rnd)
        spec = [0]
        for d in range(2, K):
            spec += [d * d, d * d + d, -d * d, -(d * d + d), d, -d]
        el = list(ball(4)) + [random_element(rnd, 5, spec, 3 * K) for _ in range(1200)]
        # words with b-exponents that are multiples of K, so that cancellations b^{i} -> b^{i+Kj} = 1 occur
        for _ in range(1200):
            g = random_element(rnd, 3, spec, K)
            d = rnd.randint(2, K - 1)
            g = prod(g, B(-K * rnd.choice(js)), A(d * d))
            el.append(g)
        total += test(f, gens, el, f"Theorem 3.1, S_({k},{K}), {'all' if K <= 4 else 'sampled'} j <= m={m}")

    f = make_Sinf(rnd, 60)
    gens = [A(1)] + [prod(A(-d * d), B(j), A(d * d + d)) for d in list(range(2, 12)) + [25, 40]
                     for j in [1, 2, 3, 5, 17, 1000]]
    spec = [0]
    for d in range(2, 8):
        spec += [d * d, d * d + d, -d * d, -(d * d + d), d, -d]
    el = list(ball(5)) + [random_element(rnd, 5, spec, 5) for _ in range(3000)]
    for _ in range(3000):
        g = random_element(rnd, 3, spec, 4)
        d = rnd.randint(2, 11)
        el.append(prod(g, B(-rnd.choice([1, 2, 3, 5, 17, 1000])), A(d * d)))
    total += test(f, gens, el, "Theorem 1.4(c), S_infinity (sample of generators)")

    f = make_S0(rnd)
    gens = [A(1), A(3)] + [prod(B(j), A(2)) for j in (1, 2, 3, -1, -2, -3)]
    el = list(ball(8)) + [random_element(rnd, 8, [0, 1, 2, 3, -2, -1], 4) for _ in range(20000)]
    total += test(f, gens, el, "Theorem 8.2, S_0")
    print("TOTAL monochromatic edges:", total)

    # negative controls: elements that are not in S must be able to produce monochromatic pairs
    f = make_SkK(3, 4, rnd)
    el = list(ball(5))
    n1 = test(f, [B(3)], el, "control: b^3 is not in S_(3,4); all pairs {g, g b^3} should be monochromatic")
    n2 = test(f, [A(2), A(3)], el, "control: a^2, a^3 are not in S_(3,4); some pairs should be monochromatic")
    assert n1 == len(el) and n2 > 0
    return 1 if total else 0


if __name__ == "__main__":
    sys.setrecursionlimit(10000)
    sys.exit(main())

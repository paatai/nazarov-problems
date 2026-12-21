# Curated by Paata Ivanisvili
"""Hostile audit A of constructor_A.md: independent checks for Theorems A and B (evidence only).

  A   F x (Z/2)^n, n = 2, 3: elements are (tuple of letters, bit mask); the colouring of the statement is
      evaluated by the rule Phi_h along the syllables; all edges from random elements, 1 <= j <= m.
  B   Gamma_m = <a,b | a^5 = b^m>: elements are normal forms t^z * (alternating a^i, b^j, 0<i<5, 0<j<m)
      computed by a rewriting of plain words; the 3-colouring is evaluated coset by coset.
  Bf  finite windows for the counts "4 of 5", "2 of 5", "K-2 of m" by SAT (cardinality by enumeration of the
      set of monochromatic indices), m = 5, 7, 9, 11, 13.
"""
import itertools
import random
import sys
from functools import lru_cache

from pysat.solvers import Cadical153

sys.setrecursionlimit(100000)


def others(c):
    return [x for x in (0, 1, 2) if x != c]


# ------------------------------------------------------------------ Theorem A
def theorem_A(n, m, trials, rng):
    vecs = [h for h in itertools.product((-1, 0, 1), repeat=n) if any(h)]
    D = [h for h in vecs if h > tuple(-x for x in h)]
    assert len(D) == (3 ** n - 1) // 2
    mask = [sum((x % 2) << i for i, x in enumerate(h)) for h in D]
    assert 0 not in mask and set(mask) == set(range(1, 2 ** n))

    @lru_cache(None)
    def psi(w):                         # w = tuple of (generator, non-zero exponent), reduced
        if not w:
            return (0, 1, 2, 0, 1, 2, 0, 1)[: 2 ** n]
        old, h = psi(w[:-1]), mask[w[-1][0]]
        new = list(old)
        for x in range(2 ** n):
            if old[x] == old[x ^ h]:
                new[x] = others(old[x])[0 if x < x ^ h else 1]
        return tuple(new)

    def times(w, i, j):
        if w and w[-1][0] == i:
            k = w[-1][1] + j
            return w[:-1] + (((i, k),) if k else ())
        return w + ((i, j),)

    cnt = 0
    for _ in range(trials):
        w = ()
        for _ in range(rng.randint(0, 7)):
            w = times(w, rng.randrange(len(D)), rng.choice([-m, -3, -2, -1, 1, 2, 3, m]))
        for i in range(len(D)):
            for j in range(-m, m + 1):
                if j:
                    p, q = psi(w), psi(times(w, i, j))
                    for x in range(2 ** n):
                        assert p[x] != q[x ^ mask[i]]
                        cnt += 1
    print(f"A: n={n}, m={m}: {cnt} directed edges bichromatic")


# ------------------------------------------------------------------ Theorem B
class TorusKnotGroup:
    def __init__(self, m):
        self.m = m
        self.ord = {"a": 5, "b": m}

    def mul(self, g, x, e):
        """g = (z, syllables); right multiplication by x^e; t = a^5 = b^m is central"""
        z, w = g
        if w and w[-1][0] == x:
            e += w[-1][1]
            w = w[:-1]
        q, r = divmod(e, self.ord[x])
        return (z + q, w + ((x, r),) if r else w)

    @lru_cache(None)
    def kind(self, w):
        """(colour of w t^z for even z, for odd z)"""
        if not w:
            return (0, 0)
        (x0, x1), (s, r) = self.kind(w[:-1]), w[-1]
        if s == "a":
            if x0 == x1:
                k, (l, u) = x0, others(x0)
                c = (k, l, k, l, u)[r]
            else:
                c = (None, 3 - x0 - x1, x0, x1, 3 - x0 - x1)[r]
            return (c, c)
        # b-coset: position r + m z on the line; colour by the parity of the position
        ev, od = (x0, x1) if x0 != x1 else others(x0)
        return (ev, od) if r % 2 == 0 else (od, ev)

    def f(self, g):
        return self.kind(g[1])[g[0] % 2]


def theorem_B(m, trials, rng):
    G = TorusKnotGroup(m)
    S = [("a", e) for e in (1, 4, 6, 9, -1, -4, -6, -9)] + [("b", j) for j in range(1 - 2 * m, 2 * m, 2) if j % m]
    assert len(S) == 2 * m + 6
    # relation check
    for g in [(0, ()), (3, (("a", 2), ("b", 1)))]:
        assert G.mul(g, "a", 5) == G.mul(g, "b", m) == (g[0] + 1, g[1])
    cnt = 0
    for _ in range(trials):
        g = (rng.randint(-3, 3), ())
        for _ in range(rng.randint(0, 9)):
            g = G.mul(g, rng.choice("ab"), rng.randint(-2 * m, 2 * m))
        c = G.f(g)
        for x, e in S:
            assert G.f(G.mul(g, x, e)) != c
            cnt += 1
    # homomorphism to Z/10 and the 5-colouring
    pi = {(x, e): (e if x == "a" else 5 * e) % 10 for x, e in S}
    kap = [(2 * i + 1) % 5 for i in range(5)] + [(2 * i + 2) % 5 for i in range(5, 10)]
    assert 0 not in pi.values() and all(kap[i] != kap[(i + s) % 10] for i in range(10) for s in pi.values())
    print(f"B: m={m}: {cnt} directed edges bichromatic; 5-colouring of the image in Z/10 proper")


def mono_patterns(npts, edges, pairs, k):
    """all sets I such that some proper k-colouring has exactly the pairs in I monochromatic: min and max of |I|"""
    res = []
    for size in range(len(pairs) + 1):
        ok = False
        for I in itertools.combinations(range(len(pairs)), size):
            with Cadical153() as s:
                v = lambda x, c: x * k + c + 1
                for x in range(npts):
                    s.add_clause([v(x, c) for c in range(k)])
                    for c, d in itertools.combinations(range(k), 2):
                        s.add_clause([-v(x, c), -v(x, d)])
                for x, y in edges:
                    for c in range(k):
                        s.add_clause([-v(x, c), -v(y, c)])
                for i, (x, y) in enumerate(pairs):
                    for c in range(k):
                        if i in I:
                            s.add_clause([-v(x, c), v(y, c)])
                        else:
                            s.add_clause([-v(x, c), -v(y, c)])
                if s.solve():
                    ok = True
                    break
        if ok:
            res.append(size)
    return min(res), max(res)


def windows():
    Ea = [(x, y) for x in range(10) for y in range(x + 1, 10) if y - x in (1, 4, 6, 9)]
    Pa = [(i, i + 5) for i in range(5)]
    r = {k: mono_patterns(10, Ea, Pa, k) for k in (3, 4, 5)}
    assert r[3][0] == 4 and r[4][0] == 2 and r[5][0] == 0
    print("Bf: a-window, (min,max) number of mono pairs of 5:", r)
    for m in (5, 7, 9):
        Eb = [(x, y) for x in range(2 * m) for y in range(x + 1, 2 * m) if (y - x) % 2 and (y - x) % m]
        Pb = [(i, i + m) for i in range(m)]
        r = {k: mono_patterns(2 * m, Eb, Pb, k) for k in (3, 4)}
        assert r[3][1] == 1 and r[4][1] == 2
        print(f"Bf: b-window m={m}, (min,max) number of mono pairs of {m}:", r)


if __name__ == "__main__":
    rng = random.Random(4711)
    theorem_A(2, 12, 400, rng)
    theorem_A(3, 6, 150, rng)
    for m in (5, 7, 9, 13):
        theorem_B(m, 6000, rng)
    windows()

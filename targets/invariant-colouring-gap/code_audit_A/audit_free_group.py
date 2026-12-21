# Curated by Paata Ivanisvili
"""Hostile audit A of constructor_A.md: independent checks for Theorems 1, 2, 4 (evidence only).

Written from the statements, without using the constructor's scripts.  Elements of F_2 are plain
strings over the letters a, A = a^-1, b, B = b^-1, reduced by a stack; the lines, the root u of a
b-line and the port positions are read off from the string.  No syllable arithmetic is shared with
code_A/.

  T1  Theorem 1: the 3-colouring is proper on ALL edges that start in the ball of radius R
      (word length) and on random long words;
  T2  Theorem 2: the k-colouring is proper for all three types of edges, with the true m = K^3 for
      small K; the homomorphism to Z/K; the clique 1, b, ..., b^(k-1);
  T4  Theorem 4: the 3-colouring for S_infinity, many (delta, j);
  LB  the identities g_v^-1 g_w a^delta = s_{delta, w-v} (as reduced words) for all v < w <= m.
"""
import random
import sys
from functools import lru_cache

sys.setrecursionlimit(1000000)
INV = {"a": "A", "A": "a", "b": "B", "B": "b"}


def red(w):
    st = []
    for ch in w:
        if st and st[-1] == INV[ch]:
            st.pop()
        else:
            st.append(ch)
    return "".join(st)


def inv(w):
    return "".join(INV[c] for c in reversed(w))


def pw(x, n):
    return x * n if n >= 0 else INV[x] * (-n)


def strip_last(w, letters):
    """write w = u * v with v the maximal suffix over `letters`; return (u, signed exponent of v)"""
    i = len(w)
    while i and w[i - 1] in letters:
        i -= 1
    v = w[i:]
    return w[:i], (len(v) if v and v[0].islower() else -len(v))


class Colouring:
    """k-colouring of F_2 built along the tree of a-lines.
    mode 'four': A_0 = {1,3}, ports 0, 2 (Theorem 1);  mode 'path': A_0 = {1}, ports as given."""

    def __init__(self, k, pairs, clique, mode):
        self.k, self.pairs, self.clique, self.mode = k, pairs, clique, mode
        self.line = lru_cache(None)(self._line)
        self.col = lru_cache(None)(self._col)

    def _line(self, gL):
        """prescribed values {position: colour} on the a-line with g_L = gL (empty or ending with b^+-1)"""
        if gL == "":
            return None
        u, i = strip_last(gL, "bB")
        assert i != 0 and (u == "" or u[-1] in "aA")
        d = {}
        if self.clique:
            d[0] = (self.col(u) + i) % self.k
        for p, q in self.pairs:
            al, be = self.col(red(u + pw("a", p))), self.col(red(u + pw("a", q)))
            if al == be:
                rest = [c for c in range(self.k) if c != al]
                d[p], d[q] = rest[0], rest[1]
            else:
                d[p], d[q] = al, be
        return d

    def _col(self, w):
        gL, n = strip_last(w, "aA")
        d = self.line(gL)
        if d is None:                      # the line <a>
            return n % 2
        if self.mode == "four":
            al, be = d[0], d[2]
            if n % 2:
                return next(c for c in range(3) if c not in (al, be))
            return al if n % 4 == 0 else be
        if n in d:
            return d[n]
        left = [p for p in d if p < n]
        right = [p for p in d if p > n]
        if not left:                       # to the left of all ports: walk down from the first port
            c, x = d[min(right)], min(right)
            while x > n:
                c, x = (c + 1) % self.k, x - 1
            return c
        c, x = d[max(left)], max(left)
        stop = min(right) if right else None
        while x < n:
            x += 1
            bad = {c} | ({d[stop]} if stop is not None and x == stop - 1 else set())
            c = next(y for y in range(self.k) if y not in bad)
        return c


def ball(R):
    out, front = [""], [""]
    for _ in range(R):
        front = [w + x for w in front for x in "aAbB" if not (w and w[-1] == INV[x])]
        out += front
    return out


def random_word(rng, L):
    w = ""
    while len(w) < L:
        x = rng.choice("ab")
        n = rng.choice([-1, 1]) * rng.choice([1, 1, 2, 2, 3, 4, 5, 6, 9, 12])
        w = red(w + pw(x, n))
    return w


def check(col, S, words, name):
    cnt = 0
    for w in words:
        c = col.col(w)
        for s in S:
            assert col.col(red(w + s)) != c, (name, w, s)
            cnt += 1
    print(f"{name}: {len(words)} words, {cnt} directed edges, all bichromatic")


def sym(S):
    S = [red(s) for s in S]
    return S + [inv(s) for s in S]


def main():
    rng = random.Random(20261221)

    # ---- Theorem 1
    S0 = sym(["a", "aaa"] + [pw("b", j) + "aa" for j in (1, 2, 3, -1, -2, -3)])
    assert len(set(S0)) == 16 and "" not in S0
    c1 = Colouring(3, [(0, 2)], False, "four")
    check(c1, S0, ball(9), "Theorem 1, full ball of word radius 9")
    check(c1, S0, [random_word(rng, rng.randint(10, 60)) for _ in range(20000)], "Theorem 1, random long words")
    hom = lambda w, xa, xb, M: sum({"a": xa, "A": -xa, "b": xb, "B": -xb}[c] for c in w) % M
    assert {hom(s, 1, 0, 4) for s in S0} == {1, 2, 3}
    for v in range(4):
        for w in range(4):
            if v != w:
                assert red(inv("b" * v) + "b" * w + "aa") in S0

    # ---- Theorem 2 (true m = K^3 for K = 3, 4; smaller range of j for larger K in the edge test)
    for k, K in [(3, 3), (3, 4), (4, 4), (3, 5), (4, 5), (5, 5), (3, 6), (5, 7)]:
        m = K ** 3
        s = lambda de, j: red(pw("a", -de * de) + pw("b", K * j) + pw("a", de * de + de))
        # lower bound identities, all v < w <= m
        for de in range(2, K):
            for v in range(0, m, 7):
                gv = pw("a", -de * de) + pw("b", K * v) + pw("a", de * de)
                for w in range(v + 1, m + 1, 5):
                    gw = pw("a", -de * de) + pw("b", K * w) + pw("a", de * de)
                    assert red(inv(gv) + gw + pw("a", de)) == s(de, w - v)
        assert K * (K - 1) * (K - 1) < 2 * (m + 1)
        J = range(1, m + 1) if K <= 4 else [1, 2, 3, K, m]
        full = sym(["a"] + [pw("b", j) for j in range(1, k)] + [s(de, j) for de in range(2, K) for j in range(1, m + 1)])
        assert len(set(full)) == len(full) == 2 * (1 + (k - 1) + (K - 2) * m) and "" not in full
        assert all(hom(x, 1, 1, K) != 0 for x in full)
        S = sym(["a"] + [pw("b", j) for j in range(1, k)] + [s(de, j) for de in range(2, K) for j in J])
        c2 = Colouring(k, [(de * de, de * de + de) for de in range(2, K)], True, "path")
        words = ball(5 if K <= 4 else 4) + [random_word(rng, rng.randint(5, 40)) for _ in range(400)]
        # words that sit exactly at the ports, with every residue of i and cancellation of the b-power
        for _ in range(400):
            u, _i = strip_last(random_word(rng, rng.randint(0, 25)) or "a", "bB")
            i = rng.choice([0, 0, 1, -1, 2, -2, K, -K, 2 * K, -2 * K, -K * m])
            de = rng.randint(2, K - 1)
            words.append(red(u + pw("b", i) + pw("a", rng.choice([0, de * de, de * de + de]))))
        check(c2, S, words, f"Theorem 2, (k,K)=({k},{K}), |S|={len(full)}, tested s: {len(S)}")
        clique = ["b" * i for i in range(k)]
        assert all(red(inv(x) + y) in full for x in clique for y in clique if x != y)

    # ---- Theorem 4
    c4 = Colouring(3, [(de * de, de * de + de) for de in range(2, 12)], False, "path")
    S = sym(["a"] + [pw("a", -de * de) + pw("b", j) + pw("a", de * de + de) for de in range(2, 9) for j in (1, 2, 3, 4, 7, 50)])
    words = ball(6) + [random_word(rng, rng.randint(5, 40)) for _ in range(1500)]
    for _ in range(1500):
        u, _i = strip_last(random_word(rng, rng.randint(0, 25)) or "a", "bB")
        de = rng.randint(2, 8)
        words.append(red(u + pw("b", rng.choice([0, 0, 1, -1, 2, -2, -3, -4, -7, -50])) + pw("a", rng.choice([de * de, de * de + de]))))
    check(c4, S, words, "Theorem 4, S_infinity (delta <= 8, several j)")


if __name__ == "__main__":
    main()

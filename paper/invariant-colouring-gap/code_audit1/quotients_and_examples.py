#!/usr/bin/env python3
"""Auditor 1: finite tests for the lower bounds (Sections 3, 8, 9), for the rigid graph of Section 6 and for the
colourings of Theorems 8.3 and 8.4.  Evidence only.

By Proposition 9.1 every finite action without fixed points of elements of S gives a graph with chromatic number at least
chi_inv(Gamma, S).  So a finite action whose graph has fewer than the claimed number of colours would refute the paper.
"""
import itertools
import random
import sys

from pysat.solvers import Cadical153

rnd = random.Random(11)


def colourable(n, edges, k):
    edges = {(min(u, v), max(u, v)) for u, v in edges}
    assert all(u != v for u, v in edges)
    with Cadical153() as s:
        for v in range(n):
            s.add_clause([k * v + c + 1 for c in range(k)])
        for u, v in edges:
            for c in range(k):
                s.add_clause([-(k * u + c + 1), -(k * v + c + 1)])
        s.add_clause([1])
        return s.solve()


def compose(p, q):            # (p q)(x) = p(q(x))
    return [p[y] for y in q]


def inverse(p):
    r = [0] * len(p)
    for i, x in enumerate(p):
        r[x] = i
    return r


def power(p, n):
    if n < 0:
        p, n = inverse(p), -n
    r = list(range(len(p)))
    while n:
        if n & 1:
            r = compose(p, r)
        p = compose(p, p)
        n >>= 1
    return r


def lift(K, shift, n):
    """random permutation of Z/K x [n] that covers x -> x + shift"""
    p = [0] * (K * n)
    for x in range(K):
        s = list(range(n))
        rnd.shuffle(s)
        for i in range(n):
            p[x * n + i] = ((x + shift) % K) * n + s[i]
    return p


def word(perms):
    r = perms[-1]
    for p in reversed(perms[:-1]):
        r = compose(p, r)
    return r


def thm31():
    for (k, K, sizes) in [(3, 3, (1, 5, 40)), (3, 4, (1, 2, 5, 10, 20)), (4, 4, (3, 10)), (3, 5, (1, 2, 4, 8)), (5, 5, (4,))]:
        for n in sizes:
            for rep in range(4):
                a, b = lift(K, 1, n), lift(K, 1, n)
                gens = [a] + [power(b, j) for j in range(1, k)]
                bK = power(b, K)
                for d in range(2, K):
                    left, right = power(a, -d * d), power(a, d * d + d)
                    pw = bK
                    for j in range(1, K ** 3 + 1):
                        gens.append(word([left, pw, right]))
                        pw = compose(pw, bK)
                N = K * n
                assert all(g[y] != y for g in gens for y in range(N))
                E = [(y, g[y]) for g in gens for y in range(N)]
                assert not colourable(N, E, K - 1) and colourable(N, E, K)
        print(f"Theorem 3.1, S_({k},{K}), m = {K ** 3}: random actions on Z/{K} x [n], n in {sizes}: chromatic number exactly {K}")


def thm82():
    for n in (1, 3, 10, 40, 100):
        for rep in range(5):
            a, b = lift(4, 1, n), lift(4, 0, n)
            a2 = power(a, 2)
            gens = [a, power(a, 3)] + [compose(power(b, j), a2) for j in (1, 2, 3, -1, -2, -3)]
            N = 4 * n
            E = [(y, g[y]) for g in gens for y in range(N)]
            assert not colourable(N, E, 3) and colourable(N, E, 4)
    print("Theorem 8.2: random actions on Z/4 x [n], n <= 100: chromatic number exactly 4")


def dirs(n):
    D = []
    for h in itertools.product((-1, 0, 1), repeat=n):
        if any(h) and tuple(-x for x in h) not in D:
            D.append(h)
    assert len(D) == (3 ** n - 1) // 2
    return D


def thm83():
    n = 2
    D = dirs(n)
    V = list(itertools.product((0, 1), repeat=n))
    for N in (1, 4, 10, 25):
        for rep in range(3):
            idx = {(x, i): r for r, (x, i) in enumerate(itertools.product(V, range(N)))}
            E = []
            for h in D:
                s = list(range(N))
                rnd.shuffle(s)
                pw = s
                for j in range(1, 8 ** n + 1):
                    for x in V:
                        y = tuple((p + q) % 2 for p, q in zip(x, h))
                        E += [(idx[(x, i)], idx[(y, pw[i])]) for i in range(N)]
                    pw = compose(pw, s)
            assert not colourable(len(idx), E, 3) and colourable(len(idx), E, 4)
    print("Theorem 8.3, n = 2, m = 64: random finite actions: chromatic number exactly 4 = 2^n")
    # the 3-colouring psi_w, for n = 2, 3; w = tuple of syllables (index of h, exponent)
    for n in (2, 3):
        D = dirs(n)
        V = list(itertools.product((0, 1), repeat=n))
        add = lambda x, h: tuple((p + q) % 2 for p, q in zip(x, h))
        psi = {(): {x: rnd.randrange(3) for x in V}}
        phi = {}

        def get(w):
            if w in psi:
                return psi[w]
            wp, (h, i) = w[:-1], w[-1]
            if (wp, h) not in phi:
                old, new = get(wp), {}
                for x in V:
                    if x not in new:
                        y = add(x, D[h])
                        sol = [(p, q) for p in range(3) for q in range(3) if p != q and p != old[y] and q != old[x]]
                        new[x], new[y] = rnd.choice(sol)
                phi[(wp, h)] = new
            psi[w] = phi[(wp, h)]
            return psi[w]

        def times(w, h, j):
            if w and w[-1][0] == h:
                e = w[-1][1] + j
                return w[:-1] + (((h, e),) if e else ())
            return w + ((h, j),)
        cnt = 0
        for _ in range(4000):
            w = ()
            for _ in range(rnd.randint(0, 6)):
                w = times(w, rnd.randrange(len(D)), rnd.choice((-3, -2, -1, 1, 2, 3)))
            for h in range(len(D)):
                for j in (1, 2, 3, 8 ** n, -1, -2, -3):
                    w2 = times(w, h, j)
                    for x in V:
                        cnt += 1
                        assert get(w)[x] != get(w2)[add(x, D[h])]
        print(f"Theorem 8.3, n = {n}: the 3-colouring (w, x) -> psi_w(x) is proper on {cnt} tested edges")


def thm84():
    # finite pieces
    X5 = [(i, i + 5) for i in range(5)]
    allowed = {1, 4, 6, 9}
    for k, lo in ((3, 4), (4, 2)):
        best = 5
        for col in itertools.product(range(k), repeat=10):
            if col[0] != 0:
                break
            if all(col[u] != col[v] for u in range(10) for v in range(u) if u - v in allowed):
                best = min(best, sum(col[u] == col[v] for u, v in X5))
        assert best == lo
        print(f"Theorem 8.4 / Remark 8.5: with {k} colours at least {best} of the 5 pairs in <a> are monochromatic (exhaustive)")
    # random actions with a^5 = b^m = t of order 2
    for m in (5, 7, 9, 11):
        for r in (1, 2, 3):
            N = 10 * m * r                       # 5 m r pairs {y, ty}
            P = N // 2
            t = [y ^ 1 for y in range(N)]

            def root(q):
                """random permutation p with p^q = t, all cycles of length 2q, q odd"""
                pairs = list(range(P))
                rnd.shuffle(pairs)
                p = [None] * N
                for c in range(P // q):
                    blk = pairs[c * q:(c + 1) * q]
                    cyc = [2 * x + rnd.randrange(2) for x in blk]
                    cyc = cyc + [y ^ 1 for y in cyc]
                    for i in range(2 * q):
                        p[cyc[i]] = cyc[(i + 1) % (2 * q)]
                return p
            a, b = root(5), root(m)
            assert power(a, 5) == t == power(b, m)
            gens = [power(a, e) for e in (1, 4, 6, 9)] + [power(b, j) for j in range(1, 2 * m, 2) if j % m]
            E = [(y, g[y]) for g in gens for y in range(N)]
            c4 = colourable(N, E, 4)
            c3 = colourable(N, E, 3)
            c5 = colourable(N, E, 5)
            assert not c3
            if m >= 7:
                assert not c4
            print(f"Theorem 8.4, m = {m}: random action on {N} points: 3-colourable {c3}, 4-colourable {c4}, 5-colourable {c5}")
    # kappa on Z/10
    kap = {}
    for i in range(5):
        kap[i], kap[i + 5] = (2 * i) % 5, (2 * i + 1) % 5
    assert all(kap[x] != kap[(x + s) % 10] for x in range(10) for s in (1, 9, 4, 6, 5))
    # the 3-colouring along the tree of cosets; g = (w, k) means w t^k, w = reduced word in C_5 * C_m
    for m in (5, 7, 9, 15):
        state = {(): (0, 0)}                       # coset w<t>: (colour for even k, colour for odd k)

        def get(w):
            if w in state:
                return state[w]
            l, i = w[-1]
            x, y = get(w[:-1])
            key = w[:-1]
            if l == 0:                             # statement (A), the coset key*A
                if x == y:
                    u, v = random.Random(repr(key)).sample([c for c in range(3) if c != x], 2)
                    cl = [x, u, x, u, v]
                    res = (cl[i], cl[i])
                else:
                    z = 3 - x - y
                    cl = [None, z, x, y, z]
                    res = (cl[i], cl[i])
            else:                                  # statement (B), the coset key*B; element b^(mk+i)
                if x == y:
                    u, v = random.Random(repr(key)).sample([c for c in range(3) if c != x], 2)
                else:
                    u, v = x, y
                res = (u, v) if i % 2 == 0 else (v, u)   # parity of m k + i is that of k + i
            state[w] = res
            return res

        def times(g, l, e):
            w, k = g
            q = 5 if l == 0 else m
            i = e
            if w and w[-1][0] == l:
                i += w[-1][1]
                w = w[:-1]
            k += i // q
            i %= q
            return (w + ((l, i),) if i else w, k)

        def colour(g):
            return get(g[0])[g[1] % 2]
        cnt = 0
        for _ in range(6000):
            g = ((), rnd.randint(-3, 3))
            for _ in range(rnd.randint(0, 8)):
                g = times(g, rnd.randrange(2), rnd.randint(-2 * m, 2 * m))
            c = colour(g)
            for e in (1, 4, 6, 9, -1, -4, -6, -9):
                cnt += 1
                assert colour(times(g, 0, e)) != c
            for j in range(-(2 * m - 1), 2 * m, 2):
                if j % m:
                    cnt += 1
                    assert colour(times(g, 1, j)) != c
        print(f"Theorem 8.4, m = {m}: the 3-colouring along the tree of cosets is proper on {cnt} tested edges")


def rigid_graph():
    """Section 6: the decorated graph over finite groups; Aut(G) must be the group itself."""
    def perm_group(gens):
        n = len(gens[0])
        one = tuple(range(n))
        el, st = {one}, [one]
        while st:
            g = st.pop()
            for s in gens:
                h = tuple(g[s[i]] for i in range(n))
                if h not in el:
                    el.add(h)
                    st.append(h)
        return sorted(el)
    cases = {"A_5": [(1, 2, 3, 4, 0), (1, 2, 0, 3, 4)], "A_4": [(1, 2, 0, 3), (0, 2, 3, 1)],
             "7:3": [tuple((x + 1) % 7 for x in range(7)), tuple(2 * x % 7 for x in range(7))],
             "Z/11": [tuple((x + 1) % 11 for x in range(11)), tuple((x + 3) % 11 for x in range(11))]}
    for name, gens in cases.items():
        el = perm_group(gens)
        mul = lambda p, q: tuple(p[q[i]] for i in range(len(p)))
        d = len(gens)
        adj = {}

        def edge(u, v):
            adj.setdefault(u, set()).add(v)
            adj.setdefault(v, set()).add(u)
        for g in el:
            for i, s in enumerate(gens, 1):
                h = mul(g, s)
                edge(g, h)
                path = [g] + [(g, i, l) for l in range(1, i + 2)] + [h]
                for u, v in zip(path, path[1:]):
                    edge(u, v)
                edge((g, i, 1), (g, i, "y"))
        old = set(el)
        assert all(len(adj[g]) == 4 * d for g in el) and all(len(adj[v]) <= 3 for v in adj if v not in old)
        # colour refinement after one old vertex is individualized: if it becomes discrete, |Aut| <= #old vertices
        col = {v: (1 if v == el[0] else 0) for v in adj}
        ncol = 2
        while True:
            sig = {v: (col[v], tuple(sorted(col[u] for u in adj[v]))) for v in adj}
            names = {s: r for r, s in enumerate(sorted(set(sig.values())))}
            col = {v: names[sig[v]] for v in adj}
            if len(names) == ncol:
                break
            ncol = len(names)
        assert ncol == len(adj), (name, ncol, len(adj))
        print(f"Section 6: decorated graph over {name} ({len(el)} elements, {len(adj)} vertices): old degree {4 * d}, "
              f"stabilizer of an old vertex trivial, so |Aut| = {len(el)}")


if __name__ == "__main__":
    thm31()
    thm82()
    thm83()
    thm84()
    rigid_graph()
    sys.exit(0)

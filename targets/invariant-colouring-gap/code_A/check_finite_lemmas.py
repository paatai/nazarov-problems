# Curated by Paata Ivanisvili
"""Exhaustive checks of the finite combinatorial lemmas in constructor_A.md (exact, no randomness).

(L1) counting lemma: l_v != r_w for 0 <= v < w <= m, K colours  =>  #{v : l_v = r_v} <= K;
(L2) crown lemma: l_v != r_w for all v != w among M indices, K colours, M > K
     =>  #{v : l_v = r_v} <= K-2;
(L3) extension rule for (l_i, r_i): all (alpha, beta) in [k]^2, k = 3, 4, 5;
(L4) Theorem 0: 4-cycle in 3 colours has a monochromatic diagonal; the a-line extension;
(L5) Theorem B: windows of the a-cosets (3 and 4 colours) and of the b-cosets (3 and 4 colours),
     and the proper 5-colouring of the finite quotient of order 10 m.
"""
import itertools


def colourings(n, adj, k):
    """all proper k-colourings of the graph on 0..n-1; adj[v] = neighbours smaller than v"""
    c = [0] * n

    def rec(v):
        if v == n:
            yield c
            return
        forb = {c[u] for u in adj[v]}
        for x in range(k):
            if x not in forb:
                c[v] = x
                yield from rec(v + 1)

    yield from rec(0)


def graph(n, edge):
    return [[u for u in range(v) if edge(u, v)] for v in range(n)]


def L1():
    for K in (1, 2, 3, 4):
        for m in range(0, 6 if K < 4 else 5):
            # vertices l_0..l_m, r_0..r_m ; order l_0, r_0, l_1, r_1, ...
            n = 2 * (m + 1)

            def edge(u, v):
                (iu, su), (iv, sv) = divmod(u, 2), divmod(v, 2)
                if su == sv:
                    return False
                l, r = (iu, iv) if su == 0 else (iv, iu)
                return l < r
            best = max((sum(c[2 * i] == c[2 * i + 1] for i in range(m + 1)) for c in colourings(n, graph(n, edge), K)), default=None)
            print(f"  L1: K={K}, m={m}: max number of coincidences = {best} (bound {K})")
            assert best is None or best <= K


def crown(M):
    return graph(2 * M, lambda u, v: u % 2 != v % 2 and u // 2 != v // 2)


def L2():
    for K in (2, 3, 4):
        for M in range(K + 1, 8 if K < 4 else 7):
            best = max(sum(c[2 * i] == c[2 * i + 1] for i in range(M)) for c in colourings(2 * M, crown(M), K))
            print(f"  L2: K={K}, M={M}: max number of coincidences = {best} (bound {K-2})")
            assert best <= K - 2


def L3():
    for k in (3, 4, 5):
        for al, be in itertools.product(range(k), repeat=2):
            if al != be:
                l = {i: al for i in range(-6, 7)}
                r = {i: be for i in range(-6, 7)}
            else:
                lam, mu = [x for x in range(k) if x != al][:2]
                l = {i: (al if i == 0 else lam) for i in range(-6, 7)}
                r = {i: (al if i == 0 else mu) for i in range(-6, 7)}
            assert (l[0], r[0]) == (al, be)
            assert all(l[i] != r[j] for i in l for j in r if i != j)
    print("  L3: extension rule verified for k = 3, 4, 5 on |i| <= 6")


def L4():
    # 1, a, a^2, a^3 : 4-cycle
    adj = graph(4, lambda u, v: v - u in (1, 3))
    assert all(c[0] == c[2] or c[1] == c[3] for c in colourings(4, adj, 3))
    # a-line extension: positions 0 and 2 prescribed
    for al, be in itertools.product(range(3), repeat=2):
        ga = min({0, 1, 2} - {al, be})
        c = {n: ga if n % 2 else (al if n % 4 == 0 else be) for n in range(-20, 21)}
        assert c[0] == al and c[2] == be
        assert all(c[n] != c[n + d] for n in range(-20, 18) for d in (1, 3))
    print("  L4: Theorem 0 finite statements verified")


def L5():
    # a-cosets: Z with +-1, +-4, +-6, +-9, window 0..9
    adj = graph(10, lambda u, v: v - u in (1, 4, 6, 9))
    for k in (3, 4, 5):
        num = 0
        lo, hi = 99, -1
        for c in colourings(10, adj, k):
            num += 1
            e = sum(c[n] == c[n + 5] for n in range(5))
            lo, hi = min(lo, e), max(hi, e)
        print(f"  L5: a-window, {k} colours: {num} colourings, number of n in 0..4 with c(n)=c(n+5): min {lo}, max {hi}")
        assert k != 3 or lo == 4
        assert k != 4 or lo == 2
        assert k != 5 or lo == 0
    for m in (5, 7, 9):
        J = [j for j in range(1, 2 * m) if j % 2 and j % m]
        adj = graph(2 * m, lambda u, v: v - u in J)
        for k in ((3, 4) if m < 9 else (3,)):
            num = 0
            hi = -1
            for c in colourings(2 * m, adj, k):
                num += 1
                hi = max(hi, sum(c[n] == c[n + m] for n in range(m)))
            print(f"  L5: b-window m={m}, {k} colours: {num} colourings, max number of n in 0..m-1 with c(n)=c(n+m): {hi}")
            assert hi == k - 2
    # 5-colouring of Q = <a,b | a^5=b^m, a^10=1, ab=ba>, pairs P_i = {2i+1, 2i+2} mod 5
    ca = {i: (2 * i + 1 + (1 if i >= 5 else 0)) % 5 for i in range(10)}
    for m in (5, 7, 9, 11, 13):
        def c(i, j):
            return ca[(i + 5 * (j % 2)) % 10]
        Sa = (1, 4, 6, 9)
        Sb = [j for j in range(1, 2 * m) if j % 2 and j % m]
        for i in range(10):
            for j in range(2 * m):
                assert c(i, j) == c(i + 5, j + m)          # well defined on the quotient
                assert all(c(i, j) != c(i + s, j) for s in Sa)
                assert all(c(i, j) != c(i, j + s) for s in Sb)
    print("  L5: proper 5-colouring of the quotient of order 10m verified for m = 5, 7, 9, 11, 13")


if __name__ == "__main__":
    L1()
    L2()
    L3()
    L4()
    L5()
    print("all finite lemmas verified")

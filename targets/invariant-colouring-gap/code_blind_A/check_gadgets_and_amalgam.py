# Curated by Paata Ivanisvili
"""Evidence only (not proof).  Claims C5 (rigidity gadget), C6 (3-colouring gadgets), C7(b).

C7(b): the 3-colouring of Gamma_m = <a, b | a^5 = b^m> is evaluated on random normal forms; the finite
windows used in the lower bound are enumerated; the 5-colouring of the quotient Z/10 is checked.
C6: the odd-cycle gadget is checked for L = 3, 5, 7.  C5: |Aut| of the gadget graph is counted when F_2 is
replaced by a small finite group (the rigidity argument is local and does not use freeness).
"""
import itertools
import random

import networkx as nx

random.seed(2024)


# ---------------------------------------------------------------- C6, Lemma 9
def c6():
    for L in (3, 5, 7):
        ok = True
        for outer in itertools.product(range(3), repeat=L):
            ext = any(all(c[i] != c[(i + 1) % L] and c[i] != outer[i] for i in range(L))
                      for c in itertools.product(range(3), repeat=L))
            ok &= ext == (len(set(outer)) > 1)
        print(f"C6: cycle gadget L={L}: extendable iff outer colours not all equal: {ok}")


# ---------------------------------------------------------------- C7(b)
# normal form: (list of syllables, e): product of coset representatives a^i (1<=i<=4), b^j (1<=j<=m-1),
# alternating, times z^e.
def nf_mul(g, letter, e, m):
    syl, z = list(g[0]), g[1]
    q = 5 if letter == "a" else m
    if syl and syl[-1][0] == letter:
        e += syl.pop()[1]
    z += e // q
    e %= q
    if e:
        syl.append((letter, e))
    return (tuple(syl), z)


def c7b(m, trials):
    cache = {}
    # pattern of a C-coset w<z> (w without z-part): ("c", x) constant x, ("alt", x, y): x at even z-power, y at odd

    def pat(w):
        if w in cache:
            return cache[w]
        if not w:
            r = ("c", 0)
        else:
            (l, e), u = w[-1], w[:-1]
            p = pat(u)
            if l == "a":
                if p[0] == "c":
                    al, be, ga = p[1], (p[1] + 1) % 3, (p[1] + 2) % 3
                    r = ("c", (al, be, al, be, ga)[e])
                else:
                    al, be = p[1], p[2]
                    ga = 3 - al - be
                    r = ("c", (None, ga, al, be, ga)[e])
            else:
                if p[0] == "c":
                    be, ga = (p[1] + 1) % 3, (p[1] + 2) % 3     # even index -> be, odd -> ga
                else:
                    be, ga = p[1], p[2]                          # index mk even iff k even (m odd)
                r = ("alt", be, ga) if e % 2 == 0 else ("alt", ga, be)
        cache[w] = r
        return r

    def f(g):
        p = pat(g[0])
        return p[1] if p[0] == "c" or g[1] % 2 == 0 else p[2]

    S = [("a", e) for e in (1, 4, 6, 9, -1, -4, -6, -9)]
    S += [("b", j) for j in range(-2 * m + 1, 2 * m) if j % 2 and j % m]
    bad = tot = 0
    for _ in range(trials):
        g = ((), random.randint(-3, 3))
        for _ in range(random.randint(0, 8)):
            g = nf_mul(g, random.choice("ab"), random.randint(-2 * m, 2 * m), m)
        for (l, e) in S:
            tot += 1
            bad += f(g) == f(nf_mul(g, l, e, m))
    print(f"C7(b): m={m}: edges tested {tot} monochromatic {bad}")
    # windows, 4 colours
    A = (1, 4, 6, 9)
    ed = [(i, j) for i in range(10) for j in range(i) if i - j in A]
    best = 5
    for c in itertools.product(range(4), repeat=10):
        if c[0] == 0 and all(c[i] != c[j] for i, j in ed):
            best = min(best, sum(c[i] == c[i + 5] for i in range(5)))
    # b-window: colour sets argument, exact maximum by DFS over the pairs (f(b^i), f(b^{i+m}))
    adj = lambda d: d % 2 == 1 and d % m != 0 and abs(d) <= 2 * m - 1

    def dfs(k, cols):
        if k == m:
            return sum(cols[i] == cols[i + m] for i in range(m))
        r = -1
        for x in range(4):
            for y in range(4):
                if all((not adj(k - i) or cols[i] != x) and (not adj(k - i - m) or cols[i + m] != x)
                       and (not adj(k + m - i) or cols[i] != y) and (not adj(k - i) or cols[i + m] != y)
                       for i in range(k)):
                    c2 = dict(cols)
                    c2[k], c2[k + m] = x, y
                    r = max(r, dfs(k + 1, c2))
        return r
    print(f"C7(b): min #constant pairs in the a-window (4 colours) = {best} (>=2); "
          f"max in the b-window = {dfs(0, {})} (<=2)")
    kap = {i: 2 * i % 5 for i in range(5)}
    kap.update({i + 5: (2 * i + 1) % 5 for i in range(5)})
    ims = {e % 10 for e in (1, 4, 6, 9, -1, -4, -6, -9)} | {5 * j % 10 for j in range(-2 * m + 1, 2 * m) if j % 2 and j % m}
    print("C7(b): image of S in Z/10:", sorted(ims), "kappa proper:",
          all(kap[q] != kap[(q + s) % 10] for q in range(10) for s in ims))


# ---------------------------------------------------------------- C5
def c5():
    """Q = S_3 = permutations of 3 points, s_1 = 3-cycle, s_2 = transposition composed ... ; count |Aut|."""
    els = list(itertools.permutations(range(3)))
    comp = lambda p, q: tuple(p[q[i]] for i in range(3))
    # three 'generators' as in the local picture (directed labels); involutions are avoided by using Z/7 below as well
    def build(els, comp, gens):
        N = len(gens)
        G = nx.Graph()
        for g in els:
            for i, s in enumerate(gens, 1):
                h = comp(g, s)
                G.add_edge(("g", g), ("g", h))
                u, v = ("u", g, i), ("v", g, i)
                G.add_edges_from([(("g", g), u), (u, v), (v, ("g", h))])
                for x, top in ((u, i), (v, N + i)):
                    for l in range(1, top + 1):
                        prev = x
                        for t in range(l):
                            G.add_edge(prev, (x, l, t))
                            prev = (x, l, t)
        return G
    def count(G, limit=10 ** 6):
        gm = nx.algorithms.isomorphism.GraphMatcher(G, G)
        return sum(1 for _ in itertools.islice(gm.isomorphisms_iter(), limit))
    z7 = list(range(7))
    G = build(z7, lambda x, y: (x + y) % 7, [1, 2])
    print("C5: Z/7, gens 1,2: |V| =", len(G), "|Aut| =", count(G))
    # non-abelian group of order 21: Z/7 x| Z/3 has too many vertices for the naive matcher with N = 3; use N = 2
    F21 = [(x, y) for x in range(7) for y in range(3)]
    c21 = lambda p, q: ((p[0] + pow(2, p[1], 7) * q[0]) % 7, (p[1] + q[1]) % 3)
    G = build(F21, c21, [(1, 0), (0, 1)])
    print("C5: group of order 21, 2 gens: |V| =", len(G), "|Aut| =", count(G))


if __name__ == "__main__":
    c6()
    c7b(7, 4000)
    c7b(9, 3000)
    c5()

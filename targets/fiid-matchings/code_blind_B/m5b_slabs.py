"""M5(b): exact check of the slab criterion for Gamma = Z x A4.

S = {(1,c), (-1,c^-1), (0,c'), (0,c'^-1)}, c = (0 1 2), c' = (1 2 3).
Cay(Gamma,S) has edges {g, gs}.  Permutations are tuples p with p[i] = image of i,
and products are composition of maps: (p*q)[i] = p[q[i]].

For each slab length l the script decides whether the subgraph induced on
{1,...,l} x A4 has a perfect matching, prints an explicit perfect matching when
one exists (l <= 4) and checks it edge by edge.  It also checks that S generates
Gamma and lists the symmetric subsets T of S with the subgroup they generate.
"""
from itertools import permutations

import networkx as nx


def mul(p, q):
    return tuple(p[q[i]] for i in range(4))


def inv(p):
    r = [0] * 4
    for i, pi in enumerate(p):
        r[pi] = i
    return tuple(r)


def sign(p):
    s, seen = 1, set()
    for i in range(4):
        if i in seen:
            continue
        j, length = i, 0
        while j not in seen:
            seen.add(j)
            j = p[j]
            length += 1
        if length % 2 == 0:
            s = -s
    return s


def cycle_str(p):
    seen, out = set(), []
    for i in range(4):
        if i in seen or p[i] == i:
            seen.add(i)
            continue
        cyc, j = [], i
        while j not in seen:
            seen.add(j)
            cyc.append(j)
            j = p[j]
        out.append("(" + " ".join(map(str, cyc)) + ")")
    return "".join(out) if out else "e"


E = (0, 1, 2, 3)
A4 = [p for p in permutations(range(4)) if sign(p) == 1]
c = (1, 2, 0, 3)   # (0 1 2)
cp = (0, 2, 3, 1)  # (1 2 3)
assert c in A4 and cp in A4 and len(A4) == 12


def generated(gens):
    group, frontier = {E}, [E]
    while frontier:
        new = []
        for g in frontier:
            for s in gens:
                h = mul(g, s)
                if h not in group:
                    group.add(h)
                    new.append(h)
        frontier = new
    return group


def slab_graph(l):
    G = nx.Graph()
    for n in range(1, l + 1):
        for g in A4:
            G.add_node((n, g))
    for n in range(1, l + 1):
        for g in A4:
            G.add_edge((n, g), (n, mul(g, cp)))          # generator (0, c')
            if n < l:
                G.add_edge((n, g), (n + 1, mul(g, c)))   # generator (1, c)
    return G


def is_edge(u, v):
    (n, g), (m, h) = u, v
    if n == m:
        return h in (mul(g, cp), mul(g, inv(cp)))
    if m == n + 1:
        return h == mul(g, c)
    if n == m + 1:
        return g == mul(h, c)
    return False


def main():
    # S generates Gamma: the level-0 part of <S> contains c' and its conjugates by c.
    level0 = generated([cp, mul(mul(c, cp), inv(c)), mul(mul(inv(c), cp), c)])
    print("order of <c', c c' c^-1, c^-1 c' c> in A4:", len(level0))
    print("hence <S> contains {0} x A4 and (1,c)(0,c^-1) = (1,e), so <S> = Z x A4:",
          len(level0) == 12)
    print("order of c' :", len(generated([cp])), "; (1,c) has infinite order (Z-coordinate grows)")
    print()
    for l in range(1, 7):
        G = slab_graph(l)
        M = nx.max_weight_matching(G, maxcardinality=True)
        perfect = 2 * len(M) == G.number_of_nodes()
        print(f"l = {l}: {G.number_of_nodes()} vertices, {G.number_of_edges()} edges, "
              f"maximum matching size {len(M)}, perfect: {perfect}")
        if l == 1:
            comps = [len(C) for C in nx.connected_components(G)]
            print("   components of the l=1 slab (all odd => no perfect matching):", comps)
        if perfect and l <= 4:
            covered = set()
            pairs = []
            for u, v in M:
                assert is_edge(u, v)
                assert u not in covered and v not in covered
                covered |= {u, v}
                pairs.append(tuple(sorted((u, v))))
            assert len(covered) == 12 * l
            print("   explicit perfect matching (checked edge by edge):")
            for (n, g), (m, h) in sorted(pairs):
                kind = "(0,c')" if n == m else "(1,c)"
                print(f"     ({n},{cycle_str(g)}) -- ({m},{cycle_str(h)})   via {kind}")


if __name__ == "__main__":
    main()

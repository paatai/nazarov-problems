# Curated by Paata Ivanisvili
"""Explicit radius s for Lemma 3 (local form of the edge-cut bound) on concrete graphs.

Lemma 3: a not in K, K connected, |K| >= 2, K meets N(a) but does not contain N(a).  Then at least d+1 edges
of the boundary of K lie inside the ball B_s(a).
If b in K and b' not in K are neighbours of a and b'' in K is a neighbour of b, then these edges separate
{a, b'} from {b, b''} inside G[B_s(a)].  So the number is at least the minimum over (b, b', b'') of the
edge-connectivity between {a, b'} and {b, b''} in the finite graph G[B_s(a)].  We print this minimum for
s = 2, 3, ...; the lemma holds with s as soon as it is >= d+1.  For the exceptional graph 3.12.12 it stays d.
"""
import itertools
import math

import networkx as nx


def cayley_z2(gens):
    gens = [g for g in gens] + [(-x, -y) for x, y in gens]

    def nb(v):
        return [(v[0] + x, v[1] + y) for x, y in gens]

    return nb, (0, 0)


def periodic(edges):
    out = {}
    for i, j, dx, dy in edges:
        out.setdefault(i, []).append((j, dx, dy))
        out.setdefault(j, []).append((i, -dx, -dy))

    def nb(v):
        x, y, i = v
        return [(x + dx, y + dy, j) for j, dx, dy in out[i]]

    return nb, (0, 0, 0)


def heisenberg(withz):
    def nb(v):
        a, b, c = v
        r = [(a + 1, b, c), (a - 1, b, c), (a, b + 1, c + a), (a, b - 1, c - a)]
        if withz:
            r += [(a, b, c + 1), (a, b, c - 1)]
        return r

    return nb, (0, 0, 0)


def ball(nb, o, r):
    dist = {o: 0}
    layer = [o]
    for i in range(r):
        new = []
        for v in layer:
            for w in nb(v):
                if w not in dist:
                    dist[w] = i + 1
                    new.append(w)
        layer = new
    return dist


def min_cut_value(nb, o, s):
    B = ball(nb, o, s)
    H = nx.DiGraph()
    for v in B:
        for w in nb(v):
            if w in B:
                H.add_edge(v, w, capacity=1)
    d = len(set(nb(o)))
    best = math.inf
    for b, b1 in itertools.permutations(set(nb(o)), 2):
        for b2 in set(nb(b)):
            if b2 in (o, b1):
                continue
            H.add_edge("src", o, capacity=math.inf)
            H.add_edge("src", b1, capacity=math.inf)
            H.add_edge(b, "snk", capacity=math.inf)
            H.add_edge(b2, "snk", capacity=math.inf)
            val = nx.maximum_flow_value(H, "src", "snk")
            H.remove_node("src")
            H.remove_node("snk")
            best = min(best, val)
    return d, best, len(B)


GRAPHS = {
    "square Z^2": cayley_z2([(1, 0), (0, 1)]),
    "triangular 3^6": cayley_z2([(1, 0), (0, 1), (1, 1)]),
    "king graph": cayley_z2([(1, 0), (0, 1), (1, 1), (1, -1)]),
    "Cay(Z^2;(1,0),(0,1),(2,2))": cayley_z2([(1, 0), (0, 1), (2, 2)]),
    "Cay(Z^2;(1,0),(0,1),(3,3))": cayley_z2([(1, 0), (0, 1), (3, 3)]),
    "kagome 3.6.3.6": periodic([(0, 1, 0, 0), (1, 2, 0, 0), (0, 2, 0, 0), (1, 0, 1, 0), (2, 0, 0, 1), (2, 1, -1, 1)]),
    "3^3.4^2": periodic([(0, 0, 1, 0), (1, 1, 1, 0), (0, 1, 0, 0), (1, 0, 0, 1), (1, 0, 1, 1)]),
    "3.12.12 (exceptional)": periodic(
        [(0, 1, 0, 0), (1, 2, 0, 0), (0, 2, 0, 0), (3, 4, 0, 0), (4, 5, 0, 0), (3, 5, 0, 0),
         (0, 3, 0, 0), (1, 4, 1, 0), (2, 5, 0, 1)]),
    "Heisenberg, generators x,y,z": heisenberg(True),
}

if __name__ == "__main__":
    for name, (nb, o) in GRAPHS.items():
        row = []
        for s in range(2, 7):
            d, val, size = min_cut_value(nb, o, s)
            row.append(f"s={s}: {val}")
            if val >= d + 1 or size > 400:
                break
        print(f"{name:32s} d={d}  min local cut  " + ", ".join(row) +
              ("   -> Lemma 3 holds with s=%d" % s if val >= d + 1 else "   -> bound d+1 not reached"))

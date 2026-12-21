"""M2: exhaustive test of a local lemma for "triangles plus lines".

Points of L = Z[zeta] are written (a, b) for a + b*w, w = exp(i pi/3).  The six unit
vectors are (1,0), (0,1), (-1,1) and their negatives.  Direction classes: class 0 = +-(1,0),
class 1 = +-(-1,1), class 2 = +-(0,-1)  (that is +-1, +-zeta, +-zeta^2).

For a finite point set R, the graph G_TL[R x C3] has vertices (mu, k), mu in R, k in Z/3,
triangle edges (mu,k)-(mu,k') and line edges (mu,k)-(mu + zeta^k, k) when both points lie in R.

Local lemma tested here: if T_L[R] is connected and |R| is even, G_TL[R x C3] has a perfect
matching.  Equivalently there is D in E(T_L[R]) with odd degree at every point and at most one
edge of each direction class at every point.

The script enumerates all fixed polyhexes (connected point sets) of each even size up to NMAX
with Redelmeier's algorithm and reports every counterexample.
"""
import sys

import networkx as nx

UNIT = [(1, 0), (0, 1), (-1, 1), (-1, 0), (0, -1), (1, -1)]
CLASS_VEC = {0: (1, 0), 1: (-1, 1), 2: (0, -1)}


def add(p, q):
    return (p[0] + q[0], p[1] + q[1])


def has_valid_D(R):
    Rset = set(R)
    G = nx.Graph()
    for mu in R:
        for k in range(3):
            G.add_node((mu, k))
        G.add_edge((mu, 0), (mu, 1))
        G.add_edge((mu, 1), (mu, 2))
        G.add_edge((mu, 0), (mu, 2))
        for k in range(3):
            nu = add(mu, CLASS_VEC[k])
            if nu in Rset:
                G.add_edge((mu, k), (nu, k))
    M = nx.max_weight_matching(G, maxcardinality=True)
    return 2 * len(M) == G.number_of_nodes()


def less(p, q):
    return (p[1], p[0]) < (q[1], q[0])


def redelmeier(nmax, callback):
    origin = (0, 0)

    def rec(poly, untried, reached, n):
        while untried:
            cell = untried.pop()
            poly.append(cell)
            callback(poly)
            if n + 1 < nmax:
                new = []
                for u in UNIT:
                    nb = add(cell, u)
                    if nb in reached or less(nb, origin):
                        continue
                    if any(add(nb, v) in poly[:-1] for v in UNIT):
                        continue
                    new.append(nb)
                for nb in new:
                    reached.add(nb)
                rec(poly, untried + new, reached, n + 1)
                for nb in new:
                    reached.discard(nb)
            poly.pop()

    rec([], [origin], {origin}, 0)


def main():
    nmax = int(sys.argv[1]) if len(sys.argv) > 1 else 8
    counts = {}
    bad = []

    def cb(poly):
        n = len(poly)
        counts[n] = counts.get(n, 0) + 1
        if n % 2 == 0 and not has_valid_D(poly):
            bad.append(list(poly))

    redelmeier(nmax, cb)
    for n in sorted(counts):
        print(f"size {n}: {counts[n]} fixed polyhexes")
    print("counterexamples to the local lemma:", len(bad))
    for R in bad[:20]:
        print("  ", sorted(R))


if __name__ == "__main__":
    main()

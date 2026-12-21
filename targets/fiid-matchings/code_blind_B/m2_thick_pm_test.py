"""M2 (exploratory): perfect matchings of T_L[R] for 'thick' R.

R is thick if T_L[R] is 2-connected and every edge of T_L[R] lies in a triangle of T_L[R].
A minimal counterexample to the local lemma must be thick (see blind_reconstruction_B.md),
so the local lemma would follow if every thick R of even size had a perfect matching of the
triangular-lattice graph T_L[R] itself.  This script tests that statement.
"""
import sys

import networkx as nx

from m2_local_lemma import UNIT, add, redelmeier


def tl_graph(R):
    Rset = set(R)
    G = nx.Graph()
    G.add_nodes_from(R)
    for p in R:
        for u in UNIT[:3]:
            q = add(p, u)
            if q in Rset:
                G.add_edge(p, q)
    return G


def is_thick(R, G):
    if len(R) < 3 or not nx.is_biconnected(G):
        return False
    Rset = set(R)
    for p, q in G.edges():
        d = (q[0] - p[0], q[1] - p[1])
        i = UNIT.index(d)
        c1 = add(p, UNIT[(i + 1) % 6])
        c2 = add(p, UNIT[(i - 1) % 6])
        if c1 not in Rset and c2 not in Rset:
            return False
    return True


def main():
    nmax = int(sys.argv[1]) if len(sys.argv) > 1 else 10
    stats = {}
    bad = []

    def cb(poly):
        n = len(poly)
        if n % 2:
            return
        G = tl_graph(poly)
        if not is_thick(poly, G):
            return
        M = nx.max_weight_matching(G, maxcardinality=True)
        ok = 2 * len(M) == n
        stats[(n, ok)] = stats.get((n, ok), 0) + 1
        if not ok:
            bad.append(sorted(poly))

    redelmeier(nmax, cb)
    for key in sorted(stats):
        print(key, stats[key])
    print("thick even sets without a perfect matching of T_L[R]:", len(bad))
    for R in bad[:20]:
        print("  ", R)


if __name__ == "__main__":
    main()

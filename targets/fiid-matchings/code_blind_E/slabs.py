"""Exact slab computations for Gamma = Z x|_phi Delta (blind reconstruction E). Evidence only.

slab(l) = subgraph of Cay(Gamma,S) induced on pi^{-1}([1,l]); perfect matchings by Edmonds' blossom
algorithm (networkx, exact); every positive answer is returned with an explicit matching that is re-checked.
"""
import networkx as nx


def slab_graph(G, S, lo, hi):
    D = G.D
    H = nx.Graph()
    for n in range(lo, hi + 1):
        for i in range(D.n):
            H.add_node((n, i))
    for n in range(lo, hi + 1):
        for i in range(D.n):
            for s in S:
                y = G.mul((n, i), s)
                if lo <= y[0] <= hi and y != (n, i):
                    H.add_edge((n, i), y)
    return H


def perfect_matching(H):
    M = nx.max_weight_matching(H, maxcardinality=True)
    if 2 * len(M) != H.number_of_nodes():
        return None
    seen = set()
    for a, b in M:  # certificate check
        assert H.has_edge(a, b) and a not in seen and b not in seen
        seen.add(a)
        seen.add(b)
    assert len(seen) == H.number_of_nodes()
    return M


def P_set(G, S, lmax):
    return [l for l in range(1, lmax + 1) if perfect_matching(slab_graph(G, S, 1, l)) is not None]


def is_bipartite_cayley(G, S):
    """Exact: Cay(Gamma,S) is bipartite iff the finite quotient by <z^{2K}> (z=(r,e) central) is bipartite."""
    R = max(abs(s[0]) for s in S)
    K = 1
    while K * G.r <= 2 * R + 1:
        K += 1
    N = 2 * K * G.r  # quotient by <(N, e)>, central
    D = G.D
    color = {}
    start = (0, D.e)
    color[start] = 0
    stack = [start]
    while stack:
        x = stack.pop()
        for s in S:
            y = G.mul(x, s)
            y = (y[0] % N, y[1])
            if y not in color:
                color[y] = 1 - color[x]
                stack.append(y)
            elif color[y] == color[x]:
                return False
    return True


def symmetric_closure(G, gens):
    S = set()
    for g in gens:
        S.add(g)
        S.add(G.inv(g))
    return sorted(S)

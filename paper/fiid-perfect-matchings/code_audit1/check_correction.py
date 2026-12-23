# Curated by Paata Ivanisvili
# Propositions 4.1 and 6.1 on tori: the function z is built exactly as in the proofs, and
# (i), (ii), (iii) are tested. (ii) is tested over ALL odd sets A (all pairs (A,I) for k>=2)
# by the Padberg-Rao reduction to a minimum odd cut in a Gomory-Hu cut tree.
# For k>=2 every edge e=(u,v) is split by a middle point m_e with the capacities
# 1-z(e) on {u,m_e} and z(e) on {m_e,v}; the odd cuts then correspond to the pairs (A,I)
# with k|A|+|I| odd, and the capacity is Psi_{A,I}(z) (or at least 1).
# R is much smaller than in (4.3), but so large that z is positive (and 1-z for k>=2).
# The last lines show what happens if R is too small.
import random, sys
from collections import deque
import numpy as np
import networkx as nx
from scipy.sparse import csr_matrix
from scipy.sparse.csgraph import maximum_flow, breadth_first_order

random.seed(7)
SCALE = 10**7


def kagome(n):
    # d=4, not bipartite, one-ended, |dA|>=d+1 for |A|>=2
    G = nx.Graph()
    for i in range(n):
        for j in range(n):
            a, b, c = (i, j, 0), (i, j, 1), (i, j, 2)
            G.add_edges_from([(a, b), (b, c), (a, c)])
            G.add_edge(b, ((i + 1) % n, j, 0)); G.add_edge(c, (i, (j + 1) % n, 0))
            G.add_edge(c, ((i - 1) % n, (j + 1) % n, 1))
    return G


def triang(n):
    G = nx.Graph()
    for i in range(n):
        for j in range(n):
            for u, v in ((1, 0), (0, 1), (1, 1)):
                G.add_edge((i, j), ((i + u) % n, (j + v) % n))
    return G


def dist_to(G, U):
    D = {u: 0 for u in U}; q = deque(U)
    while q:
        x = q.popleft()
        for y in G[x]:
            if y not in D: D[y] = D[x] + 1; q.append(y)
    return D


def odd_cycle(G, x):
    par = {(x, 0): None}; q = deque([(x, 0)])
    while q:
        s = q.popleft()
        for y in G[s[0]]:
            t = (y, 1 - s[1])
            if t not in par:
                par[t] = s; q.append(t)
                if t == (x, 1):
                    w = [t]
                    while par[w[-1]] is not None: w.append(par[w[-1]])
                    return [p[0] for p in w]


def key(a, b): return (a, b) if a <= b else (b, a)


def build_z(G, F, k, delta, R):
    d = G.degree(next(iter(G)))
    degF = {x: 0 for x in G}
    for a, b in F: degF[a] += 1; degF[b] += 1
    U = [x for x in G if degF[x] < k]
    D = dist_to(G, U)
    z = {}
    for a, b in G.edges():
        e = key(a, b)
        t = max(delta, 1 - min(D[a], D[b]) / R)
        z[e] = (1 - t) * (e in F) + t * k / d
    eta = {x: k - sum(z[key(x, y)] for y in G[x]) for x in G}
    assert all(abs(eta[x]) < 1e-12 for x in U)
    assert max(abs(v) for v in eta.values()) <= (1 if k == 1 else d) / R + 1e-12
    for x in G:
        if abs(eta[x]) > 1e-15:
            c = odd_cycle(G, x)
            for i in range(len(c) - 1):
                z[key(c[i], c[i + 1])] += eta[x] * 0.5 * (-1) ** i
    return z, U, D


def min_odd_cut(edges, lab):
    # edges: list (u,v,capacity); lab: parity labels. Gusfield's version of the cut tree.
    names = list(lab); idx = {x: i for i, x in enumerate(names)}; n = len(names)
    r, c, w = [], [], []
    for u, v, cap in edges:
        q = int(round(cap * SCALE)); i, j = idx[u], idx[v]
        r += [i, j]; c += [j, i]; w += [q, q]
    C = csr_matrix((np.array(w, dtype=np.int32), (r, c)), shape=(n, n)); C.sort_indices()
    p = np.zeros(n, int); fl = np.zeros(n)
    for s in range(1, n):
        t = p[s]
        f = maximum_flow(C, s, t)
        res = C - f.flow; res.data = np.maximum(res.data, 0); res.eliminate_zeros()
        X = np.zeros(n, bool); X[breadth_first_order(res, s, return_predecessors=False)] = True
        assert not X[t]
        fl[s] = f.flow_value
        for i in range(n):
            if i != s and X[i] and p[i] == t: p[i] = s
        if X[p[t]]:
            p[s] = p[t]; p[t] = s; fl[s] = fl[t]; fl[t] = f.flow_value
    T = nx.Graph(); T.add_nodes_from(range(n))
    for i in range(1, n): T.add_edge(i, int(p[i]), weight=fl[i] / SCALE)
    # parities of the subtrees
    order = list(nx.dfs_postorder_nodes(T, 0)); par = dict(nx.dfs_predecessors(T, 0))
    S = {i: lab[names[i]] % 2 for i in range(n)}; best = float('inf')
    for i in order:
        if i == 0: continue
        if S[i] % 2: best = min(best, T[i][par[i]]['weight'])
        S[par[i]] += S[i]
    return best


def k_matching(G, k, defects):
    F, H = set(), nx.Graph(G)
    for _ in range(k):
        W = nx.Graph(H)
        for a, b in W.edges(): W[a][b]['weight'] = random.randint(1, 5)
        M = {key(a, b) for a, b in nx.max_weight_matching(W, maxcardinality=True)}
        F |= M; H.remove_edges_from(M)
    for e in random.sample(sorted(F), defects): F.discard(e)
    return F


def run(name, G, k, delta, R, defects):
    d = G.degree(next(iter(G)))
    F = k_matching(G, k, defects)
    z, U, D = build_z(G, F, k, delta, R)
    s = max(abs(sum(z[key(x, y)] for y in G[x]) - k) for x in G)
    far = [x for x in G if D[x] > R]
    dev = max([sum(abs(z[key(x, y)] - (key(x, y) in F)) for y in G[x]) for x in far], default=float('nan'))
    if k == 1:
        cut = min_odd_cut([(a, b, max(v, 0)) for (a, b), v in z.items()], {x: 1 for x in G})
    else:
        lab = {x: k for x in G}; E = []
        for (a, b), v in z.items():
            v = min(max(v, 0), 1); m = ('m', a, b)
            E += [(a, m, 1 - v), (m, b, v)]; lab[m] = 1; lab[a] += 1
        cut = min_odd_cut(E, lab)
    print(f"{name:7s} |V|={len(G):4d} d={d} k={k} delta={delta} R={R:2d} unmatched={len(U):2d} | (i) error {s:.0e} | "
          f"z in [{min(z.values()):.4f},{max(z.values()):.4f}] | (ii) min over odd sets {cut:.5f} | "
          f"(iii) {len(far)} far points, max {dev:.3f} <= {2*k*delta + delta/2:.2f}")
    sys.stdout.flush()
    return cut, min(z.values()), max(z.values())


if __name__ == '__main__':
    good = True
    for name, G, k, delta, R, de in (
            ('kagome', kagome(16), 1, 0.4, 16, 1), ('kagome', kagome(16), 1, 0.4, 16, 3),
            ('triang', triang(24), 1, 0.4, 16, 1), ('triang', triang(24), 1, 0.4, 16, 3),
            ('kagome', kagome(14), 2, 0.4, 16, 1), ('kagome', kagome(14), 2, 0.4, 16, 3),
            ('triang', triang(18), 2, 0.4, 12, 1), ('triang', triang(18), 3, 0.4, 12, 2)):
        c, lo, hi = run(name, G, k, delta, R, de)
        good &= c > 1 - 1e-4 and lo > 0 and (k == 1 or hi < 1)
    print("all minima over odd sets are at least 1 (up to rounding of the capacities):", good)
    print("R too small (the hypothesis on R is needed):")
    run('kagome', kagome(10), 1, 0.2, 6, 1)

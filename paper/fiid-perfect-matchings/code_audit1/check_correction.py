# Curated by Paata Ivanisvili
# Propositions 4.1 and 6.1 on large tori: the function z is built exactly as in the
# proofs and (i), (ii), (iii) are tested. (ii) is tested over ALL odd sets by the
# Padberg-Rao reduction to a minimum odd cut (Gomory-Hu tree).
# For k>=2 every edge e=(u,v) is split by a middle point m_e with the capacities
# 1-z(e) on {u,m_e} and z(e) on {m_e,v}; odd cuts then correspond to the pairs (A,I)
# with k|A|+|I| odd, and their capacity is Psi_{A,I}(z) (or at least 1).
# The radius R is much smaller than in the paper; this tests the construction, not the constants.
import random, sys
from collections import deque
import networkx as nx

random.seed(7)


def kagome(n):
    # d=4, not bipartite, one-ended lattice; |dA|>=d+1 for |A|>=2
    G = nx.Graph()
    for i in range(n):
        for j in range(n):
            a, b, c = (i, j, 0), (i, j, 1), (i, j, 2)
            G.add_edges_from([(a, b), (b, c), (a, c)])
            G.add_edge(b, ((i + 1) % n, j, 0)); G.add_edge(c, (i, (j + 1) % n, 0))
            G.add_edge(c, ((i - 1) % n, (j + 1) % n, 1))
    return G


def snub(n):
    # square lattice with one diagonal (triangular lattice), d=6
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
    # a shortest odd cycle through x: the shortest closed walk of odd length from x is a cycle here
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
    D = dist_to(G, U) if U else {x: 10**9 for x in G}
    z, t = {}, {}
    for a, b in G.edges():
        e = key(a, b)
        t[e] = max(delta, 1 - min(D[a], D[b]) / R)
        z[e] = (1 - t[e]) * (e in F) + t[e] * k / d
    eta = {x: k - sum(z[key(x, y)] for y in G[x]) for x in G}
    assert all(abs(eta[x]) < 1e-12 for x in U)
    assert max(abs(v) for v in eta.values()) <= (1 if k == 1 else d) / R + 1e-12
    for x in G:
        if abs(eta[x]) > 0:
            c = odd_cycle(G, x)
            for i in range(len(c) - 1):
                z[key(c[i], c[i + 1])] += eta[x] * 0.5 * (-1) ** i
    return z, U, D


def min_odd_cut_matching(G, z):
    H = nx.Graph()
    for (a, b), v in z.items(): H.add_edge(a, b, capacity=v)
    T = nx.gomory_hu_tree(H, flow_func=nx.algorithms.flow.preflow_push)
    best = 9.0
    for a, b, w in list(T.edges(data='weight')):
        T.remove_edge(a, b)
        s = len(nx.node_connected_component(T, a))
        if s % 2: best = min(best, w)
        T.add_edge(a, b, weight=w)
    return best


def min_odd_cut_k(G, z, k):
    H = nx.Graph(); lab = {x: k for x in G}
    for (a, b), v in z.items():
        m = ('m', a, b)
        H.add_edge(a, m, capacity=1 - v); H.add_edge(m, b, capacity=v)
        lab[m] = 1; lab[a] += 1
    T = nx.gomory_hu_tree(H, flow_func=nx.algorithms.flow.preflow_push)
    best = 9.0
    for a, b, w in list(T.edges(data='weight')):
        T.remove_edge(a, b)
        s = sum(lab[x] for x in nx.node_connected_component(T, a))
        if s % 2: best = min(best, w)
        T.add_edge(a, b, weight=w)
    return best


def random_k_matching(G, k, defects):
    # maximal degree-constrained set by random greedy, then improvement by a maximum matching for k=1
    if k == 1:
        for a, b in G.edges(): G[a][b]['w'] = random.random()
        M = {key(a, b) for a, b in nx.max_weight_matching(G, maxcardinality=True, weight='w')}
        for e in random.sample(sorted(M), defects): M.discard(e)
        return M
    F, used = set(), nx.Graph(G)
    for _ in range(k):
        for a, b in used.edges(): used[a][b]['w'] = random.random()
        M = {key(a, b) for a, b in nx.max_weight_matching(used, maxcardinality=True, weight='w')}
        F |= M; used.remove_edges_from(M)
    for e in random.sample(sorted(F), defects): F.discard(e)
    return F


def run(name, G, k, delta, R, defects):
    d = G.degree(next(iter(G)))
    F = random_k_matching(G, k, defects)
    z, U, D = build_z(G, F, k, delta, R)
    s = max(abs(sum(z[key(x, y)] for y in G[x]) - k) for x in G)
    far = [x for x in G if D[x] > R]
    dev = max([sum(abs(z[key(x, y)] - (key(x, y) in F)) for y in G[x]) for x in far], default=float('nan'))
    cut = min_odd_cut_matching(G, z) if k == 1 else min_odd_cut_k(G, z, k)
    print(f"{name:8s} n={len(G):4d} d={d} k={k} delta={delta} R={R:2d} unmatched={len(U):2d}  "
          f"(i) max|z(E_x)-k|={s:.1e}  range of z=[{min(z.values()):.4f},{max(z.values()):.4f}]  "
          f"(ii) min over odd sets={cut:.6f}  (iii) far points={len(far)}, max dev={dev:.3f} (bound {4*k*delta:.2f})")
    sys.stdout.flush()
    return cut


ok = True
for G, name in ((kagome(10), 'kagome'), (snub(16), 'triang')):
    for defects in (1, 2, 4):
        ok &= run(name, G, 1, 0.2, 6, defects) > 1 - 1e-7
for G, name, ks in ((kagome(8), 'kagome', (2,)), (snub(10), 'triang', (2, 3))):
    for k in ks:
        for defects in (1, 3):
            ok &= run(name, G, k, 0.1, 5, defects) > 1 - 1e-7
print("all minima over odd sets are at least 1:", ok)

# Curated by Paata Ivanisvili
"""
Checks made for the hostile audit A (illustrations, not part of any proof).  Written from the statements, without using code_A.

Part 1 (Proposition 3, exact integer arithmetic).  On finite vertex-transitive quotients of one-ended graphs: take a matching M with
a few unmatched points, delta = 1/2, an integer R, and build
      t = max(delta, 1 - dist(.,U)/R),   z = (1-t) 1_M + t/d + sum_x eta(x) h_x .
All values lie in (1/(4 R d)) Z, so 4Rd*z is integral and the vertex sums and the minimum odd cut are computed exactly
(Padberg-Rao, with a cut tree; the value of every odd cut of the tree is recomputed directly).
Part 2 (Propositions 4 and 5, end to end).  If all odd cuts of z are >= 1, then z is an average of perfect matchings N, and the average of
|M symmetric-difference N| is sum_e |z(e)-1_M(e)|.  So the smallest |M ^ N| must be at most this sum.  It is computed by a blossom
algorithm.
Part 3 (two-ended groups, |Delta| even).  Slabs of l levels of Z x| Delta (and, when the levels are monochromatic, slabs with half levels
at both ends) must have perfect matchings for all large l.
"""
import random, sys, time
from collections import deque
from itertools import permutations
import networkx as nx


def cayley(elems, mul, gens):
    idx = {g: i for i, g in enumerate(elems)}
    E = set()
    for g in elems:
        for s in gens:
            h = mul(g, s)
            assert h != g
            E.add(tuple(sorted((idx[g], idx[h]))))
    return len(elems), sorted(E)


def bs12(k, m):
    assert pow(2, k, m) == 1
    el = [(x, n) for x in range(m) for n in range(k)]
    mul = lambda g, h: ((g[0] + pow(2, g[1], m) * h[0]) % m, (g[1] + h[1]) % k)
    return cayley(el, mul, [(1, 0), (m - 1, 0), (0, 1), (0, k - 1)])


def triangular(a, b):
    el = [(x, y) for x in range(a) for y in range(b)]
    mul = lambda g, h: ((g[0] + h[0]) % a, (g[1] + h[1]) % b)
    return cayley(el, mul, [(1, 0), (a - 1, 0), (0, 1), (0, b - 1), (1, 1), (a - 1, b - 1)])


def heisenberg(n):
    el = [(a, b, c) for a in range(n) for b in range(n) for c in range(n)]
    mul = lambda g, h: ((g[0] + h[0]) % n, (g[1] + h[1]) % n, (g[2] + h[2] + g[0] * h[1]) % n)
    inv = {g: next(h for h in el if mul(g, h) == (0, 0, 0)) for g in [(1, 0, 0), (0, 1, 0), (1, 1, 0)]}
    return cayley(el, mul, list(inv) + list(inv.values()))


def cyc(n):
    return cayley(list(range(n)), lambda g, h: (g + h) % n, [1, 2, n - 1, n - 2])


def odd_cycle(adj, x):
    """shortest odd closed walk through x (breadth-first search in the double cover)"""
    par = {(x, 0): None}
    q = deque([(x, 0)])
    while (x, 1) not in par:
        v, p = q.popleft()
        for w in adj[v]:
            if (w, 1 - p) not in par:
                par[(w, 1 - p)] = (v, p)
                q.append((w, 1 - p))
    s, walk = (x, 1), []
    while s is not None:
        walk.append(s[0])
        s = par[s]
    return walk


def part12(name, n, E, nU, R, seed):
    rnd = random.Random(seed)
    adj = [[] for _ in range(n)]
    for u, v in E:
        adj[u].append(v)
        adj[v].append(u)
    d = len(adj[0])
    assert n % 2 == 0 and all(len(a) == d for a in adj)

    def bfs(src):
        D = [None] * n
        q = deque(src)
        for s in src:
            D[s] = 0
        while q:
            v = q.popleft()
            for w in adj[v]:
                if D[w] is None:
                    D[w] = D[v] + 1
                    q.append(w)
        return D
    U = [0]
    while len(U) < nU:
        D = bfs(U)
        m = max(D)
        U.append(rnd.choice([v for v in range(n) if D[v] == m]))
    perm = list(range(n))
    rnd.shuffle(perm)
    back = {p: i for i, p in enumerate(perm)}
    H = nx.Graph()
    ed = [e for e in E if e[0] not in U and e[1] not in U]
    rnd.shuffle(ed)
    H.add_edges_from((perm[u], perm[v]) for u, v in ed)
    M = {tuple(sorted((back[a], back[b]))) for a, b in nx.max_weight_matching(H, maxcardinality=True)}
    assert 2 * len(M) == n - nU
    D = bfs(U)
    q = 4 * R * d                                    # common denominator; Z = q*z, T = 2R*t
    T = {e: max(R, 2 * R - 2 * min(D[e[0]], D[e[1]])) for e in E}
    Z = {e: 2 * d * (2 * R - T[e]) * (e in M) + 2 * T[e] for e in E}
    eta = [q] * n
    for (u, v), c in Z.items():
        eta[u] -= c
        eta[v] -= c
    assert all(eta[u] == 0 for u in U) and max(map(abs, eta)) <= q // R
    for x in range(n):
        if eta[x]:
            assert eta[x] % 2 == 0
            w = odd_cycle(adj, x)
            for i in range(len(w) - 1):
                Z[tuple(sorted((w[i], w[i + 1])))] += (-1) ** i * (eta[x] // 2)
    s = [0] * n
    for (u, v), c in Z.items():
        s[u] += c
        s[v] += c
    assert all(x == q for x in s)
    mz = min(Z.values())
    if mz < 0:
        print(f"{name}: n={n} d={d} |U|={nU} R={R}: min z < 0, R too small")
        return
    G = nx.Graph()
    G.add_nodes_from(range(n))
    for (u, v), c in Z.items():
        if c:
            G.add_edge(u, v, capacity=c)
    tree = nx.gomory_hu_tree(G)
    best = None
    for a, b, dat in list(tree.edges(data=True)):
        tree.remove_edge(a, b)
        side = nx.node_connected_component(tree, a)
        tree.add_edge(a, b, **dat)
        if len(side) % 2 == 1:
            val = sum(c for (u, v), c in Z.items() if (u in side) != (v in side))
            assert val == dat["weight"]
            if best is None or val < best[0]:
                best = (val, min(len(side), n - len(side)))
    G2 = nx.Graph()
    for e in E:
        G2.add_edge(*e, weight=int(e in M))
    N = {tuple(sorted(e)) for e in nx.max_weight_matching(G2, maxcardinality=True)}
    assert 2 * len(N) == n
    change = len(N ^ M)
    l1 = sum(abs(c - q * (e in M)) for e, c in Z.items())
    print(f"{name}: n={n} d={d} |U|={nU} separation={min(bfs([u])[v] for u in U for v in U if u != v)} R={R} "
          f"min z={mz}/{q}  min odd cut={best[0]}/{q} (side {best[1]})  smallest change |M^N|={change}  sum|z-1_M|={l1 / q:.2f}  "
          f"{'consistent' if best[0] < q or change * q <= l1 else 'CONTRADICTION'}", flush=True)


# ---------------------------------------------------------------- Part 3
def compose(p, r):
    return tuple(p[i] for i in r)


def perm_group(gens):
    e = tuple(range(len(gens[0])))
    G, q = {e}, deque([e])
    while q:
        g = q.popleft()
        for s in gens:
            h = compose(g, s)
            if h not in G:
                G.add(h)
                q.append(h)
    return sorted(G)


def pinv(p):
    r = [0] * len(p)
    for i, x in enumerate(p):
        r[x] = i
    return tuple(r)


GROUPS = {
    "C2": [(1, 0)], "C4": [(1, 2, 3, 0)], "C2xC2": [(1, 0, 3, 2), (2, 3, 0, 1)], "C6": [(1, 2, 0, 4, 3)],
    "S3": [(1, 0, 2), (1, 2, 0)], "D4": [(1, 2, 3, 0), (0, 3, 2, 1)], "A4": [(1, 2, 0, 3), (0, 2, 3, 1)],
}


def part3(trials, seed, maxv):
    rnd = random.Random(seed)
    stat = {"nonbip": 0, "bip_balanced": 0, "bip_monochromatic": 0}
    worst = {k: 0 for k in stat}
    fails = 0
    for _ in range(trials):
        name = rnd.choice(sorted(GROUPS))
        F = perm_group(GROUPS[name])
        c = rnd.choice(F)                        # the generator t of Z acts on Delta by conjugation with c
        cp = [tuple(range(len(c)))]
        for _k in range(60):
            cp.append(compose(cp[-1], c))
        act = lambda n, f: compose(compose(cp[n % 12], f), pinv(cp[n % 12]))
        mul = lambda g, h: (g[0] + h[0], compose(g[1], act(g[0], h[1])))
        inv = lambda g: (-g[0], act(-g[0], pinv(g[1])))
        S = set()
        for _k in range(rnd.choice([2, 2, 3])):
            s = (rnd.choice([0, 1, 1, 2, 3]), rnd.choice(F))
            if s != (0, cp[0]):
                S |= {s, inv(s)}
        # does S generate?  look for all of levels 0 and 1 inside a bounded window
        W = 12
        seen, q = {(0, cp[0])}, deque([(0, cp[0])])
        while q:
            g = q.popleft()
            for s in S:
                h = mul(g, s)
                if abs(h[0]) <= W and h not in seen:
                    seen.add(h)
                    q.append(h)
        if any((n, f) not in seen for n in (0, 1) for f in F):
            continue
        col, bip, q = {(0, cp[0]): 0}, True, deque([(0, cp[0])])
        while q and bip:
            g = q.popleft()
            for s in S:
                h = mul(g, s)
                if abs(h[0]) > W:
                    continue
                if h not in col:
                    col[h] = 1 - col[g]
                    q.append(h)
                elif col[h] == col[g]:
                    bip = False
                    break
        kind = "nonbip" if not bip else ("bip_balanced" if any(col[(0, f)] for f in F) else "bip_monochromatic")
        stat[kind] += 1
        lmax = maxv // len(F)
        last_bad = 0
        for l in range(1, lmax + 1):
            V = [(n, f) for n in range(1, l + 1) for f in F]
            if kind == "bip_monochromatic":      # half levels at both ends: levels 0 and l+1
                a, b = list(F), list(F)
                rnd.shuffle(a)
                rnd.shuffle(b)
                V += [(0, f) for f in a[: len(F) // 2]] + [(l + 1, f) for f in b[: len(F) // 2]]
            Vs = set(V)
            G = nx.Graph()
            G.add_nodes_from(V)
            for g in V:
                for s in S:
                    h = mul(g, s)
                    if h in Vs:
                        G.add_edge(g, h)
            if 2 * len(nx.max_weight_matching(G, maxcardinality=True)) != len(V):
                last_bad = l
        worst[kind] = max(worst[kind], last_bad)
        if last_bad == lmax:
            fails += 1
            print("  no perfect matching at the largest length tested:", name, c, sorted(S), kind, lmax)
    print(f"Part 3: examples {stat}; largest length without a perfect matching {worst}; still failing at the end: {fails}")


if __name__ == "__main__":
    t0 = time.time()
    part12("triangular torus 12x14", *triangular(12, 14), 2, 7, 1)
    part12("triangular torus 14x14", *triangular(14, 14), 4, 6, 2)
    part12("BS(1,2) quotient, k=6, m=21", *bs12(6, 21), 2, 4, 3)
    part12("BS(1,2) quotient, k=6, m=63", *bs12(6, 63), 2, 5, 4)
    part12("Heisenberg group mod 6", *heisenberg(6), 2, 8, 5)
    part12("CONTROL (two ends): cycle 80, generators 1, 2", *cyc(80), 2, 12, 6)
    print(f"[{time.time() - t0:.0f} s]", flush=True)
    part3(int(sys.argv[1]) if len(sys.argv) > 1 else 60, 7, 96)
    print(f"[{time.time() - t0:.0f} s]")

# Curated by Paata Ivanisvili
"""
Numerical sanity check (NOT part of the proof) of the fractional correction (Proposition 4).

For a finite d-regular vertex-transitive graph H of even order and a matching M of H with unmatched set U we build
    t(e)  = max(delta, 1 - dist(e,U)/R),
    z0(e) = (1-t(e)) 1_M(e) + t(e)/d,
    z     = z0 + sum_x eta(x) h_x,   eta(x) = 1 - sum_{e at x} z0(e),
h_x = alternating +-1/2 along a shortest odd cycle through x, and we compute
  * max |eta| (claim: <= 1/R and = 0 on U),
  * max_x |sum_{e at x} z(e) - 1| (claim: 0),
  * min z (claim: > 0 when R is large compared with 1/delta),
  * the minimum of z(boundary S) over all odd S with |S| >= 3 (claim: >= 1 when R is large).
The minimum odd cut is found with a Gomory-Hu cut tree (Padberg-Rao: some edge of a cut tree of (H,z) induces a
minimum odd cut); "cut_tree_deviation" is the largest difference between the label of a tree edge and the value of the cut
that the tree edge induces, so 0 means that the tree returned by the library is a genuine cut tree.  Vertex cuts have value exactly 1, so the minimum over odd sets with |S|>=3 and |V-S|>=3 is reported by
looking at all tree edges with an odd side; the overall minimum must be >= 1 - 1e-9.

Graphs: BS(1,2)-quotients Z_m x| Z_k (2^k = 1 mod m), generators a^{+-1}, t^{+-1}; triangular lattice tori; the
lamplighter quotient (Z_2 wr Z_k) with generators {t, ta}^{+-1} plus {t^2}^{+-1} (non-bipartite, degree 6);
controls: long thin cylinders of Z with generators +-1, +-2 (two-ended: the odd-set condition fails).
"""
import sys, random, math, itertools, collections
import numpy as np
import igraph as ig


def cayley(elems, mul, gens):
    idx = {g: i for i, g in enumerate(elems)}
    E = set()
    for g in elems:
        for s in gens:
            h = mul(g, s)
            if h != g:
                E.add((min(idx[g], idx[h]), max(idx[g], idx[h])))
    return len(elems), sorted(E)


def bs12(k, m):
    # elements (x, n), product (x,n)(y,l) = (x + 2^n y, n + l)
    assert pow(2, k, m) == 1 % m
    el = [(x, n) for x in range(m) for n in range(k)]
    mul = lambda g, h: ((g[0] + pow(2, g[1], m) * h[0]) % m, (g[1] + h[1]) % k)
    return cayley(el, mul, [(1, 0), (m - 1, 0), (0, 1), (0, k - 1)])


def triangular(n, m):
    el = [(x, y) for x in range(n) for y in range(m)]
    mul = lambda g, h: ((g[0] + h[0]) % n, (g[1] + h[1]) % m)
    return cayley(el, mul, [(1, 0), (n - 1, 0), (0, 1), (0, m - 1), (1, m - 1), (n - 1, 1)])


def lamplighter(k):
    el = [(f, n) for f in range(2 ** k) for n in range(k)]

    def rot(f, n):
        n %= k
        return ((f << n) | (f >> (k - n))) & (2 ** k - 1) if n else f
    mul = lambda g, h: (g[0] ^ rot(h[0], g[1]), (g[1] + h[1]) % k)

    def inv(g):
        for h in el:
            if mul(g, h) == (0, 0):
                return h
    t = (0, 1); a = (1, 0); ta = mul(t, a); t2 = mul(t, t)
    gens = [t, ta, t2]
    gens = gens + [inv(g) for g in gens]
    return cayley(el, mul, gens)


def zline(n):
    el = list(range(n))
    return cayley(el, lambda g, h: (g + h) % n, [1, n - 1, 2, n - 2])


def odd_cycle(adj, x):
    """shortest odd closed walk from x, by BFS in the bipartite double cover."""
    par = {(x, 0): None}
    dq = collections.deque([(x, 0)])
    while dq:
        v, p = dq.popleft()
        if (v, p) == (x, 1):
            break
        for w in adj[v]:
            if (w, 1 - p) not in par:
                par[(w, 1 - p)] = (v, p); dq.append((w, 1 - p))
    path = []
    s = (x, 1)
    while s is not None:
        path.append(s[0]); s = par[s]
    return path[::-1]


def run(name, n, E, nmono, delta, R, seed=0, verbose=True):
    rnd = random.Random(seed)
    adj = [[] for _ in range(n)]
    for u, v in E:
        adj[u].append(v); adj[v].append(u)
    d = len(adj[0])
    assert all(len(a) == d for a in adj) and n % 2 == 0
    # nmono unmatched points, pairwise far apart, and a random-looking perfect matching M of the remaining graph
    import networkx as nx
    g = ig.Graph(n=n, edges=E)
    order = list(E); rnd.shuffle(order)
    U = [rnd.randrange(n)]
    while len(U) < nmono:          # farthest-point choice
        ds = np.array(g.distances(source=U)).min(axis=0)
        far = np.flatnonzero(ds == ds.max())
        U.append(int(rnd.choice(list(far))))
    sep = min(g.distances(source=[u], target=[v])[0][0] for u in U for v in U if u != v)
    perm = list(range(n)); rnd.shuffle(perm)
    inv = [0] * n
    for i, p in enumerate(perm):
        inv[p] = i
    Us = set(U)
    H = nx.Graph(); H.add_nodes_from(perm[v] for v in range(n) if v not in Us)
    H.add_edges_from((perm[u], perm[v]) for u, v in order if u not in Us and v not in Us)
    MM = nx.max_weight_matching(H, maxcardinality=True)
    M = set(tuple(sorted((inv[u], inv[v]))) for u, v in MM)
    assert 2 * len(M) == n - nmono, "G - U has no perfect matching"
    dist = [-1] * n
    dq = collections.deque(U)
    for u in U:
        dist[u] = 0
    while dq:
        v = dq.popleft()
        for w in adj[v]:
            if dist[w] < 0:
                dist[w] = dist[v] + 1; dq.append(w)
    t = {}; z = {}
    for e in E:
        de = min(dist[e[0]], dist[e[1]]) if U else math.inf
        t[e] = max(delta, 1 - de / R)
        z[e] = (1 - t[e]) * (e in M) + t[e] / d
    eta = [1.0] * n
    for e in E:
        eta[e[0]] -= z[e]; eta[e[1]] -= z[e]
    maxeta = max(abs(x) for x in eta); etaU = max([abs(eta[u]) for u in U] + [0])
    for x in range(n):
        if abs(eta[x]) > 1e-15:
            w = odd_cycle(adj, x)
            assert w[0] == w[-1] == x and len(w) % 2 == 0
            for i in range(len(w) - 1):
                e = (min(w[i], w[i + 1]), max(w[i], w[i + 1]))
                z[e] += eta[x] * 0.5 * (-1) ** i
    s = [0.0] * n
    for e in E:
        s[e[0]] += z[e]; s[e[1]] += z[e]
    err = max(abs(x - 1) for x in s)
    minz = min(z.values())
    res = dict(name=name, n=n, d=d, mono=len(U), separation=sep, delta=delta, R=R, oddgirth=len(odd_cycle(adj, 0)) - 1,
               max_eta=maxeta, one_over_R=1 / R, eta_on_U=etaU, vertex_sum_error=err, min_z=minz)
    if minz >= 0:
        cap = [z[e] for e in E]
        T = g.gomory_hu_tree(capacity=cap)
        # sides of tree edges
        tn = T.vcount()
        tadj = [[] for _ in range(tn)]
        for ed in T.es:
            tadj[ed.source].append((ed.target, ed["flow"])); tadj[ed.target].append((ed.source, ed["flow"]))
        size = [1] * tn; parent = [None] * tn; pf = [None] * tn; seen = [False] * tn
        st = [0]; seen[0] = True; order2 = []
        while st:
            v = st.pop(); order2.append(v)
            for w, f in tadj[v]:
                if not seen[w]:
                    seen[w] = True; parent[w] = v; pf[w] = f; st.append(w)
        for v in reversed(order2[1:]):
            size[parent[v]] += size[v]
        # value of the cut given by the subtree of v, for every v (used to verify that T is a genuine cut tree)
        depth = [0] * tn
        for v in order2[1:]:
            depth[v] = depth[parent[v]] + 1
        cut = [0.0] * tn
        for (a, c), val in zip(E, cap):
            cut[a] += val; cut[c] += val
            while a != c:
                if depth[a] < depth[c]:
                    a, c = c, a
                a = parent[a]
            cut[a] -= 2 * val
        for v in reversed(order2[1:]):
            cut[parent[v]] += cut[v]
        dev = max(abs(cut[v] - pf[v]) for v in order2[1:])
        res["cut_tree_deviation"] = dev
        odd = [(cut[v], size[v]) for v in order2[1:] if size[v] % 2 == 1]
        res["min_odd_cut"] = min(f for f, _ in odd)
        big = [f for f, k in odd if 3 <= k <= n - 3]
        res["min_odd_cut_nontrivial_in_tree"] = min(big) if big else None
        res["number_of_nontrivial_tree_cuts"] = sum(1 for v in order2[1:] if 2 <= size[v] <= n - 2)
    l1 = sum(abs(z[e] - (e in M)) for e in E)
    res["L1_change_per_vertex"] = 2 * l1 / n
    if verbose:
        print("  ".join(f"{k}={v:.4g}" if isinstance(v, float) else f"{k}={v}" for k, v in res.items()), flush=True)
    return res


if __name__ == "__main__":
    mode = sys.argv[1] if len(sys.argv) > 1 else "small"
    small = [
        ("BS(1,2) quotient k=8 m=255", lambda: bs12(8, 255), 2, 0.5, 6),
        ("BS(1,2) quotient k=8 m=255", lambda: bs12(8, 255), 4, 0.6, 6),
        ("BS(1,2) quotient k=10 m=341", lambda: bs12(10, 341), 2, 0.5, 8),
        ("BS(1,2) quotient k=10 m=341", lambda: bs12(10, 341), 4, 0.5, 8),
        ("triangular torus 30x30", lambda: triangular(30, 30), 2, 0.4, 12),
        ("triangular torus 40x40", lambda: triangular(40, 40), 4, 0.3, 18),
        ("lamplighter quotient k=8", lambda: lamplighter(8), 2, 0.8, 9),
        ("CONTROL cycle 600, +-1,+-2", lambda: zline(600), 2, 0.2, 60),
        ("CONTROL cycle 600, +-1,+-2", lambda: zline(600), 2, 0.2, 150),
    ]
    big = [("BS(1,2) quotient k=12 m=1365", lambda: bs12(12, 1365), 2, 0.4, 10)]
    for nm, f, mono, dl, R in (small if mode == "small" else big):
        n, E = f()
        run(nm, n, E, mono, dl, R)

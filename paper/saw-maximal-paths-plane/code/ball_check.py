# Curated by Paata Ivanisvili
"""Test of Lemma 3.1 (staircases) and of the construction in Theorem 3.2 (re-linking in a ball).  Evidence only.

The pieces are abstract: a random set of live ends on the sphere L_M with random partners, or all sites of L_M.  The program makes the
steps inwards with the staircases, the links along spanning trees, the last steps to the cube D+ and the two paths in D+ \\ D, and checks
that all sites are different and that links, pieces, formal edge and r form one closed curve (Case E) or one path (Case I).
usage: python3 ball_check.py
"""
import random
from collections import defaultdict, deque

import networkx as nx


def nb(x):
    for k in range(len(x)):
        for s in (1, -1):
            yield x[:k] + (x[k] + s,) + x[k + 1:]


def l1(x):
    return sum(map(abs, x))


def sphere(d, m):
    if d == 1:
        return [(m,), (-m,)] if m else [(0,)]
    return [(a,) + y for a in range(-m, m + 1) for y in sphere(d - 1, m - abs(a))]


def sg(t):
    return (t > 0) - (t < 0)


def top(x):
    M = max(map(abs, x))
    return next(i for i in range(len(x)) if abs(x[i]) == M)


def phi(x):
    i = top(x)
    return x[:i] + (x[i] - sg(x[i]),) + x[i + 1:]


def level(x):
    i = top(x)
    return min(abs(x[i]) - abs(x[k]) - (k < i) for k in range(len(x)) if k != i)


def moves(x):
    i = top(x)
    for k in range(len(x)):
        if k != i and x[k]:
            y = list(x)
            y[i] += sg(x[i]); y[k] -= sg(x[k])
            yield tuple(y)


def chains(d, m):
    """disjoint chains from the sites of level 0 to the levels 4, 5, by augmenting paths (vertex capacities 1)"""
    src = [x for x in sphere(d, m) if level(x) == 0]
    nxt, prv = {}, {}
    for s in src:
        # search in the residual graph; states (site, 'in') and (site, 'out')
        par = {(s, 'out'): None}
        todo, end = deque([(s, 'out')]), None
        while todo and end is None:
            x, side = todo.popleft()
            if side == 'out':
                if level(x) <= 3:
                    for y in moves(x):
                        if nxt.get(x) != y and (y, 'in') not in par:
                            par[(y, 'in')] = (x, 'out'); todo.append((y, 'in'))
                if x in prv and (x, 'in') not in par:          # undo the use of the vertex
                    par[(x, 'in')] = (x, 'out'); todo.append((x, 'in'))
            else:
                if x not in prv:                               # free vertex
                    if level(x) >= 4:
                        end = (x, 'in'); break
                    if (x, 'out') not in par:
                        par[(x, 'out')] = (x, 'in'); todo.append((x, 'out'))
                else:                                          # go back along the arc that enters x
                    p = prv[x]
                    if (p, 'out') not in par:
                        par[(p, 'out')] = (x, 'in'); todo.append((p, 'out'))
        assert end is not None, ('no full family', d, m)
        path = [end]
        while par[path[-1]] is not None:
            path.append(par[path[-1]])
        path.reverse()
        add, rem = [], []
        for (x, a), (y, b) in zip(path, path[1:]):
            if a == 'out' and b == 'in' and x != y:
                add.append((x, y))
            elif a == 'in' and b == 'out' and x != y:
                rem.append((y, x))
        for x, y in rem:
            del nxt[x]; del prv[y]
        for x, y in add:
            nxt[x] = y; prv[y] = x
    out = []
    for s in src:
        c = [s]
        while c[-1] in nxt:
            c.append(nxt[c[-1]])
        out.append(c)
    return out


def staircases(d, m):
    out, on = [], {}
    for c in chains(d, m):
        assert len(c) >= 3 and all(level(x) <= 5 for x in c)
        y = [None] + [phi(x) for x in c[1:]]
        for j in range(1, len(c)):
            assert y[j] in nb(c[j]) and y[j] in nb(c[j - 1])
        for x in c + y[1:]:
            assert x not in on
            on[x] = len(out)
        out.append((c, y))
    rest = [phi(x) for x in sphere(d, m) if x not in on]
    assert len(set(rest)) == len(rest) and not any(z in on for z in rest)
    return out, on


class State:
    def __init__(self, live, partner):
        self.partner = dict(partner)             # live end -> partner (None for the open component in Case I)
        self.edges = set()
        self.used = set(live)
        self.links = 0

    def valid(self, a, b):
        return self.partner[a] != b

    def extend(self, a, z):
        assert z not in self.used and z in nb(a), (a, z)
        self.used.add(z); self.edges.add(frozenset((a, z)))
        p = self.partner.pop(a)
        self.partner[z] = p
        if p is not None:
            self.partner[p] = z

    def shorten(self, a, c):
        self.used.discard(a); self.edges.remove(frozenset((a, c)))
        p = self.partner.pop(a)
        self.partner[c] = p
        if p is not None:
            self.partner[p] = c

    def link(self, path):
        a, b = path[0], path[-1]
        assert self.valid(a, b)
        for z in path[1:-1]:
            assert z not in self.used
            self.used.add(z)
        for u, v in zip(path, path[1:]):
            assert v in nb(u)
            self.edges.add(frozenset((u, v)))
        p, q = self.partner.pop(a), self.partner.pop(b)
        if p is not None:
            self.partner[p] = q
        if q is not None:
            self.partner[q] = p
        self.links += 1


def step(S, stairs):
    st, on = stairs
    live = set(S.partner)
    for c, y in st:
        L = [x in live for x in c]
        if all(L):
            j = 1 if S.valid(c[0], c[1]) else 2
            assert S.valid(c[j - 1], c[j])
            S.link([c[j - 1], y[j], c[j]])
            for i in range(len(c)):
                if i < j - 1:
                    S.extend(c[i], y[i + 1])
                elif i > j:
                    S.extend(c[i], y[i])
        else:
            l = L.index(False)
            for i in range(len(c)):
                if L[i]:
                    S.extend(c[i], y[i + 1] if i < l else y[i])
    for x in live:
        if x not in on:
            S.extend(x, phi(x))


def double(S, d, m, stair, rng):
    n0 = len(S.partner)
    before = S.links
    prev = {}
    step(S, stair(m))
    mid = set(S.partner)
    step(S, stair(m - 1))
    H = sphere(d, m - 1) + sphere(d, m - 2)
    Hs = set(H)
    column = {}
    for x in S.partner:
        c = next(z for z in nb(x) if frozenset((x, z)) in S.edges and z in mid)
        column[x] = x; column[c] = x
    used = {z for z in Hs if z in S.used and z not in column}
    k1 = S.links - before
    assert len(used) <= 3 * k1 and len(S.partner) == n0 - 2 * k1
    # spanning tree of the contracted graph
    node = lambda z: ('c', column[z]) if z in column else z
    G = nx.Graph()
    for z in H:
        G.add_node(node(z))
        for w in nb(z):
            if w in Hs and node(w) != node(z):
                if not G.has_edge(node(z), node(w)):
                    G.add_edge(node(z), node(w), pair={node(z): z, node(w): w})
    assert nx.is_connected(G)
    root = rng.choice(list(G))
    order = list(nx.dfs_preorder_nodes(G, root)) if rng.random() < .5 else [root] + [v for _, v in nx.bfs_edges(G, root)]
    T = nx.dfs_tree(G, root) if order[0] == root and rng.random() < .5 else nx.bfs_tree(G, root)
    par = {v: u for u, v in T.edges}
    U = T.to_undirected()
    depth = {root: 0}
    for u, v in nx.bfs_edges(T, root):
        depth[v] = depth[u] + 1
    marked = {('c', x) for x in S.partner} | used
    count = {}
    kids = defaultdict(set)
    for v, u in par.items():
        kids[u].add(v)
    for v in sorted(depth, key=lambda t: -depth[t]):
        count[v] = (v in marked) + sum(count[w] for w in kids[v])
    total, rounds, k2 = count[root], 0, 0
    alive = set(depth)
    for v in sorted(depth, key=lambda t: -depth[t]):
        if total < 3:
            break
        if v not in alive or count[v] < 3:
            continue
        branch, todo = [], [v]
        while todo:
            u = todo.pop(); branch.append(u); todo += [w for w in kids[u] if w in alive]
        cols = [u for u in branch if u in marked and u not in used]
        c = count[v]
        assert c <= 8 * d - 3 and sum(u in marked for u in branch) == c
        if not any(u in used for u in branch):
            inside = set(branch)
            done = False
            for a in cols:
                see, seen, todo = [], {a}, [a]
                back = {}
                while todo:
                    u = todo.pop()
                    for w in U[u]:
                        if w in inside and w not in seen:
                            seen.add(w); back[w] = u
                            (see if w in marked else todo).append(w)
                if len(see) >= 2:
                    b = next(b for b in see if S.valid(a[1], b[1]))
                    p = [b]
                    while p[-1] != a:
                        p.append(back[p[-1]])
                    sites = []
                    for u, w in zip(p, p[1:]):
                        pr = G[u][w]['pair']
                        sites += [pr[u], pr[w]]
                    path = [z for i, z in enumerate(sites) if i == 0 or z != sites[i - 1]]
                    for e in (path[0], path[-1]):
                        if column[e] != e:
                            S.shorten(column[e], e)
                    S.link(path)
                    k2 += 1; done = True
                    break
            assert done
        rounds += 1
        u = v
        while u in par:
            u = par[u]
            count[u] -= c
        if v in par:
            kids[par[v]].discard(v)
        total -= c
        alive -= set(branch)
    k = k1 + k2
    assert k2 >= (n0 - 2 * k1 - 2) / (8 * d - 3) - 3 * k1 and len(S.partner) == n0 - 2 * k
    assert 12 * d * (n0 - 2 * k - 2) <= (12 * d - 1) * (n0 - 2)


def run(d, M, density, mode, caseI, rng, cache):
    def stair(m):
        if (d, m) not in cache:
            cache[(d, m)] = staircases(d, m)
        return cache[(d, m)]
    live = [x for x in sphere(d, M) if rng.random() < density]
    if (len(live) + caseI) % 2:
        live.pop()
    if mode == 'random':
        rng.shuffle(live)
    pairs = [(live[i], live[i + 1]) for i in range(0, len(live) - 1, 2)]
    partner = {}
    for a, b in pairs:
        partner[a] = b; partner[b] = a
    if caseI:
        partner[live[-1]] = None
    S = State(live, partner)
    m, doubles = M, 0
    while len(S.partner) > 2:
        double(S, d, m, stair, rng)
        m -= 2; doubles += 1
    N = M // 16 if d == 2 else 8              # B_{m_0} has to lie in D+
    inD = lambda x: max(map(abs, x)) <= N
    inP = lambda x: max(map(abs, x)) <= N + 2
    assert d * (N + 2) < m, 'M too small for the test'
    while not all(inP(x) for x in S.partner):
        rest = {x: p for x, p in S.partner.items() if not inP(x)}
        stay = {x: p for x, p in S.partner.items() if inP(x)}
        for x in list(rest):
            st, on = stair(m)
            if x in on:
                c, y = st[on[x]]
                i = c.index(x)
                l = next(l for l in range(len(c)) if c[l] not in rest)
                S.extend(x, y[i + 1] if i < l else y[i])
            else:
                S.extend(x, phi(x))
        m -= 1
    ends = list(S.partner)
    assert len(set(ends)) == (1 if caseI else 2) and all(inP(x) and not inD(x) for x in ends)
    import itertools
    shell = [x for x in itertools.product(range(-N - 2, N + 3), repeat=d) if not inD(x)]
    G = nx.Graph()
    ss = set(shell)
    for x in shell:
        for y in nb(x):
            if y in ss:
                G.add_edge(x, y)
    assert nx.is_biconnected(G)
    g = [(N + 1,) + (0,) * (d - 1), (N + 1, 1) + (0,) * (d - 2)]
    assert not (ss & S.used) - set(ends)
    if caseI:
        p = nx.shortest_path(G, ends[0], g[0])
        paths = [p]
    else:
        G.add_edges_from([('s', e) for e in ends] + [('t', e) for e in g])
        paths = [p[1:-1] for p in nx.node_disjoint_paths(G, 's', 't', cutoff=2)]
        assert len(paths) == 2
    E = nx.Graph([tuple(e) for e in S.edges])
    for p in paths:
        nx.add_path(E, p)
    E.add_edges_from(pairs)
    if not caseI:
        E.add_edge(g[0], g[1])                      # stands for r
    deg = dict(E.degree())
    assert nx.is_connected(E) and set(live) <= set(E)
    if caseI:
        assert sorted(deg.values()).count(1) == 2 or len(E) == 1
        assert max(deg.values()) <= 2 and {x for x in deg if deg[x] == 1} == {live[-1], g[0]}
    else:
        assert set(deg.values()) == {2}
    return len(live), doubles, S.links


if __name__ == '__main__':
    rng = random.Random(5)
    cache = {}
    for d, lo, hi in ((2, 6, 60), (3, 11, 56), (4, 17, 19)):
        for m in range(lo, hi + 1):
            cache[(d, m)] = staircases(d, m)
        print('Lemma 3.1: full families of staircases for d = %d, %d <= m <= %d' % (d, lo, hi), flush=True)
    for d, M, runs in ((2, 60, 300), (3, 56, 12)):
        stat = []
        for t in range(runs):
            stat.append(run(d, M, rng.choice([1, .9, .5, .2, .05]), rng.choice(['random', 'near']), t % 3 == 2, rng, cache))
        print('Theorem 3.2: d = %d, M = %d, %d runs, up to %d live ends, at most %d double steps, no failure'
              % (d, M, runs, max(s[0] for s in stat), max(s[1] for s in stat)), flush=True)

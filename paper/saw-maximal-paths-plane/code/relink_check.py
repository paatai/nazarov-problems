# Curated by Paata Ivanisvili
"""Test of the re-linking lemma (Section 3 of the paper). Evidence only; no proof uses it.

Part 1: all patterns at one convex corner (ports among (0,i),(i,0), 1<=i<=5, all obstacle sets A, all state sequences):
        the routing rule of the proof gives pairwise disjoint links that avoid A.
Part 2: the whole construction for random dense self-avoiding paths in squares and in polygonal domains made of
        20 x 20 blocks, bounded and unbounded, kinds (i) and (ii); every property stated in the lemma is checked.
usage: python3 relink_check.py [seed] [number of random paths]
"""
import itertools, random, sys
from collections import defaultdict

STEP = {('S0', 'N0'), ('N0', 'S0'), ('N0', 'N1'), ('N1', 'N0'), ('N1', 'S1'), ('S1', 'N1')}


def arms(A):
    """l, r, and whether the obstacle contains d=(1,1); A is a set of local coordinates (i,j)."""
    l = r = 1
    while any((0, j) in A for j in range(l, 4)):
        l += 1
    while any((i, 0) in A for i in range(r, 4)):
        r += 1
    return l, r, (1, 1) in A


def local_rings(A, far):
    """G0 from (0,far) to (far,0) and G1 from (1,far) to (far,1) near a convex corner with obstacle set A."""
    if not A:
        g0 = [(0, j) for j in range(far, 0, -1)] + [(0, 0)] + [(i, 0) for i in range(1, far + 1)]
        g1 = [(1, j) for j in range(far, 0, -1)] + [(i, 1) for i in range(2, far + 1)]
        return g0, g1
    l, r, block = arms(A)
    left, bottom = [(0, j) for j in range(far, l - 1, -1)], [(i, 0) for i in range(r, far + 1)]
    if block:
        assert l == r == 2
        g0 = left + [(1, 2), (2, 2), (2, 1)] + bottom
        g1 = [(1, j) for j in range(far, 2, -1)] + [(2, 3), (3, 3), (3, 2)] + [(i, 1) for i in range(3, far + 1)]
        return g0, g1
    g0 = left + [(1, j) for j in range(l, 0, -1)] + [(i, 1) for i in range(2, r + 1)] + bottom
    g1 = [(1, j) for j in range(far, l, -1)] + [(2, j) for j in range(l + 1, 1, -1)] + [(i, 2) for i in range(3, r + 2)] + [(i, 1) for i in range(r + 1, far + 1)]
    return g0, g1


def adjacent(u, v):
    return abs(u[0] - v[0]) + abs(u[1] - v[1]) == 1


def check_links(links, ports, A):
    seen = set()
    for L in links:
        assert all(adjacent(u, v) for u, v in zip(L, L[1:])), ('steps', L)
        assert len(set(L)) == len(L)
        for t, z in enumerate(L):
            assert z not in A and z not in seen, ('clash', z, links, ports, A)
            seen.add(z)
            if z in ports:
                assert t in (0, len(L) - 1), ('port inside', z, L)


def part1():
    far, count = 9, 0
    c, p, a, q, b, d = (0, 0), (0, 1), (0, 2), (1, 0), (2, 0), (1, 1)
    obstacle = [set(x) for m in range(7) for x in itertools.combinations([c, p, a, q, b, d], m)]
    obstacle = [A for A in obstacle if not (a in A and p not in A) and not (b in A and q not in A)
                and not (d in A and not (p in A and q in A)) and not (d in A and (a in A or b in A))]
    bd = [(0, j) for j in range(5, 0, -1)] + [(i, 0) for i in range(1, 6)]
    for A in obstacle:
        g0, g1 = local_rings(A, far)
        assert not set(g0) & set(g1) and not (set(g0) | set(g1)) & A
        i0, i1 = {z: t for t, z in enumerate(g0)}, {z: t for t, z in enumerate(g1)}
        free = [z for z in bd if z not in A]
        l, r, _ = arms(A)
        x, y = ((0, l), (r, 0)) if A else (None, None)
        for m in range(len(free) + 1):
            for P in itertools.combinations(free, m):
                if {a, p, q, b} <= set(P):
                    continue
                seqs = [[s] for s in ('S0', 'N0', 'S1', 'N1')]
                for _ in P:
                    seqs = [w + [s] for w in seqs for s in ('S0', 'N0', 'S1', 'N1') if (w[-1], s) in STEP]
                for w in seqs:
                    # an outer link covers at least one inner link
                    bad = False
                    for t in range(1, len(w) - 1):
                        if w[t] == 'N1' and w[t - 1] == 'N0' and w[t + 1] == 'N0':
                            bad = True
                    if bad:
                        continue
                    count += 1
                    links = []
                    start0 = (0, far) if w[0][0] == 'S' else None
                    ends1 = [('enter', None)] if w[0][1] == '1' else []
                    outer = []
                    for t, g in enumerate(P):
                        u, v = w[t], w[t + 1]
                        if u[0] == 'S':
                            links.append(g0[i0[start0]:i0[g] + 1]); start0 = None
                        if v[0] == 'S':
                            start0 = g
                        if u == 'N1' and v == 'N0':
                            outer.append((ends1.pop(), g))
                        if u == 'N0' and v == 'N1':
                            ends1.append(('port', g))
                    if w[-1][0] == 'S':
                        links.append(g0[i0[start0]:])
                    if w[-1][1] == '1':
                        outer.append((ends1.pop(), None))
                    starts = {s[1] for s, _ in outer if s[0] == 'port'}
                    stops = {e for _, e in outer if e is not None}
                    conflict = A <= {c} and p in stops and q in starts
                    for s, e in outer:
                        head, k0 = [], 0
                        if s[0] == 'port':
                            g = s[1]
                            if g == x:
                                head = g0[i0[x]:i0[y]]; k0 = i1[(r + 1, 1)]
                            elif g == y:
                                head = [y, (r, 1)]; k0 = i1[(r + 1, 1)]
                            else:
                                head = [g]; k0 = i1[(1, g[1]) if g[0] == 0 else (g[0], 1)]
                            if conflict and g == q and a in P:
                                head = [q, b]; k0 = i1[(2, 1)]
                        tail, k1 = [], len(g1) - 1
                        if e is not None:
                            if e == y:
                                tail = g0[i0[(1, l)]:i0[y] + 1]; k1 = i1[(1, l + 1)]
                            elif e == x:
                                tail = [(1, l), x]; k1 = i1[(1, l + 1)]
                            else:
                                tail = [e]; k1 = i1[(1, e[1]) if e[0] == 0 else (e[0], 1)]
                            if conflict and e == p and a not in P:
                                tail = [a, p]; k1 = i1[(1, 2)]
                        links.append(head + g1[k0:k1 + 1] + tail)
                    check_links(links, set(P), A)
    print('part 1: obstacle sets %d, patterns %d, failures 0' % (len(obstacle), count))


class Domain:
    """Domain R with polygonal boundary; inR(site) decides membership, start = (site of R, direction) on a side."""

    def __init__(self, inR, x, d):
        self.inR = inR
        ring, corners, normal = [], [], {}
        x0, d0 = x, d
        while True:
            n = (-d[1], d[0])
            if not ring or ring[-1] != x:
                ring.append(x)
            normal.setdefault(x, n)
            f = (x[0] + d[0], x[1] + d[1]); o = (x[0] - n[0] + d[0], x[1] - n[1] + d[1])
            if not inR(f):
                corners.append((x, d, n)); d = n
            elif not inR(o):
                x = f
            else:
                ring.append(f); normal[f] = None
                x = o; d = (-n[0], -n[1])
            if (x, d) == (x0, d0):
                break
        if ring[-1] == ring[0]:
            ring.pop()
        self.ring, self.corners, self.normal = ring, corners, normal
        self.cornerset = {c for c, _, _ in corners}

    def loc(self, corner, z):
        c, d, n = corner
        return (c[0] + z[0] * n[0] - z[1] * d[0], c[1] + z[0] * n[1] - z[1] * d[1])

    def depth(self, z, most=9):
        for j in range(1, most + 1):
            for u in range(-j, j + 1):
                for w in ((z[0] + u, z[1] + j), (z[0] + u, z[1] - j), (z[0] + j, z[1] + u), (z[0] - j, z[1] + u)):
                    if not self.inR(w):
                        return j - 1
        return most


def strands_of(s, inR):
    out, i, n = [], 0, len(s)
    while i < n:
        if inR(s[i]):
            j = i
            while j + 1 < n and inR(s[j + 1]):
                j += 1
            out.append((i, j)); i = j + 1
        else:
            i += 1
    return out


def relink(s, R, f, kind):
    """returns (adjacency of the union of pieces and links, level of the link at f, statistics) or None"""
    w1, w2 = f
    n = len(s)
    st = strands_of(s, R.inR)
    full = [t for t in st if t[0] > 0 and t[1] < n - 1]
    half = [t for t in st if t not in full]
    if kind == 1:
        if half:                         # s may end in R: drop the last strand
            assert half == [st[-1]] and st[-1][0] > 0
            s = s[:st[-1][0]]; half = []
    keptsets, coord = [], {}
    for co in R.corners:
        c, p, a, q, b, d = [R.loc(co, z) for z in ((0, 0), (0, 1), (0, 2), (1, 0), (2, 0), (1, 1))]
        keptsets += [{c, p, q, d}, {c, p, a}, {c, q, b}]
    Aset, S = set(), []
    for (i, j) in full:
        sites = set(s[i:j + 1])
        if any(sites <= k for k in keptsets):
            Aset |= sites
        else:
            S.append((i, j))
    P, drop_sites, drop_steps = [], set(), set()
    for (i, j) in S:
        u, v = i, j
        if s[i] in R.cornerset:
            Aset.add(s[i]); u += 1
        if s[j] in R.cornerset:
            Aset.add(s[j]); v -= 1
        assert u < v
        P += [s[u], s[v]]
        drop_sites |= set(range(u + 1, v))
        if v == u + 1:
            drop_steps.add(u)
    for (i, j) in half:
        if i == 0:
            v = j
            if s[j] in R.cornerset:
                Aset.add(s[j]); v -= 1
            P.append(s[v]); drop_sites |= set(range(0, v))
        else:
            u = i
            if s[i] in R.cornerset:
                Aset.add(s[i]); u += 1
            P.append(s[u]); drop_sites |= set(range(u + 1, j + 1))
    if not P:
        return None
    Pset = set(P)
    assert len(Pset) == len(P) and not Pset & Aset and not Pset & R.cornerset and len(P) % 2 == 0      # (E1)
    adj = defaultdict(set)
    idx = [t for t in range(len(s)) if t not in drop_sites]
    for t in idx:
        adj[s[t]]
        if t + 1 < len(s) and t + 1 not in drop_sites and t not in drop_steps:
            adj[s[t]].add(s[t + 1]); adj[s[t + 1]].add(s[t])
    # rings
    local = []
    for co in R.corners:
        A = {z for z in ((0, 0), (0, 1), (0, 2), (1, 0), (2, 0), (1, 1)) if R.loc(co, z) in Aset}
        assert not ((1, 1) in A and ((0, 2) in A or (2, 0) in A)) and not ((0, 2) in A and (0, 1) not in A) and not ((2, 0) in A and (1, 0) not in A)
        assert not all(R.loc(co, z) in Pset for z in ((0, 1), (0, 2), (1, 0), (2, 0)))                 # (E3)
        local.append((co, A))
    near = {}
    for k, (co, A) in enumerate(local):
        for j in range(5):
            near[R.loc(co, (0, j))] = k; near[R.loc(co, (j, 0))] = k
    G0, G1, t, ring = [], [], 0, R.ring
    m = len(ring)
    shift = next((t for t in range(m) if ring[t] not in near and ring[t - 1] in near), 0)
    ring = ring[shift:] + ring[:shift]
    t = 0
    while t < m:
        z = ring[t]
        if z in near:
            k = near[z]; co, A = local[k]
            g0, g1 = local_rings(A, 4)
            G0 += [R.loc(co, u) for u in g0]; G1 += [R.loc(co, u) for u in g1]
            t += 9
        else:
            G0.append(z)
            nrm = R.normal[z]
            if nrm is None:                          # site at a reflex corner
                u, v = ring[t - 1], ring[(t + 1) % m]
                e1 = (z[0] - u[0], z[1] - u[1]); e2 = (z[0] - v[0], z[1] - v[1])
                G1 += [(z[0] + e2[0], z[1] + e2[1]), (z[0] + e1[0] + e2[0], z[1] + e1[1] + e2[1]), (z[0] + e1[0], z[1] + e1[1])]
            else:
                G1.append((z[0] + nrm[0], z[1] + nrm[1]))
            t += 1
    assert len(set(G0)) == len(G0) and len(set(G1)) == len(G1) and not set(G0) & set(G1) and not (set(G0) | set(G1)) & Aset
    for G in (G0, G1):
        assert all(adjacent(G[t - 1], G[t]) for t in range(len(G)))
    i0, i1 = {z: t for t, z in enumerate(G0)}, {z: t for t, z in enumerate(G1)}
    assert Pset <= set(i0)
    extreme = {}
    for co, A in local:
        if A:
            l, r, _ = arms(A)
            extreme[R.loc(co, (0, l))] = ('x', co, l, r); extreme[R.loc(co, (r, 0))] = ('y', co, l, r)
    # numbering
    at = i0[w2]
    assert G0[at - 1] == w1
    order = [z for z in G0[at:] + G0[:at] if z in Pset]
    pl = [order[-1]] + order[:-1]
    k = len(pl) // 2
    partner = {}
    for j in range(k):
        partner[pl[2 * j]] = pl[2 * j + 1]; partner[pl[2 * j + 1]] = pl[2 * j]
    # ends of the pieces
    other = {}
    for z in P:
        u, prev = z, None
        while True:
            nxt = [v for v in adj[u] if v != prev]
            if not nxt or (u != z and u in Pset):
                break
            prev, u = u, nxt[0]
        other[z] = u

    def component(z):
        seen, todo = {z}, [z]
        while todo:
            u = todo.pop()
            for v in (partner[u], other[u]):
                if v in Pset and v not in seen:
                    seen.add(v); todo.append(v)
        return seen
    outer = []
    for j in range(1, k):
        u, v = pl[2 * j - 1], pl[2 * j]
        if v not in component(u):
            x, y = partner[u], partner[v]
            partner[u] = v; partner[v] = u; partner[x] = y; partner[y] = x
    pos = {z: t for t, z in enumerate(pl)}

    def forward(G, i, u, v):
        a, b = i[u], i[v]
        return G[a:b + 1] if a <= b else G[a:] + G[:b + 1]
    pairs = sorted((min(pos[u], pos[v]), max(pos[u], pos[v])) for u, v in partner.items() if pos[u] < pos[v])
    links, out = [], []
    for u, v in pairs:
        if v == u + 1:
            links.append(forward(G0, i0, pl[u], pl[v]))
        else:
            assert u % 2 == 0 and v % 2 == 1 and v >= u + 3
            out.append((pl[u], pl[v]))
    starts, stops = {u for u, _ in out}, {v for _, v in out}
    special = {}
    for co, A in local:
        if A <= {(0, 0)}:
            p, a, q, b = [R.loc(co, z) for z in ((0, 1), (0, 2), (1, 0), (2, 0))]
            if p in stops and q in starts:
                if a not in Pset:
                    special[('stop', p)] = ([a, p], R.loc(co, (1, 2)))
                else:
                    assert b not in Pset
                    special[('start', q)] = ([q, b], R.loc(co, (2, 1)))

    def beside(g):
        nrm = R.normal[g]
        return (g[0] + nrm[0], g[1] + nrm[1])
    for u, v in out:
        if ('start', u) in special:
            head, k0 = special[('start', u)]
        elif u in extreme:
            typ, co, l, r = extreme[u]
            yy = R.loc(co, (r, 0))
            head = forward(G0, i0, u, yy)[:-1] if typ == 'x' else [u, R.loc(co, (r, 1))]
            k0 = R.loc(co, (r + 1, 1))
        else:
            head, k0 = [u], beside(u)
        if ('stop', v) in special:
            tail, k1 = special[('stop', v)]
        elif v in extreme:
            typ, co, l, r = extreme[v]
            tail = forward(G0, i0, R.loc(co, (1, l)), v) if typ == 'y' else [R.loc(co, (1, l)), v]
            k1 = R.loc(co, (1, l + 1))
        else:
            tail, k1 = [v], beside(v)
        links.append(head + forward(G1, i1, k0, k1) + tail)
    check_links(links, Pset, Aset)
    kept = set(adj)
    for L in links:
        assert not (set(L[1:-1]) & kept)
        assert all(R.inR(z) and R.depth(z) <= 3 for z in L)
        for u, v in zip(L, L[1:]):
            adj[u].add(v); adj[v].add(u)
    nrm = R.normal[w1]
    row = lambda w, j: (w[0] + j * nrm[0], w[1] + j * nrm[1])
    level = [j for j in (0, 1) if row(w1, j) in adj and row(w2, j) in adj[row(w1, j)]]
    level = level[-1]
    assert all(row(w, j) not in adj for w in (w1, w2) for j in range(level + 1, 9))
    return adj, level, len(P), len(out), s


def single(adj):
    """'path' or 'cycle' if the graph is one path or one cycle"""
    deg = [len(v) for v in adj.values()]
    assert max(deg) <= 2 and 0 not in deg
    ends = [z for z in adj if len(adj[z]) == 1]
    z = ends[0] if ends else next(iter(adj))
    seen, prev, u = {z}, None, z
    while True:
        nxt = [v for v in adj[u] if v != prev]
        if not nxt:
            break
        prev, u = u, nxt[0]
        if u == z:
            break
        seen.add(u)
    assert len(seen) == len(adj), 'more than one component'
    return ('path', set(ends)) if ends else ('cycle', set())


def backbite(xs, ys, moves, rng):
    path = []
    for i, x in enumerate(xs):
        path += [(x, y) for y in (ys if i % 2 == 0 else reversed(ys))]
    box = set(path)
    for _ in range(moves):
        if rng.random() < 0.5:
            path.reverse()
        e = path[-1]
        c = [w for w in ((e[0] + 1, e[1]), (e[0] - 1, e[1]), (e[0], e[1] + 1), (e[0], e[1] - 1)) if w in box and w != path[-2]]
        i = path.index(rng.choice(c))
        path[i + 1:] = path[i + 1:][::-1]
    return path


def thin(path, times, rng):
    for _ in range(times):
        i = rng.randrange(len(path) - 3)
        at = {z: t for t, z in enumerate(path)}
        e = path[i]
        c = [at[w] for w in ((e[0] + 1, e[1]), (e[0] - 1, e[1]), (e[0], e[1] + 1), (e[0], e[1] - 1)) if at.get(w, -1) > i + 1]
        if c:
            j = min(c)
            if j - i < 120:
                path = path[:i + 1] + path[j:]
    return path


def random_blocks(rng, size):
    V = {(0, 0)}
    while len(V) < size:
        v = rng.choice(sorted(V)); e = rng.choice([(1, 0), (-1, 0), (0, 1), (0, -1)])
        V.add((v[0] + e[0], v[1] + e[1]))
    xs = [v[0] for v in V]; ys = [v[1] for v in V]
    lo = (min(xs) - 1, min(ys) - 1); hi = (max(xs) + 1, max(ys) + 1)
    U, todo = {lo}, [lo]
    while todo:
        u = todo.pop()
        for e in [(1, 0), (-1, 0), (0, 1), (0, -1)]:
            w = (u[0] + e[0], u[1] + e[1])
            if lo[0] <= w[0] <= hi[0] and lo[1] <= w[1] <= hi[1] and w not in V and w not in U:
                U.add(w); todo.append(w)
    return {(i, j) for i in range(lo[0], hi[0] + 1) for j in range(lo[1], hi[1] + 1) if (i, j) not in U}


def part2(seed, number):
    rng = random.Random(seed)
    stat = defaultdict(int); most = 0
    for trial in range(number):
        square = trial % 2 == 0
        if square:
            K = rng.choice([20, 21, 22, 24])
            inside = lambda z, K=K: 0 <= z[0] < K and 0 <= z[1] < K
            lo, hi = (-7, -7), (K + 6, K + 6)
        else:
            V = random_blocks(rng, rng.choice([2, 3, 4, 5, 6]))
            inside = lambda z, V=V: (z[0] // 20, z[1] // 20) in V
            lo = (20 * min(v[0] for v in V) - 9, 20 * min(v[1] for v in V) - 9)
            hi = (20 * max(v[0] for v in V) + 28, 20 * max(v[1] for v in V) + 28)
        kind = rng.choice([1, 1, 2]) if not square else rng.choice([1, 1, 1, 2])
        inR = inside if kind == 1 else (lambda z: not inside(z))
        # start on the leftmost bottom... any side: first inside site with an outside left neighbour
        z = next((x, y) for x in range(lo[0], hi[0] + 1) for y in range(lo[1], hi[1] + 1) if inside((x, y)) and inside((x, y + 9)))
        z = (z[0], z[1] + 9)
        R = Domain(inR, z, (0, -1)) if kind == 1 else Domain(inR, (z[0] - 1, z[1]), (0, 1))
        # places f in the middle of a side
        n = len(R.ring)
        bad = set()
        for t, u in enumerate(R.ring):
            if u in R.cornerset or R.normal[u] is None:
                bad |= {(t + e) % n for e in range(-7, 8)}
        good = [t for t in range(n) if t not in bad and (t + 1) % n not in bad]
        t = rng.choice(good); f = (R.ring[t], R.ring[(t + 1) % n])
        xs, ys = list(range(lo[0], hi[0] + 1)), list(range(lo[1], hi[1] + 1))
        path = backbite(xs, ys, rng.choice([0, 20, 200, 1500]), rng)
        path = thin(path, rng.choice([0, 0, 10, 60]), rng)
        i, j = sorted((rng.randrange(len(path) // 3), rng.randrange(2 * len(path) // 3, len(path))))
        path = path[i:j + 1]
        if kind == 1:
            while path and inR(path[0]):
                path.pop(0)
            if rng.random() < 0.6:
                while path and inR(path[-1]):
                    path.pop()
        else:
            while path and not (inR(path[0]) and R.depth(path[0]) >= 2):
                path.pop(0)
            while path and not (inR(path[-1]) and R.depth(path[-1]) >= 2):
                path.pop()
        if len(path) < 5 or not any(inR(u) for u in path) or not any(not inR(u) for u in path):
            stat['skipped'] += 1; continue
        res = relink(list(path), R, f, kind)
        if res is None:
            stat['all strands kept'] += 1; continue
        adj, level, ports, outer, shat = res
        typ, ends = single(adj)
        out_sites = {u for u in path if not inR(u)}
        assert {u for u in adj if not inR(u)} == out_sites
        old = {frozenset(e) for e in zip(path, path[1:])}
        new = {frozenset((u, v)) for u in adj for v in adj[u]}
        assert {e for e in old if not any(inR(u) for u in e)} == {e for e in new if not any(inR(u) for u in e)}
        assert all(R.depth(u) <= 3 for u in adj if inR(u))
        if kind == 1:
            assert typ == 'path' and ends == {shat[0], shat[-1]}
            if not inR(path[-1]):          # the crossing steps are the same
                assert {e for e in old if sum(inR(u) for u in e) == 1} == {e for e in new if sum(inR(u) for u in e) == 1}
        else:
            assert typ == 'cycle'
        stat[('square' if square else 'polygon') + (' (i)' if kind == 1 else ' (ii)')] += 1
        stat['link at f on level %d' % level] += 1
        most = max(most, ports)
        stat['outer links'] += outer
    print('part 2: seed', seed, dict(stat), 'most ports', most, '; no failure')


if __name__ == '__main__':
    seed = int(sys.argv[1]) if len(sys.argv) > 1 else 1
    number = int(sys.argv[2]) if len(sys.argv) > 2 else 300
    part1()
    part2(seed, number)

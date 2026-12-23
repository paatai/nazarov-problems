# Curated by Paata Ivanisvili
"""Tests of Section 6 (links along a curve).  Evidence only.

Test A (Lemma 6.2, Theorem 6.3): random dense self-avoiding paths s in a box around the square Q = {0,...,K-1}^2 are cut along the
octagon J_Q; E is the inside, Omega the closed path of depth 14.
Test B (Proposition 6.1): site percolation; J is a closed curve with the smallest number of open sites around a square, so that (H1)
holds by minimality; E is the outside; Omega is an open closed path around J such that every arc from J to Omega has at least 10 open
sites; the ports are a random set of open sites on J, the pieces are an arbitrary random pairing of the ports.
In both tests the program forms the pairs as in Section 6.2, takes for each pair the open path next to J, looks for the two disjoint
paths to Omega, and checks the result: disjoint open paths, one component (with the formal edge), two ends on Omega.
usage: python3 links_check.py [seed] [number A] [number B]
"""
import heapq
import math
import random
import sys

import networkx as nx

DIR = [(1, 0), (0, 1), (-1, 0), (0, -1)]
STAR = [(1, 0), (1, 1), (0, 1), (-1, 1), (-1, 0), (-1, -1), (0, -1), (1, -1)]


def angle(d):
    return 45 * STAR.index(d)


def octagon(K):
    """the sites of J_Q in counterclockwise order (inside on the left)"""
    a, b = 8, K - 1
    J = [(i, 0) for i in range(a, b - a + 1)] + [(b - a + i, i) for i in range(1, a)]
    J += [(b, i) for i in range(a, b - a + 1)] + [(b - i, b - a + i) for i in range(1, a)]
    J += [(i, b) for i in range(b - a, a - 1, -1)] + [(a - i, b - i) for i in range(1, a)]
    J += [(0, i) for i in range(b - a, a - 1, -1)] + [(i, a - i) for i in range(1, a)]
    return J


def backbite(xs, ys, moves, rng):
    path = []
    for i, x in enumerate(xs):
        path += [(x, y) for y in (ys if i % 2 == 0 else reversed(ys))]
    box = set(path)
    for _ in range(moves):
        if rng.random() < .5:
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
        if c and min(c) - i < 120:
            path = path[:i + 1] + path[min(c):]
    return path


def link(x, y, J, pos, free):
    """the path from x to y through free sites next to the arc of J from x to y (E is on the left of J)"""
    n = len(J)
    i = pos[x]
    a = angle((J[(i + 1) % n][0] - x[0], J[(i + 1) % n][1] - x[1]))
    b = angle((J[i - 1][0] - x[0], J[i - 1][1] - x[1]))
    first = sorted((t for t in range(4) if 0 < (90 * t - a) % 360 < ((b - a) % 360 or 360)), key=lambda t: (90 * t - a) % 360)
    seen, path = {x}, [(x, iter(first))]
    while path:
        v, it = path[-1]
        for t in it:
            w = (v[0] + DIR[t][0], v[1] + DIR[t][1])
            if w == y:
                return [u for u, _ in path] + [y]
            if w in free and w not in seen:
                seen.add(w)
                path.append((w, iter([(t + 3 + r) % 4 for r in range(4)])))        # right, straight, left, back
                break
        else:
            path.pop()
    return None


def connect(J, pos, other, E, Om, rng):
    """pairs, links and the two paths to Omega; other = second port of the component of each port; E = open sites in E"""
    shift = rng.randrange(len(J))
    ports = sorted(other, key=lambda z: (pos[z] - shift) % len(J))
    idx = {z: t for t, z in enumerate(ports)}
    partner, open_, pairs = dict(other), [], []

    def join(u, v):
        assert partner[u] != v
        a, b = partner.pop(u), partner.pop(v)
        partner[a] = b; partner[b] = a
        pairs.append((idx[u], idx[v]))
    for z in ports:
        if len(open_) == 2:
            if partner[open_[1]] != z:
                join(open_.pop(), z)
                continue
            u = open_.pop(0); v = open_.pop(0)
            join(u, v)
        open_.append(z)
    assert len(open_) == 2 and partner[open_[0]] == open_[1]
    free, links = set(E), []
    for i, j in sorted(pairs, key=lambda t: t[1] - t[0]):
        L = link(ports[i], ports[j], J, pos, free)
        assert L is not None, 'no link'
        assert not set(L) & Om, 'link meets Omega'
        free -= set(L[1:-1])
        links.append(L)
    G = nx.Graph()
    a, b = open_
    for z in free | {a, b}:
        for dx, dy in DIR:
            w = (z[0] + dx, z[1] + dy)
            if w in free:
                G.add_edge(z, w)
    G.add_edges_from([('s', a), ('s', b)] + [('t', z) for z in Om])
    ex = [P[1:-1] for P in nx.node_disjoint_paths(G, 's', 't', cutoff=2)]
    assert len(ex) == 2, 'no two paths to Omega'
    ex = [P[:next(i for i, z in enumerate(P) if z in Om) + 1] for P in ex]
    return ports, pairs, links, ex


def check(pieces, links, ex, x0, x1):
    H = nx.Graph()
    for P in pieces + links + ex:
        for u, v in zip(P, P[1:]):
            assert not H.has_edge(u, v)
            H.add_edge(u, v)
    comp = list(nx.connected_components(H))
    deg = dict(H.degree())
    assert len(comp) == 2 and max(deg.values()) == 2
    e = {z for z in deg if deg[z] == 1}
    assert e == {x0, x1} | {P[-1] for P in ex}
    assert all((x0 in c) != (x1 in c) for c in comp)
    assert sum(len(P) for P in pieces) + sum(len(L) - 2 for L in links) + sum(len(P) - 1 for P in ex) == len(H)


def test_A(rng):
    K = rng.choice([40, 44, 45, 52])
    T = 14
    depth = lambda z: min(z[0], z[1], K - 1 - z[0], K - 1 - z[1])
    J = octagon(K)
    pos = {z: i for i, z in enumerate(J)}
    assert len(pos) == len(J)
    inside = {(x, y) for x in range(1, K - 1) for y in range(1, K - 1)
              if min(x + y, K - 1 - x + y, x + K - 1 - y, 2 * K - 2 - x - y) > 8}
    s = backbite(list(range(-6, K + 6)), list(range(-6, K + 6)), rng.choice([0, 30, 300, 2500]), rng)
    if rng.random() < .5:
        s = [(y, x) for x, y in s]
    s = thin(s, rng.choice([0, 0, 20, 100]), rng)
    i, j = sorted((rng.randrange(len(s) // 3), rng.randrange(2 * len(s) // 3, len(s))))
    s = s[i:j + 1]
    while s and (s[0] in inside or s[0] in pos):
        s.pop(0)
    if len(s) < 5 or not any(z in inside for z in s):
        return None
    blocks, cur = [], []
    for z in s + [None]:
        if z is None or z in inside:
            if cur:
                blocks.append(cur)
            cur = []
        else:
            cur.append(z)
    pieces = [b for b in blocks if any(z not in pos for z in b)]
    assert pieces[0][0] == s[0]
    if len(pieces) < 2:
        return None
    other = {}
    for b in pieces[1:-1]:
        other[b[0]] = b[-1]; other[b[-1]] = b[0]
    p, q = pieces[0][-1], pieces[-1][0]
    other[p] = q; other[q] = p                                 # formal edge
    assert all(z in pos for z in other)
    ring = {z for z in inside if depth(z) <= T}
    ports, pairs, links, ex = connect(J, pos, other, ring, {z for z in ring if depth(z) == T}, rng)
    assert all(depth(z) <= 8 for L in links for z in L)
    check(pieces, links, ex, s[0], pieces[-1][-1])
    return len(ports), sum(j > i + 1 for i, j in pairs)


def circuit(sites, cost, steps, c, S0):
    """a cheapest closed curve through the given sites around c, that surrounds S0 (counterclockwise)"""
    best = None
    ray = [(x, c[1]) for x in range(c[0] + S0 + 1, c[0] + 200) if (x, c[1]) in sites]
    cut = lambda v, w: (v[1] < c[1]) - (w[1] < c[1]) if v[0] > c[0] and w[0] > c[0] else 0       # +1: crosses the ray upwards
    for v0 in ray:
        dist, pre, heap = {(v0, 0): 0}, {}, [(0, v0, 0)]
        while heap:
            d0, v, k = heapq.heappop(heap)
            if d0 > dist[(v, k)] or (best and d0 >= best[0]):
                continue
            if (v, k) == (v0, 1):
                P, z = [], (v0, 1)
                while z != (v0, 0):
                    P.append(z[0]); z = pre[z]
                best = (d0, P[::-1])
                break
            for dx, dy in steps:
                w = (v[0] + dx, v[1] + dy)
                if w not in sites:
                    continue
                kk = k + cut(v, w)
                if kk not in (0, 1):
                    continue
                nd = d0 + cost(w)
                if nd < dist.get((w, kk), 1e18):
                    dist[(w, kk)] = nd; pre[(w, kk)] = (v, k)
                    heapq.heappush(heap, (nd, w, kk))
    return best and best[1]


def test_B(rng):
    n, S0 = 105, rng.choice([8, 11, 14, 17])
    p = rng.choice([.72, .76, .8, .85, .9, 1])
    c = (n // 2, n // 2)
    grid = {(x, y) for x in range(n) for y in range(n)}
    op = {z for z in grid if rng.random() < p}
    out = {z for z in grid if max(abs(z[0] - c[0]), abs(z[1] - c[1])) > S0}
    J = circuit(out, lambda z: 1 if z in op else 1e-4, STAR, c, S0)
    pos = {z: i for i, z in enumerate(J)}
    assert len(pos) == len(J)
    T = [z for z in J if z in op]
    # the outside of J: J passes between *-neighbours in the interior of unit squares
    star_edges = {frozenset((J[i - 1], J[i])) for i in range(len(J))}
    comp, stack = {(0, 0)}, [(0, 0)]
    while stack:
        v = stack.pop()
        for dx, dy in DIR:
            w = (v[0] + dx, v[1] + dy)
            if w in grid and w not in comp and w not in pos:
                comp.add(w); stack.append(w)
    dist, heap = {z: int(z in op) for z in J}, [(int(z in op), z) for z in J]
    heapq.heapify(heap)
    while heap:
        d0, v = heapq.heappop(heap)
        if d0 > dist[v]:
            continue
        for dx, dy in STAR:
            w = (v[0] + dx, v[1] + dy)
            if w in comp and d0 + (w in op) < dist.get(w, 1e9):
                if dx and dy and frozenset(((v[0] + dx, v[1]), (v[0], v[1] + dy))) in star_edges:
                    continue
                dist[w] = d0 + (w in op)
                heapq.heappush(heap, (dist[w], w))
    far = {z for z in comp & op if dist.get(z, 0) >= 10}
    Om = circuit(far, lambda z: 1, DIR, c, S0)
    if len(T) < 10 or Om is None:
        return None
    J.reverse()                                                # now the outside is on the left
    pos = {z: i for i, z in enumerate(J)}
    k = rng.choice([1, 2, 3, len(T) // 4, len(T) // 2, len(T) // 2])
    P = rng.sample(T, 2 * max(1, k))
    other = {}
    for u, v in zip(P[::2], P[1::2]):
        other[u] = v; other[v] = u
    ports, pairs, links, ex = connect(J, pos, other, comp & op, set(Om), rng)
    pieces = [[u, ('piece', u, v), v] for u, v in zip(P[::2], P[1::2])]
    u, v = P[:2]                                               # the first pair plays the role of the formal edge
    pieces = pieces[1:] + [['x0', u], ['x1', v]]
    check(pieces, links, ex, 'x0', 'x1')
    return len(ports), sum(j > i + 1 for i, j in pairs), sum(len(L) for L in links)


if __name__ == '__main__':
    seed = int(sys.argv[1]) if len(sys.argv) > 1 else 1
    nA = int(sys.argv[2]) if len(sys.argv) > 2 else 250
    nB = int(sys.argv[3]) if len(sys.argv) > 3 else 100
    rng = random.Random(seed)
    A = [test_A(rng) for _ in range(nA)]
    A = [r for r in A if r]
    if A:
        print('A, seed %d: %d paths, up to %d ports, %d pairs that contain other pairs, no failure'
              % (seed, len(A), max(r[0] for r in A), sum(r[1] for r in A)), flush=True)
    B = [test_B(rng) for _ in range(nB)]
    B = [r for r in B if r]
    if B:
        print('B, seed %d: %d configurations (%d without a suitable Omega), up to %d ports, %d pairs that contain other pairs, no failure'
              % (seed, len(B), nB - len(B), max(r[0] for r in B), sum(r[1] for r in B)), flush=True)

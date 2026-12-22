# Curated by Paata Ivanisvili
"""Test of Proposition 6.1 for squares with cut corners (Lemma 6.2, Theorem 6.3).  Evidence only.

Random dense self-avoiding paths s in a box around the square Q = {0,...,K-1}^2 are cut along the octagon J_Q.  The program forms the
pairs of ports as in Section 6.2, takes for each pair the open path next to J, looks for the two paths to Omega_Q (here the sites of
depth T), and checks the final path: self-avoiding, all pieces, the same steps, sites as claimed.
usage: python3 links_check.py [seed] [number]
"""
import random
import sys

import networkx as nx

DIR = [(1, 0), (0, 1), (-1, 0), (0, -1)]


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


def next_to(x, y, toward, free):
    """path from x to y through free sites that keeps as far to the right as possible; toward = next site of J after x"""
    d = (toward[0] - x[0], toward[1] - x[1])
    first = [t for t in range(4) if d[0] * DIR[t][0] + d[1] * DIR[t][1] > 0]
    start = first[0] if len(first) == 1 else (first[1] if first == [0, 3] else first[0])
    seen, path = {x}, [(x, iter([(start + t) % 4 for t in range(4)]))]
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


def run(K, T, s, J, pos, inside, rng):
    depth = lambda z: min(z[0], z[1], K - 1 - z[0], K - 1 - z[1])
    blocks, cur = [], []
    for z in s:
        if z in inside:
            if cur:
                blocks.append(cur)
            cur = []
        else:
            cur.append(z)
    if cur:
        blocks.append(cur)
    pieces = [b for b in blocks if any(z not in pos for z in b)]
    assert s[0] not in inside and pieces[0][0] == s[0]
    if len(pieces) < 2:
        return None
    x0, x1 = s[0], pieces[-1][-1]
    ends = [(b[0], b[-1]) for b in pieces]
    other = {}
    for i, (u, v) in enumerate(ends):
        u = None if i == 0 else u
        v = None if i == len(ends) - 1 else v
        for t in (u, v):
            assert t is None or t in pos
        if u is not None and v is not None:
            other[u] = v; other[v] = u
    p, q = ends[0][1], ends[-1][0]
    other[p] = q; other[q] = p                                # formal edge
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
    free = {z for z in inside if depth(z) <= T}
    links = []
    for i, j in sorted(pairs, key=lambda t: t[1] - t[0]):
        u, v = ports[i], ports[j]
        L = next_to(u, v, J[(pos[u] + 1) % len(J)], free)
        assert L is not None, 'no link'
        free -= set(L[1:-1])
        links.append(L)
        assert all(depth(z) <= 8 for z in L)
    G = nx.Graph()
    a, b = open_
    for z in free | {a, b}:
        for dx, dy in DIR:
            w = (z[0] + dx, z[1] + dy)
            if w in free and (z in free or w in free):
                G.add_edge(z, w)
    om = [z for z in free if depth(z) == T]
    G.add_edges_from([('s', a), ('s', b)] + [('t', z) for z in om])
    ex = [P[1:-1] for P in nx.node_disjoint_paths(G, 's', 't', cutoff=2)]
    assert len(ex) == 2, 'no two paths to Omega'
    ex = [P[:next(i for i, z in enumerate(P) if depth(z) == T) + 1] for P in ex]
    E = nx.Graph()
    for P in pieces + links + ex:
        for u, v in zip(P, P[1:]):
            assert abs(u[0] - v[0]) + abs(u[1] - v[1]) == 1 and not E.has_edge(u, v)
            E.add_edge(u, v)
    comp = list(nx.connected_components(E))
    deg = dict(E.degree())
    assert len(comp) == 2 and max(deg.values()) == 2
    e = {z for z in deg if deg[z] == 1}
    assert e == {x0, x1} | {P[-1] for P in ex}
    assert all((x0 in c) != (x1 in c) for c in comp)
    assert sum(len(P) for P in pieces) + sum(len(L) - 2 for L in links) + sum(len(P) - 1 for P in ex) == len(E)
    return len(ports), len([1 for i, j in pairs if j > i + 1])


if __name__ == '__main__':
    seed = int(sys.argv[1]) if len(sys.argv) > 1 else 1
    number = int(sys.argv[2]) if len(sys.argv) > 2 else 300
    rng = random.Random(seed)
    stat, skipped = [], 0
    for t in range(number):
        K = rng.choice([40, 44, 45, 52])
        T = 14
        J = octagon(K)
        pos = {z: i for i, z in enumerate(J)}
        assert len(pos) == len(J) and all(max(abs(u[0] - v[0]), abs(u[1] - v[1])) == 1 for u, v in zip(J, J[1:] + J[:1]))
        inside = {(x, y) for x in range(1, K - 1) for y in range(1, K - 1)
                  if min(x + y, K - 1 - x + y, x + K - 1 - y, 2 * K - 2 - x - y) > 8}
        xs, ys = list(range(-6, K + 6)), list(range(-6, K + 6))
        s = backbite(xs, ys, rng.choice([0, 30, 300, 2500]), rng)
        if rng.random() < .5:
            s = [(y, x) for x, y in s]
        s = thin(s, rng.choice([0, 0, 20, 100]), rng)
        i, j = sorted((rng.randrange(len(s) // 3), rng.randrange(2 * len(s) // 3, len(s))))
        s = s[i:j + 1]
        while s and (s[0] in inside or s[0] in pos):
            s.pop(0)
        if len(s) < 5 or not any(z in inside for z in s):
            skipped += 1; continue
        r = run(K, T, s, J, pos, inside, rng)
        if r is None:
            skipped += 1
        else:
            stat.append(r)
    print('seed %d: %d paths (%d skipped), up to %d ports, %d pairs that contain other pairs, no failure'
          % (seed, len(stat), skipped, max(r[0] for r in stat), sum(r[1] for r in stat)))

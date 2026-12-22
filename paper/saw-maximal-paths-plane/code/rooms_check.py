# Curated by Paata Ivanisvili
"""Tests of Lemma 4.1 (closed path with rooms, d = 2, 3, 4), Lemma 6.4 (path H in a square), and Lemma 9.1 (entrances).  Evidence only."""
import itertools
import random

import networkx as nx

U = [(0, 0), (1, 0), (2, 0), (3, 0), (4, 0), (4, 1), (3, 1), (2, 1), (2, 2), (3, 2), (4, 2), (5, 2), (6, 2), (7, 2),
     (8, 2), (9, 2), (10, 2), (10, 1), (9, 1), (8, 1), (8, 0), (9, 0), (10, 0), (11, 0), (12, 0)]
ROOMS = (((3, 1), (1, 0), (2, 0), (5, 2), (4, 2)), ((9, 1), (7, 2), (8, 2), (11, 0), (10, 0)))      # centre, w, d, w', d'


def is_path(p, closed=False):
    q = list(zip(p, p[1:])) + ([(p[-1], p[0])] if closed else [])
    return len(set(p)) == len(p) and all(sum(abs(a - b) for a, b in zip(u, v)) == 1 for u, v in q)


def add(x, y):
    return tuple(a + b for a, b in zip(x, y))


def check_rooms(Z, rooms, inside, d):
    S, used = set(Z), set()
    for centre, w, a, w2, a2 in rooms:
        N = {add(centre, t) for t in itertools.product(range(-2, 3), range(-2, 3), *[range(-1, 2)] * (d - 2))}
        B = {add(centre, t + (0,) * (d - 2)) for t in itertools.product(range(-1, 2), repeat=2)}
        assert not N & used and all(inside(x) for x in N)
        used |= N
        assert S & N == B | {w, w2} and {a, a2} <= B
        assert abs(a[0] - a2[0]) == abs(a[1] - a2[1]) == 2 and a[2:] == a2[2:]
        for u, v in ((w, a), (w2, a2)):
            assert [x for x in B if sum(abs(p - q) for p, q in zip(x, u)) == 1] == [v]


def lemma41(d, K, rng):
    inside = lambda x: all(0 <= t < K for t in x)
    g = (K - 7) // 12
    vals = [t for t in range(4, K - 4) if t % 3 == 0]
    G = [()]
    for _ in range(d - 2):                              # a path through the grid
        G = [y + (t,) for i, y in enumerate(G) for t in (vals if i % 2 == 0 else vals[::-1])]
    S, rooms = [], []
    for j, y in enumerate(G):
        p = []
        for i in range(2 * g):
            h = 4 + 6 * i
            row = [(3 + 12 * k + a, h + b) + y for k in range(g) for a, b in U[:-1]] + [(3 + 12 * g, h) + y]
            for k in range(g):
                for r in ROOMS:
                    rooms.append(tuple((3 + 12 * k + a, h + b) + y for a, b in r))
            if i % 2:
                row.reverse()
            if i:
                x1 = row[0][0]
                p += [(x1, h - 6 + t) + y for t in range(1, 6)]
            p += row
        if j % 2:
            p.reverse()
        if S:
            a, b = S[-1], p[0]
            c = next(i for i in range(d) if a[i] != b[i])
            s = 1 if b[c] > a[c] else -1
            S += [a[:c] + (a[c] + s * t,) + a[c + 1:] for t in (1, 2)]
        S += p
    assert is_path(S) and S[0][0] == S[-1][0] == 3
    sites = set(S)
    for centre, *_ in rooms:
        sites |= {add(centre, t) for t in itertools.product((-2, 2), (-2, 2), *[(-1, 1)] * (d - 2))}
    lo = [min(x[i] for x in sites) for i in range(d)]
    hi = [max(x[i] for x in sites) for i in range(d)]
    assert min(lo) >= 3 and max(hi) <= K - 4
    out = [x for x in itertools.product(range(K), repeat=d) if any(not lo[i] <= x[i] <= hi[i] for i in range(d))]
    os = set(out)
    Q = nx.Graph()
    for x in out:
        for i in range(d):
            y = x[:i] + (x[i] + 1,) + x[i + 1:]
            if y in os:
                Q.add_edge(x, y)
    assert nx.is_biconnected(Q)
    boundary = [x for x in out if min(x) == 0 or max(x) == K - 1]
    while True:
        g1 = rng.choice(boundary)
        c = [y for y in Q[g1] if min(y) == 0 or max(y) == K - 1]
        if c:
            g2 = rng.choice(c)
            break
    h = [(2,) + S[0][1:], (2,) + S[-1][1:]]
    Q.add_edges_from([('s', g1), ('s', g2), ('t', h[0]), ('t', h[1])])
    P = [p[1:-1] for p in nx.node_disjoint_paths(Q, 's', 't', cutoff=2)]
    a = next(p for p in P if p[-1] == h[0]); b = next(p for p in P if p[-1] == h[1])
    Z = a + S + b[::-1]
    assert is_path(Z, True) and {Z[0], Z[-1]} == {g1, g2} and all(map(inside, Z))
    check_rooms(Z, rooms, inside, d)
    return len(rooms), len(Z)


def lemma64(n1, K):
    m, g = K // 2, (K - 43) // 12
    y = [21 + 6 * i for i in range(2 * g)]
    H, rooms = [(20, t) for t in range(m, 20, -1)] + [(21, 21)], []
    for i in range(2 * g):
        if i < n1:
            row = [(22 + 12 * k + a, y[i] + b) for k in range(g) for a, b in U[:-1]] + [(12 * g + 22, y[i])]
            rooms += [tuple((22 + 12 * k + a, y[i] + b) for a, b in r) for k in range(g) for r in ROOMS]
        else:
            row = [(22, y[i])]
            for j, x in enumerate(range(23, 12 * g + 21)):
                col = [(x, y[i] + t) for t in range(6)]
                row += col if j % 2 == 0 else col[::-1]
            row += [(12 * g + 21, y[i]), (12 * g + 22, y[i])]
        if i % 2:
            row.reverse()
        if i:
            H += [(row[0][0], y[i] - 6 + t) for t in range(1, 6)]
        H += row
    H += [(21, y[-1])] + [(20, t) for t in range(y[-1], m, -1)]
    inside = lambda x: all(20 <= t <= K - 21 for t in x)
    assert is_path(H) and H[0] == (20, m) and H[-1] == (20, m + 1) and all(map(inside, H))
    check_rooms(H, rooms, inside, 2)
    assert 7 * len(rooms) >= n1 * K and len(H) >= K * K - 120 * n1 * K
    return len(rooms), len(H)


def lemma91():
    """all xi = (a,b), a >= b >= 0, 100 <= rho < 140: the sites that the proof calls free"""
    count = 0
    for a in range(70, 141):
        for b in range(0, a + 1):
            if not 10000 <= a * a + b * b < 19600:
                continue
            count += 1
            free = lambda x, y: x * x + y * y - 2 * a * x - 2 * b * y < 0
            nbs = lambda x, y: ((x + 1, y), (x - 1, y), (x, y + 1), (x, y - 1))
            l1 = [(k, 0) for k in range(1, a + 1)] + [(a, l) for l in range(1, b + 1)]
            assert all(free(*z) for z in l1) and free(2, 0) and free(1, 1)
            assert all(free(*w) for z in l1[1:] for w in nbs(*z))
            assert free(1, -1) == (a - b >= 2)
            if a - b <= 1:
                l2 = [(0, k) for k in range(1, b + 1)] + [(l, b) for l in range(1, a + 1)]
                assert all(free(*z) for z in l2) and free(0, 2) and free(1, 1)
                assert all(free(*w) for z in l2[1:] for w in nbs(*z))
                assert free(1, 0) and free(0, 1) and free(2, -1) and free(-1, 2)
    return count


if __name__ == '__main__':
    rng = random.Random(3)
    for d, Ks in ((2, range(31, 120)), (3, range(31, 47)), (4, (31, 33))):
        res = [lemma41(d, K, rng) for K in Ks]
        print('Lemma 4.1: d = %d, sides %d..%d, up to %d rooms: closed paths with all properties' % (d, min(Ks), max(Ks), max(r[0] for r in res)), flush=True)
    res = [lemma64(n1, K) for n1 in (1, 2, 5) for K in list(range(500, 560)) + [777, 1000, 1500]]
    print('Lemma 6.4: n_1 = 1, 2, 5, K = 500..559, 777, 1000, 1500: H, the rooms and the two bounds are correct')
    print('Lemma 9.1: %d positions of xi with 100 <= rho < 140: all sites that the proof calls free are free' % lemma91())

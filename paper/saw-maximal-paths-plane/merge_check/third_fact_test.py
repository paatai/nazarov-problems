# Curated by Paata Ivanisvili
"""Section 6.3, third fact on the set N, in the form with the closure of N.  Evidence only.

One step of the construction in a rectangle: the disc is [0,W]x[0,H], J is its boundary (the curve runs in the boundary squares), x and y are two
ports on J, f and f' are the arcs between them, Omega is an open closed path in the middle.  Curves pass through unit squares and through sites.
For random open sites with the first two facts the program checks
 (T) if the closed set  closure(N) u closure(f)  separates Omega from f', then it contains a separating closed curve with at most one open inner site;
 (L) if it does not separate, then the edges between N and the component V of Omega form a simple path from x to y whose inner sites are open and lie
     in the interior.
usage: python3 third_fact_test.py seed number"""
import random
import sys
from collections import deque


def run(rng, stat):
    W, H = rng.randrange(9, 17), rng.randrange(9, 17)
    r = rng.choice([1, 2])
    cx, cy = rng.randrange(3, W - 3 - r + 1), rng.randrange(3, H - 3 - r + 1)
    Om = {(i, j) for i in range(cx, cx + r + 1) for j in range(cy, cy + r + 1) if i in (cx, cx + r) or j in (cy, cy + r)}
    hole = {(i, j) for i in range(cx, cx + r) for j in range(cy, cy + r)}                     # squares inside of Omega
    bd = [(i, 0) for i in range(W)] + [(W, j) for j in range(H)] + [(i, H) for i in range(W, 0, -1)] + [(0, j) for j in range(H, 0, -1)]
    L = len(bd)
    x0 = cx                                                                                    # the cut: x = x0 + 1/4 from Omega to the upper side
    top = bd.index((x0 + 1, H))                                                                # J segment top -> top+1 is crossed by the cut
    n = rng.randrange(1, L - 2)
    s = (top + 1 + rng.randrange(0, L - 1 - n)) % L                                            # x = bd[s], y = bd[s+n]; f between them, f' contains the cut segment
    xs, fs, ys = bd[s], {bd[(s + k) % L] for k in range(1, n)}, bd[(s + n) % L]
    f2 = {bd[(s + k) % L] for k in range(n + 1, L)}
    p = rng.choice([.05, .1, .2, .3, .45, .55, .65, .75, .85])
    op = {(i, j) for i in range(1, W) for j in range(1, H) if (i, j) in Om or rng.random() < p}
    inner = lambda v: 0 < v[0] < W and 0 < v[1] < H
    if rng.random() < .8:                                                                      # open collars at Omega and f', and an open path between them
        near = lambda v, S: any(max(abs(v[0] - a), abs(v[1] - b)) <= 1 for a, b in S)
        keep = 1 if rng.random() < .7 else .9
        for v in [(i, j) for i in range(1, W) for j in range(1, H)]:
            if near(v, Om) or near(v, f2 | {xs, ys}):
                if rng.random() < keep:
                    op.add(v)
        if rng.random() < .8:
            z = (rng.randrange(cx, cx + r + 1), cy + r)
            while inner(z):
                op.add(z)
                z = rng.choice([(z[0], z[1] + 1)] * 3 + [(z[0] + 1, z[1]), (z[0] - 1, z[1])])
    sq = {(i, j) for i in range(W) for j in range(H)} - hole
    cor = lambda q: ((q[0], q[1]), (q[0] + 1, q[1]), (q[0], q[1] + 1), (q[0] + 1, q[1] + 1))
    aro = lambda v: [q for q in ((v[0] - 1, v[1] - 1), (v[0], v[1] - 1), (v[0] - 1, v[1]), (v[0], v[1])) if q in sq]
    N = {q for q in sq if any(c in fs for c in cor(q))}
    if n == 1:
        N = {q for q in sq if xs in cor(q) and ys in cor(q)}
        if len(N) != 1:
            return
    Q = deque(N)
    while Q:
        q = Q.popleft()
        for c in cor(q):
            if inner(c) and c not in op:
                for t in aro(c):
                    if t not in N:
                        N.add(t); Q.append(t)
    if any(c in f2 or c in Om for q in N for c in cor(q)):
        stat['facts 1 or 2 fail'] += 1
        return
    # the component V of Omega in the complement of closure(N) u closure(f): squares outside of N, joined by common inner edges
    V = {q for c in Om for q in aro(c)}
    Q = deque(V)
    while Q:
        q = Q.popleft()
        for t in ((q[0] + 1, q[1]), (q[0] - 1, q[1]), (q[0], q[1] + 1), (q[0], q[1] - 1)):
            if t in sq and t not in N and t not in V:
                V.add(t); Q.append(t)
    near2 = {q for q in sq if any(c in f2 for c in cor(q))} or {(x0, H - 1)}
    sep = not (V & near2)

    def cheapest(squares):
        """smallest number of open inner sites on a closed curve through the given squares, inner sites and points of closure(f) that separates
        Omega from f' (it crosses the cut an odd number of times); None if there is none"""
        best = None
        fbar = fs | {xs, ys}
        F = 'F'
        def steps(v):
            if v == F:
                for c in fbar:
                    for q in aro(c):
                        if q in squares:
                            yield q, int(q[0] == x0 and q[1] >= cy + r and c[0] == x0), 0
            elif v[0] == 's':
                c = v[1]
                for q in aro(c):
                    if q in squares:
                        yield q, int(q[0] == x0 and q[1] >= cy + r and c[0] == x0), 0
            else:
                for c in cor(v):
                    k = int(v[0] == x0 and v[1] >= cy + r and c[0] == x0)
                    if c in fbar:
                        yield F, k, 0
                    elif inner(c) and c not in Om:
                        yield ('s', c), k, int(c in op)
        starts = [F] + list(squares)
        for v0 in starts:
            dist = {(v0, 0): 0}; D = deque([(v0, 0)])
            while D:
                v, k = D.popleft()
                d = dist[(v, k)]
                if best is not None and d >= best:
                    break
                if (v, k) == (v0, 1):
                    best = d
                    break
                for w, c, cost in steps(v):
                    key = (w, k ^ c)
                    if d + cost < dist.get(key, 10 ** 9):
                        dist[key] = d + cost
                        (D.append if cost else D.appendleft)(key)
            if best == 0:
                return 0
        return best
    if sep:
        m = cheapest(N)
        assert m is not None and m <= 1, ('T fails', m)
        stat['separates, minimum %d' % m] += 1
        return
    stat['does not separate'] += 1
    # (L): the edges between N and V
    E = {}
    for q in N:
        for t, u, v in (((q[0] + 1, q[1]), (q[0] + 1, q[1]), (q[0] + 1, q[1] + 1)), ((q[0] - 1, q[1]), (q[0], q[1]), (q[0], q[1] + 1)),
                        ((q[0], q[1] + 1), (q[0], q[1] + 1), (q[0] + 1, q[1] + 1)), ((q[0], q[1] - 1), (q[0], q[1]), (q[0] + 1, q[1]))):
            if t in V:
                E.setdefault(u, []).append(v); E.setdefault(v, []).append(u)
    assert all(len(E[v]) == (1 if v in (xs, ys) else 2) for v in E) and xs in E and ys in E, 'not a simple path'
    v, prev, path = xs, None, [xs]
    while v != ys:
        w = [t for t in E[v] if t != prev][0]
        prev, v = v, w
        path.append(v)
    assert len(path) == len(E) and all(v in op and inner(v) for v in path[1:-1]), 'path not open'
    stat['link found'] += 1
    stat['longest link'] = max(stat['longest link'], len(path))


if __name__ == '__main__':
    seed, number = int(sys.argv[1]), int(sys.argv[2])
    from collections import Counter
    stat = Counter()
    rng = random.Random(seed)
    for _ in range(number):
        run(rng, stat)
    print('seed %d, %d configurations:' % (seed, number), dict(sorted(stat.items())))

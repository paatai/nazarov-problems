# Curated by Paata Ivanisvili
# Boundary test with a budget.  By (1), H + 2E = n(6-k) - 3.  The boundary vertices are half vertices, and the excess at
# the corners of the triangle and at the boundary vertices is part of E.  So a closed boundary walk (as in
# boundary_walk.py) must have total cost <= n(6-k) - 3, where a boundary vertex with c corners costs 1 + 2(c-2) and a
# corner of the triangle with c corners costs 2(c-1).  For each pair of extreme corners we use the cheapest type that
# contains them; this keeps the test a necessary condition.
import itertools, sys, heapq
from boundary_walk import types, orders, SETS
from pentagon_walk import CLASSES


def min_walk_cost(a):
    k = len(a)
    T1, T3 = types(a, 60), types(a, 180)
    sides = lambda i: ((i - 1) % k, i)
    other = lambda j, i: (j + 1) % k if j == i else j
    def has(m, e, s):
        return m[e] >= 1 and m[s] >= (2 if s == e else 1)
    pair3 = {}
    for m in T3:
        c = sum(m)
        for e in range(k):
            for s in range(k):
                if has(m, e, s):
                    pair3[(e, s)] = min(pair3.get((e, s), 99), 2 * c - 3)
    # corner of the triangle: (cost, next start list) for an incoming end (e, jin)
    def corner_links(e, jin):
        out = []
        for m in T1:
            if m[e] == 0:
                continue
            c = sum(m)
            if c == 1:
                out.append((0, (e, [q for q in sides(e) if q != jin][0])))
            else:
                for s in range(k):
                    if has(m, e, s):
                        out += [(2 * (c - 1), (s, j)) for j in sides(s)]
        return out
    starts = {(s, j) for m in T1 for s in range(k) if m[s] for j in sides(s)}
    best = 99
    for st in starts:
        # Dijkstra over (segment index, current start state)
        dist = {(0, st): 0}
        pq = [(0, 0, st)]
        while pq:
            d, seg, (s, j) = heapq.heappop(pq)
            if d > dist.get((seg, (s, j)), 99) or d >= best:
                continue
            e = other(j, s)
            # end of segment at a corner of the triangle
            for c, nxt in corner_links(e, j):
                nd = d + c
                if seg == 2:
                    if nxt == st:
                        best = min(best, nd)
                elif nd < dist.get((seg + 1, nxt), 99):
                    dist[(seg + 1, nxt)] = nd
                    heapq.heappush(pq, (nd, seg + 1, nxt))
            # boundary vertex
            for s2 in range(k):
                c = pair3.get((e, s2))
                if c is None:
                    continue
                for j2 in sides(s2):
                    nd = d + c
                    if nd < dist.get((seg, (s2, j2)), 99):
                        dist[(seg, (s2, j2))] = nd
                        heapq.heappush(pq, (nd, seg, (s2, j2)))
    # the cost of the corner at the start is counted when the walk returns to it
    return best


if __name__ == '__main__':
    n = int(sys.argv[1]) if len(sys.argv) > 1 else 7
    print('n =', n)
    for name, a in CLASSES + [('III: x = 20 (60/x = 3)', (60, 120, 20, 170, 170)), ('III: x = 30 (other y)', (60, 120, 30, 150, 180 - 30 + 0) if False else (60, 120, 30, 155, 175))]:
        assert sum(a) == 540, a
        bud = n * (6 - 5) - 3
        res = [(o, min_walk_cost(o)) for o in orders(a)]
        ok = [(o, c) for o, c in res if c <= bud]
        print(name, a, '| budget', bud, '| orders within budget:', ok if ok else 'none')
    for k, L in SETS.items():
        for S in L:
            bud = n * (6 - k) - 3
            ok = [(o, c) for o in orders(S) for c in [min_walk_cost(o)] if c <= bud]
            print('exceptional', S, '| budget', bud, '| orders within budget:', ok if ok else 'none')

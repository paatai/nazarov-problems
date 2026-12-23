# Curated by Paata Ivanisvili
# Independent checks of boundary_walk.py and walk_budget.py.
# (1) Known dissections must be accepted, with a walk whose cost is at most the budget n(6-k)-3:
#     triangles 30-60-90 (n = 2: halves of the triangle; n = 6), 30-30-120 (n = 3), 60-60-60 (n = 4),
#     quadrilaterals from the centre to points of the sides (n = 3): kite 60,90,120,90 and 60,100,120,80,
#     trapezoid 60,60,120,120 (n = 3).
# (2) Brute force: enumerate closed walks directly as sequences of (corner, side) moves, without the reachability
#     shortcut, up to a cost bound, and compare the minimal cost with walk_budget.py for all pentagon classes.
import itertools
from boundary_walk import types, orders, possible
from walk_budget import min_walk_cost
from pentagon_walk import CLASSES

known = [((30, 60, 90), 2), ((30, 60, 90), 6), ((30, 30, 120), 3), ((60, 60, 60), 4), ((60, 90, 120, 90), 3),
         ((60, 100, 120, 80), 3), ((60, 60, 120, 120), 3)]
for a, n in known:
    k = len(a)
    bud = n * (6 - k) - 3
    res = [(o, possible(o)[0], min_walk_cost(o)) for o in orders(a)]
    print('known dissection', a, 'n =', n, 'budget', bud, '->', [(o, p, c, c <= bud) for o, p, c in res])


def brute(a, bound):
    k = len(a)
    T1, T3 = types(a, 60), types(a, 180)
    sides = lambda i: ((i - 1) % k, i)
    other = lambda j, i: (j + 1) % k if j == i else j
    best = [99]

    def ok(m, e, s):
        return m[e] >= 1 and m[s] >= (2 if e == s else 1)

    def go(seg, i, j, cost, start):
        """walking along side j from corner i, segment seg"""
        if cost >= best[0] or cost > bound:
            return
        e = other(j, i)
        for m in T1:                      # end of the segment at a corner of the triangle
            if m[e]:
                c = sum(m)
                if c == 1:
                    nxt = [(e, [q for q in sides(e) if q != j][0], 0)]
                else:
                    nxt = [(s, q, 2 * (c - 1)) for s in range(k) if ok(m, e, s) for q in sides(s)]
                for s, q, dc in nxt:
                    if seg == 2:
                        if (s, q) == start and cost + dc <= bound:
                            best[0] = min(best[0], cost + dc)
                    else:
                        go(seg + 1, s, q, cost + dc, start)
        for m in T3:                      # boundary vertex
            if m[e]:
                c = sum(m)
                for s in range(k):
                    if ok(m, e, s):
                        for q in sides(s):
                            go(seg, s, q, cost + 2 * c - 3, start)

    for m in T1:
        for s in range(k):
            if m[s]:
                for q in sides(s):
                    go(0, s, q, 0, (s, q))
    return best[0]


if __name__ == '__main__':
    bad = 0
    for name, a in CLASSES:
        for o in orders(a):
            c1 = min_walk_cost(o)
            c2 = brute(o, 9)
            c1b = c1 if c1 <= 9 else 99
            if c1b != c2:
                bad += 1
                print('MISMATCH', name, o, c1, c2)
        print(name, [(o, min_walk_cost(o)) for o in orders(a) if min_walk_cost(o) < 99], flush=True)
    print('mismatches between the two programs (costs up to 9):', bad)

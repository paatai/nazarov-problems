# Curated by Paata Ivanisvili
"""Hostile audit A: the counting step of section 7 (Steps 4 and 5) as an abstract problem (evidence only, not part of any proof).

Cells = points of an N x N grid; every cell Q has an arrow to a neighbouring cell (or out of the grid) and a number a_Q > 0;
along every path of arrows sum 1/a_Q <= H.  Step 5 claims sum a_Q >= c N^2 log N / H.
For a fixed forest of arrows the minimum of H * sum a_Q is computed exactly by the recursion M(node) = (1 + sqrt(sum_children M))^2,
because min_x [1/x + M'/(h-x)] = (1+sqrt(M'))^2/h.
Forests tried: comb, rows, shortest way out, random trees, and a hierarchical (dyadic) tree.
Printed: M/(N^2 log N) and, for the hierarchical tree, also M/(N^2 log^2 N).
Outcome: no forest violates Step 5.  For every fixed forest type M/(N^2 log N) grows, and for the hierarchical tree M is of order
N^2 log^2 N; this agrees with the stronger count (log K)^2 of Remark R1 in audit_hostile_A.md and shows that it is sharp for the
abstract problem.
"""
import sys
from math import log, sqrt
import random
sys.setrecursionlimit(10**7)


def cost(N, parent):
    kids = {}
    roots = []
    for q, p in parent.items():
        if p is None:
            roots.append(q)
        else:
            kids.setdefault(p, []).append(q)
    order = []
    st = list(roots)
    while st:
        q = st.pop()
        order.append(q)
        st.extend(kids.get(q, []))
    assert len(order) == N*N, "not a forest"
    M = {}
    for q in reversed(order):
        M[q] = (1+sqrt(sum(M[k] for k in kids.get(q, []))))**2
    return sum(M[r] for r in roots)


def comb(N):
    # teeth along rows, spine along column 0
    return {(i, j): ((i, j-1) if j > 0 else ((i-1, 0) if i > 0 else None)) for i in range(N) for j in range(N)}


def rows_out(N):
    return {(i, j): ((i, j-1) if j > 0 else None) for i in range(N) for j in range(N)}


def bfs_boundary(N):
    # shortest way out of the square
    par = {}
    for i in range(N):
        for j in range(N):
            d = min((i, (i-1, j)), (N-1-i, (i+1, j)), (j, (i, j-1)), (N-1-j, (i, j+1)), key=lambda t: t[0])
            par[(i, j)] = d[1] if d[0] > 0 else None
    return par


def random_tree(N, seed):
    rnd = random.Random(seed)
    par = {(0, 0): None}
    act = [(0, 0)]
    while act:
        k = rnd.randrange(len(act)) if rnd.random() < .5 else len(act)-1
        i, j = act[k]
        nb = [(a, b) for a, b in ((i+1, j), (i-1, j), (i, j+1), (i, j-1)) if 0 <= a < N and 0 <= b < N and (a, b) not in par]
        if not nb:
            act.pop(k)
            continue
        q = rnd.choice(nb)
        par[q] = (i, j)
        act.append(q)
    return par


def hierarchical(m):
    # N = 2^m: a dyadic square drains to its lower left corner; the corners of the four children are joined along straight lines,
    # and a path that meets an already drained cell stops there
    N = 2**m
    par = {(0, 0): None}
    for lev in range(m, 0, -1):
        s = 2**lev
        h = s//2
        for x in range(0, N, s):
            for y in range(0, N, s):
                for (cx, cy), step in (((x+h, y), (-1, 0)), ((x, y+h), (0, -1)), ((x+h, y+h), (-1, 0))):
                    q = (cx, cy)
                    while q not in par:
                        p = (q[0]+step[0], q[1]+step[1])
                        par[q] = p
                        q = p
    return par


if __name__ == '__main__':
    print(f"{'N':>5} {'comb':>10} {'rows out':>10} {'shortest':>10} {'random':>10} {'hierarchical':>13} {'hier./log N':>12}")
    for m in range(3, 11):
        N = 2**m
        f = lambda par: cost(N, par)/(N*N*log(N))
        rt = min(f(random_tree(N, s)) for s in range(3)) if m <= 8 else float('nan')
        print(f"{N:5d} {f(comb(N)):10.3f} {f(rows_out(N)):10.3f} {f(bfs_boundary(N)):10.3f} {rt:10.3f} {f(hierarchical(m)):13.3f} {f(hierarchical(m))/log(N):12.3f}")

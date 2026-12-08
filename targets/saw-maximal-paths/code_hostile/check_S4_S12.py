"""Exhaustive checks (d = 2, all SAWs with n <= 12 steps) of
 S4: conflict-graph degree <= 2d = 4; switching all of a greedy colour class keeps a SAW; |B'| >= |B|/5;
 S12: combs are SAWs with all turns closed and there are F_n of them; also counts all SAWs whose turns are all closed.
Run: python3 check_S4_S12.py
"""
from saw_tools import Grid, enumerate_saws, turns, is_saw


def check_S4(p):
    fr = [(k, y, ys) for (k, y, ys, f) in turns(p) if f]
    m = len(fr)
    adj = [set() for _ in range(m)]
    for i in range(m):
        for j in range(i + 1, m):
            if abs(fr[i][0] - fr[j][0]) == 1 or fr[i][2] == fr[j][2]:
                adj[i].add(j); adj[j].add(i)
    maxdeg = max((len(a) for a in adj), default=0)
    col = [-1] * m
    for i in range(m):
        used = {col[j] for j in adj[i] if col[j] >= 0}
        c = 0
        while c in used:
            c += 1
        col[i] = c
    ok = True
    best = 0
    for c in set(col):
        cls = [fr[i] for i in range(m) if col[i] == c]
        best = max(best, len(cls))
        sw = {k: ys for (k, y, ys) in cls}
        q = [sw.get(i, z) for i, z in enumerate(p)]
        ok &= is_saw(q) and q[0] == (0, 0)
    return maxdeg, ok, (5 * best >= m), max(col, default=-1) + 1


def comb(a):
    p = [(0, 0)]
    v = 1
    for i, ai in enumerate(a):
        for _ in range(ai):
            p.append((p[-1][0], p[-1][1] + v))
        if i < len(a) - 1:
            p.append((p[-1][0] + 1, p[-1][1]))
            v = -v
    return p


def compositions(total, parts):
    if parts == 1:
        if total >= 1:
            yield (total,)
        return
    for first in range(1, total - parts + 2):
        for rest in compositions(total - first, parts - 1):
            yield (first,) + rest


fib = [0, 1, 1]
for i in range(3, 40):
    fib.append(fib[-1] + fib[-2])

for n in range(1, 13):
    g = Grid(n + 1)
    P = enumerate_saws(n, g)
    worst, allok, ratio_ok, maxcol = 0, True, True, 0
    allclosed = 0
    for r in P:
        p = [g.xy(i) for i in r]
        d, ok, rok, nc = check_S4(p)
        worst = max(worst, d); allok &= ok; ratio_ok &= rok; maxcol = max(maxcol, nc)
        if all(not f for (_, _, _, f) in turns(p)):
            allclosed += 1
    combs = set()
    for m in range(1, n + 2):
        for a in compositions(n - m + 1, m):
            c = comb(a)
            assert len(c) == n + 1 and is_saw(c), (n, a)
            assert all(not f for (_, _, _, f) in turns(c)), ("open turn", a)
            combs.add(tuple(c))
    print(f"n={n:2d} #SAW={len(P):6d} S4: maxdeg={worst} (<=4) colours<={maxcol} switch-ok={allok} |B'|>=|B|/5:{ratio_ok}"
          f" | S12: #combs={len(combs)} F_n={fib[n]} | all-turns-closed SAWs={allclosed} (x8 symm. incl.)")

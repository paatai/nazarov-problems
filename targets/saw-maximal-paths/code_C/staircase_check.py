"""Independent brute-force check (all subsets of internal edges) for 3x3 and 3x4 boxes in the staircase path."""
from itertools import combinations
from staircase import staircase_path
from local_moves import neighbors, path_edges

def brute(pi, B):
    B = set(B); E = set(path_edges(pi))
    outside = [tuple(e) for e in E if not all(v in B for v in e)]
    cand = sorted({tuple(sorted((v, w))) for v in B for w in neighbors(v) if w in B})
    n_in = sum(1 for e in E if all(v in B for v in e))
    good = 0
    for F in combinations(cand, n_in):
        adj = {}
        for a, b in outside + list(F):
            adj.setdefault(a, []).append(b); adj.setdefault(b, []).append(a)
        if any(len(ws) > 2 for ws in adj.values()): continue
        prev, cur, seen = None, pi[0], 1
        while True:
            nxt = [w for w in adj.get(cur, []) if w != prev]
            if not nxt or seen > len(pi): break
            prev, cur = cur, nxt[0]; seen += 1
        if seen == len(pi) and cur == pi[-1]: good += 1
    return good

pi = staircase_path(5, 5)
V = set(pi)
res = {}
for (a, b) in [(3, 3), (3, 4), (4, 3)]:
    for x0 in range(-12, 14):
        for y0 in range(-12, 14):
            B = [(x0 + i, y0 + j) for i in range(a) for j in range(b)]
            if not all(v in V for v in B) or pi[0] in B or pi[-1] in B: continue
            g = brute(pi, B)
            res[g] = res.get(g, 0) + 1
print("staircase J=5 M=5, all fully covered 3x3/3x4/4x3 boxes (incl. boundary): number of valid linkages -> count:", res)

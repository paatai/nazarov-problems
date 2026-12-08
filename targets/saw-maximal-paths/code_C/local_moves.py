"""Local re-linkage moves of a self-avoiding path pi in Z^2.

For a window B (a set of sites, all visited by pi, containing neither endpoint of pi),
a *re-linkage* replaces the edges of pi with both ends in B by another edge set inside B
such that the result is again a self-avoiding path with the same vertex set and the same
endpoints (hence the same length).  All edges of pi with at most one end in B are kept.
count_relinks(pi, B) returns the number of edge sets (including pi's own) that work.
"""
import itertools
from collections import defaultdict

def path_edges(pi):
    return [frozenset((pi[t], pi[t + 1])) for t in range(len(pi) - 1)]

def neighbors(v):
    x, y = v
    return [(x + 1, y), (x - 1, y), (x, y + 1), (x, y - 1)]

def count_relinks(pi, B, limit=10**6):
    B = set(B)
    pos = {v: t for t, v in enumerate(pi)}
    if any(v not in pos for v in B):
        return None
    if pi[0] in B or pi[-1] in B:
        return None
    E = set(path_edges(pi))
    inner = [e for e in E if all(v in B for v in e)]
    # required internal degree of each site of B
    need = {}
    for v in B:
        dv = sum(1 for e in E if v in e and all(w in B for w in e))
        need[v] = dv
    cand = []
    for v in B:
        for w in neighbors(v):
            if w in B and v < w:
                cand.append((v, w))
    # outside structure: contract pi minus inner edges into pieces; record pairing of
    # "port sites" (sites of B whose internal need < 2) via outside pieces.
    # Build graph G0 = all pi-edges not inner. Components of G0 restricted ... simpler:
    # simulate: for each candidate inner edge set F, check that (E \ inner) u F is a path.
    outside = E - set(inner)
    adj_out = defaultdict(list)
    for e in outside:
        a, b = tuple(e)
        adj_out[a].append(b); adj_out[b].append(a)
    nsites = len(pi)
    count = 0
    # enumerate edge subsets F of cand with deg_F(v) = need[v] for v in B
    cand.sort()
    inc = defaultdict(list)
    for k, (a, b) in enumerate(cand):
        inc[a].append(k); inc[b].append(k)
    lastk = {v: (max(inc[v]) if inc[v] else -1) for v in B}
    deg = defaultdict(int)
    chosen = []
    res = []
    def rec(k):
        if len(res) >= limit:
            return
        if k == len(cand):
            res.append(list(chosen)); return
        a, b = cand[k]
        if deg[a] < need[a] and deg[b] < need[b]:
            deg[a] += 1; deg[b] += 1; chosen.append(k)
            if all(not (lastk[v] == k and deg[v] != need[v]) for v in (a, b)):
                rec(k + 1)
            deg[a] -= 1; deg[b] -= 1; chosen.pop()
        if all(not (lastk[v] == k and deg[v] != need[v]) for v in (a, b)):
            rec(k + 1)
    for v in B:
        if need[v] > 0 and not inc[v]:
            return 0
    rec(0)
    for F in res:
        adj = defaultdict(list)
        for v, ws in adj_out.items():
            adj[v].extend(ws)
        for k in F:
            a, b = cand[k]
            adj[a].append(b); adj[b].append(a)
        # walk from pi[0]
        prev, cur, seen = None, pi[0], 1
        ok = True
        while True:
            nxt = [w for w in adj[cur] if w != prev]
            if not nxt:
                break
            if len(nxt) > 1:
                ok = False; break
            prev, cur = cur, nxt[0]
            seen += 1
            if seen > nsites:
                ok = False; break
        if ok and seen == nsites and cur == pi[-1]:
            count += 1
    return count

def boustrophedon(w, h):
    pi = []
    for y in range(h):
        xs = range(w) if y % 2 == 0 else range(w - 1, -1, -1)
        pi.extend((x, y) for x in xs)
    return pi

def zigzag_strips(w, h):
    """Strips of two rows, each traversed as a zigzag, strips joined boustrophedon-style.
    Needs w odd and h even (then the horizontals of adjacent strips are aligned)."""
    assert h % 2 == 0 and w % 2 == 1
    pi = []
    for s in range(h // 2):
        y0 = 2 * s
        xs = list(range(w)) if s % 2 == 0 else list(range(w - 1, -1, -1))
        for k, x in enumerate(xs):
            col = [(x, y0), (x, y0 + 1)]
            pi.extend(col if k % 2 == 0 else col[::-1])
    return pi

def backbite_random(w, h, steps, rng):
    """Random Hamiltonian path of the w x h box by backbite moves (both ends)."""
    pi = boustrophedon(w, h)
    inbox = lambda v: 0 <= v[0] < w and 0 <= v[1] < h
    for _ in range(steps):
        if rng.random() < 0.5:
            pi.reverse()
        end = pi[-1]
        pos = {v: t for t, v in enumerate(pi)}
        nb = [u for u in neighbors(end) if inbox(u) and u != pi[-2]]
        if not nb: continue
        u = rng.choice(nb)
        j = pos[u]
        pi = pi[:j + 1] + pi[j + 1:][::-1]
    return pi

def spiral(w, h):
    pi = []
    x0, y0, x1, y1 = 0, 0, w - 1, h - 1
    while x0 <= x1 and y0 <= y1:
        for x in range(x0, x1 + 1): pi.append((x, y0))
        for y in range(y0 + 1, y1 + 1): pi.append((x1, y))
        if y0 < y1:
            for x in range(x1 - 1, x0 - 1, -1): pi.append((x, y1))
        if x0 < x1:
            for y in range(y1 - 1, y0, -1): pi.append((x0, y))
        x0 += 1; y0 += 1; x1 -= 1; y1 -= 1
    return pi

def is_saw(pi):
    if len(set(pi)) != len(pi): return False
    return all(abs(a[0] - b[0]) + abs(a[1] - b[1]) == 1 for a, b in zip(pi, pi[1:]))

def movable_windows(pi, sizes, region=None):
    """All windows (rectangles of the given sizes) inside the covered set with >=2 relinks."""
    V = set(pi)
    xs = [v[0] for v in pi]; ys = [v[1] for v in pi]
    out = []
    for (a, b) in sizes:
        for x0 in range(min(xs), max(xs) - a + 2):
            for y0 in range(min(ys), max(ys) - b + 2):
                B = [(x0 + i, y0 + j) for i in range(a) for j in range(b)]
                if not all(v in V for v in B): continue
                if region is not None and not all(v in region for v in B): continue
                c = count_relinks(pi, B)
                if c is not None and c >= 2:
                    out.append((x0, y0, a, b, c))
    return out

def greedy_disjoint(wins):
    """Greedy maximal family of windows with pairwise disjoint site sets."""
    used = set(); chosen = []
    for (x0, y0, a, b, c) in sorted(wins, key=lambda t: (t[2] * t[3], t[1], t[0])):
        S = {(x0 + i, y0 + j) for i in range(a) for j in range(b)}
        if S & used: continue
        used |= S; chosen.append((x0, y0, a, b, c))
    return chosen

if __name__ == "__main__":
    import sys
    import random
    rng = random.Random(1)
    W, H = 13, 12
    fams = {
        "boustrophedon": boustrophedon(W, H),
        "zigzag strips": zigzag_strips(W, H),
        "spiral": spiral(W, H),
    }
    for r in range(3):
        fams[f"backbite random {r}"] = backbite_random(W, H, 20000, rng)
    sizes = [(2, 2), (2, 3), (3, 2), (3, 3), (3, 4), (4, 3), (4, 4)]
    for name, pi in fams.items():
        assert is_saw(pi) and len(pi) == W * H, name
        wins = movable_windows(pi, sizes)
        by = defaultdict(int)
        for w in wins: by[(w[2], w[3])] += 1
        dis = greedy_disjoint(wins)
        print(f"{name:22s} movable windows by size: {dict(by)}; greedy disjoint family: {len(dis)}")

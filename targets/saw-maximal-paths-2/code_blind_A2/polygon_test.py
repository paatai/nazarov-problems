# End-to-end test of Lemma 2 (rerouting at the boundary of a polygon made of 20x20 squares).
# mode a: region R = polygon P, path s with ends outside R -> one path with the same outside pieces, one curve passes the place g.
# mode b: region R = complement of P, path u with ends in R   -> one path that contains u inside P, both ends at the place g.
import random, sys
sys.setrecursionlimit(10000)
A = 20; MARG = 9
nb = lambda p: [(p[0]+1, p[1]), (p[0]-1, p[1]), (p[0], p[1]+1), (p[0], p[1]-1)]
box8 = [(dx, dy) for dx in (-1, 0, 1) for dy in (-1, 0, 1) if (dx, dy) != (0, 0)]

def polyomino(rng, size, n):
    """simply connected, without points where two squares touch only at a vertex"""
    while True:
        S = {(rng.randrange(n), rng.randrange(n))}
        while len(S) < size:
            c = rng.choice(sorted(S)); q = rng.choice(nb(c))
            if 0 <= q[0] < n and 0 <= q[1] < n: S.add(q)
        C = {(x, y) for x in range(-1, n+1) for y in range(-1, n+1)} - S
        st = [(-1, -1)]; seen = {(-1, -1)}
        while st:
            c = st.pop()
            for q in nb(c):
                if q in C and q not in seen: seen.add(q); st.append(q)
        if seen != C: continue
        if any(((x, y) in S) == ((x+1, y+1) in S) and ((x+1, y) in S) == ((x, y+1) in S) and ((x, y) in S) != ((x+1, y) in S) for x in range(-1, n) for y in range(-1, n)): continue
        return S

def hampath(w, h, rng, steps):
    path = [(-MARG+i, -MARG+(j if i % 2 == 0 else h-1-j)) for i in range(w) for j in range(h)]
    return backbite(path, rng, steps)

def backbite(path, rng, steps):
    pos = {p: i for i, p in enumerate(path)}
    for _ in range(steps):
        if rng.random() < .5: path.reverse(); pos = {p: i for i, p in enumerate(path)}
        c = [q for q in nb(path[-1]) if q in pos and pos[q] < len(path)-2]
        if not c: continue
        i = pos[rng.choice(c)]; path[i+1:] = path[i+1:][::-1]
        for k in range(i+1, len(path)): pos[path[k]] = k
    return path

def thin(path, rng, cuts, span):
    pos = {p: i for i, p in enumerate(path)}; alive = set(path)
    for _ in range(cuts):
        i = rng.randrange(len(path)); c = [pos[q] for q in nb(path[i]) if q in pos and i+1 < pos[q] <= i+span]
        if c: j = rng.choice(c); path = path[:i+1]+path[j:]; pos = {p: k for k, p in enumerate(path)}
    return path

import os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'code_blind_A'))
from endtoend import solve, route

class Region:
    def __init__(s, inside, W0sites):
        s.reg = inside
    
def rings(reg, cells):
    r0 = {p for p in cells if reg(p) and any(not reg((p[0]+a, p[1]+b)) for a, b in box8)}
    r1 = {p for p in cells if reg(p) and p not in r0 and any((p[0]+a, p[1]+b) in r0 for a, b in box8)}
    return r0, r1

def cycle(r):
    st = min(r); c = [st]; prev = None
    while True:
        q = [z for z in nb(c[-1]) if z in r and z != prev]
        z = q[0] if len(c) > 1 or True else None
        if len(c) > 1 and st in q and len(c) > 2: z = st
        if z == st and len(c) > 2: break
        prev = c[-1]; c.append(z)
    assert len(c) == len(r), (len(c), len(r)); return c

def test(P, s, mode, rng, info):
    inP = lambda p: (p[0]//A, p[1]//A) in P
    reg = inP if mode == 'a' else (lambda p: not inP(p))
    cells = info['cells']; R0, POS, conv, inner = info[mode]; N0 = len(R0)
    if reg(s[0]) != (mode == 'b') or reg(s[-1]) != (mode == 'b'): return None
    if mode == 'b' and (s[0] in info['depth']['b'] or s[-1] in info['depth']['b']): return None  # the ends are outside the band
    # corner sets W and corner squares at convex corners of the region
    vis = []; i = 0
    while i < len(s):
        if reg(s[i]):
            j = i
            while j+1 < len(s) and reg(s[j+1]): j += 1
            vis.append((i, j)); i = j+1
        else: i += 1
    occ = set(); cuts = []
    for i, j in vis:
        V = s[i:j+1]
        if len(V) <= 6 and any(set(V) <= w for w, _ in conv): occ |= set(V)
        else: cuts.append((i, j))
    if mode == 'a' and not cuts: return None
    if mode == 'b' and len(cuts) < 2: return None
    pieces = []; st = 0
    for i, j in cuts: pieces.append(s[st:i]); st = j+1
    pieces.append(s[st:])
    if mode == 'b':
        assert pieces[0] == [] and pieces[-1] == []; pieces = pieces[1:-1]
        ends = []; E = {}
        for k in range(len(cuts)-1):
            u = POS[s[cuts[k][1]]]; v = POS[s[cuts[k+1][0]]]; E[u] = v; E[v] = u; ends += [u, v]
    else:
        ends = []; E = {}
        for i, j in cuts: ends += [POS[s[i]], POS[s[j]]]
        for k in range(1, len(cuts)):
            u = POS[s[cuts[k-1][1]]]; v = POS[s[cuts[k][0]]]; E[u] = v; E[v] = u
    assert len(set(ends)) == len(ends)
    # place g between positions place, place+1, far from all corners
    place = rng.choice(info['places'][mode]); L = sorted(ends)
    if mode == 'a':
        a = POS[s[cuts[0][0]]]; b = POS[s[cuts[-1][1]]]
        c = [p for p in L if p <= place]; g = c[-1] if c else L[-1]
        arcs = solve(L, E, a, b, g, 1); act = L
    else:
        a, b = place+.25, place+.75; L2 = sorted(L+[a, b]); arcs = solve(L2, E, a, b, a, 0)
        ren = lambda x: place if x == a else place+1 if x == b else x
        act = L
    # levels
    lev = {}
    full = act+([place+.25, place+.75] if mode == 'b' else [])
    for X in arcs: lev[X] = 1 if any(0 < (z-X[0]) % N0 < (X[1]-X[0]) % N0 for z in full) else 0
    # draw
    corner = info['corner'][mode]; strands = {}; out = {}
    for X in arcs:
        x, y = X; ex = (R0[x],) if isinstance(x, int) else None; ey = (R0[y],) if isinstance(y, int) else None
        i0 = x if ex else (place if x == place+.25 else place+1); j0 = y if ey else (place if y == place+.25 else place+1)
        n = (j0-i0) % N0; l = lev[X]; seq = [(i0+k) % N0 for k in range(n+1)]; path = []
        def track(k, first, last): # sites of the curve over position k
            q = R0[k]
            if l == 0: return [q]
            t = inner[k]
            if first and ex: return [q]+t[-1:]
            if last and ey: return t[:1]+[q]
            return t
        i = 0
        while i <= n:
            c = corner.get(seq[i])
            if c is None:
                q = R0[seq[i]]; first = (i == 0); last = (i == n)
                if first and last: path.append([q] if (ex and ey) or l == 0 else ([q]+inner[seq[i]][-1:] if ex else inner[seq[i]][:1]+[q]))
                else: path.append(track(seq[i], first, last))
                i += 1
            else:
                j = i
                while j+1 <= n and corner.get(seq[j+1]) == c: j += 1
                sa = R0[seq[i]] if i == 0 else (R0[seq[i]] if l == 0 else inner[seq[i]][0]); sb = R0[seq[j]] if j == n else (R0[seq[j]] if l == 0 else inner[seq[j]][-1])
                strands.setdefault(c, []).append((sa, sb)); path.append((c, len(strands[c])-1)); i = j+1
        out[X] = path
    rt = {c: route(st_, conv[c][1]-occ-{R0[z] for z in act}) for c, st_ in strands.items()}
    curves = {}
    for X, path in out.items():
        c = []
        for z in path: c += rt[z[0]][z[1]] if isinstance(z, tuple) else z
        curves[X] = c
    # verification
    depth = info['depth'][mode]
    seen = set()
    for X, c in curves.items():
        assert len(set(c)) == len(c) and not set(c) & seen and not set(c) & occ, 'curves meet'
        assert all(abs(p[0]-q[0])+abs(p[1]-q[1]) == 1 for p, q in zip(c, c[1:])), 'not connected'
        assert all(reg(p) and depth.get(p, 99) <= 5 for p in c), 'too deep'; seen |= set(c)
    p0, p1 = R0[place], R0[place+1]; q0, q1 = inner[place][0], inner[place+1][0]
    dx, dy = q0[0]-p0[0], q0[1]-p0[1]
    deeper = lambda k: {(p0[0]+dx*t, p0[1]+dy*t) for t in range(k+1, 6)} | {(p1[0]+dx*t, p1[1]+dy*t) for t in range(k+1, 6)}
    ed = set()
    for q in pieces:
        for x, y in zip(q, q[1:]): ed.add(frozenset((x, y)))
    for c in curves.values():
        for x, y in zip(c, c[1:]): ed.add(frozenset((x, y)))
    for i, j in cuts:
        if i > 0 and POS.get(s[i]) in ends: ed.add(frozenset((s[i], s[i-1])))
        if j < len(s)-1 and POS.get(s[j]) in ends: ed.add(frozenset((s[j], s[j+1])))
    adj = {}
    for e in ed: x, y = tuple(e); adj.setdefault(x, []).append(y); adj.setdefault(y, []).append(x)
    assert all(len(v) <= 2 for v in adj.values())
    allsites = seen | {p for q in pieces for p in q}
    e1 = [p for p in allsites if len(adj.get(p, [])) <= 1]
    assert len(e1) == 2, e1
    t = [s[0] if mode == 'a' else e1[0]]; prev = None
    while True:
        c = [q for q in adj[t[-1]] if q != prev]
        if not c: break
        prev = t[-1]; t.append(c[0])
    assert set(t) == allsites and len(t) == len(allsites)
    if mode == 'a':
        assert t[0] == s[0] and t[-1] == s[-1] and {p for p in t if not reg(p)} == {p for p in s if not reg(p)}
        last = pieces[-1]; assert t[-len(last):] == last
        k = [k for k, st_ in ((0, {p0, p1}), (1, {q0, q1})) if frozenset(st_) in ed and any(st_ <= set(c) for c in curves.values())]
        cover = [X for X, c in curves.items() if any({c[i], c[i+1]} in ({p0, p1}, {q0, q1}) for i in range(len(c)-1))]
        assert len(cover) == 1 and len(k) == 1, ('cover', cover, k)
        assert not deeper(k[0]) & (set(t) - {p for p in s if not reg(p)}), 'place blocked'
    else:
        assert {p for p in t if not reg(p)} == {p for p in s if not reg(p)}
        E2 = {t[0], t[-1]}; ra = [k for k, z in ((0, p0), (1, q0)) if z in E2]; rb = [k for k, z in ((0, p1), (1, q1)) if z in E2]
        assert len(ra) == 1 and len(rb) == 1, ('ends', E2, p0, p1, q0, q1)
        assert not ({(p0[0]+dx*u, p0[1]+dy*u) for u in range(ra[0]+1, 6)} | {(p1[0]+dx*u, p1[1]+dy*u) for u in range(rb[0]+1, 6)}) & set(t), 'place blocked'
    return len(act), max(lev.values())

def prepare(P, n):
    lo, hi = -MARG, n*A+MARG; cells = {(x, y) for x in range(lo, hi) for y in range(lo, hi)}
    inP = lambda p: (p[0]//A, p[1]//A) in P
    info = {'cells': cells, 'places': {}, 'corner': {}, 'depth': {}}
    W0 = [(0, 0), (0, 1), (1, 0), (1, 1), (0, 2), (2, 0)]
    for mode in 'ab':
        reg = inP if mode == 'a' else (lambda p: not inP(p))
        r0, r1 = rings(reg, cells); C = cycle(r0); POS = {p: i for i, p in enumerate(C)}; N0 = len(C)
        conv = []; corner = {}; reflex = set()
        for p in C:
            o = [(a, b) for a, b in ((1, 0), (-1, 0), (0, 1), (0, -1)) if not reg((p[0]+a, p[1]+b))]
            if len(o) == 2:
                sx = -(o[0][0]+o[1][0]); sy = -(o[0][1]+o[1][1])
                conv.append(({(p[0]+sx*a, p[1]+sy*b) for a, b in W0}, {(p[0]+sx*a, p[1]+sy*b) for a in range(5) for b in range(5)}))
                for z in conv[-1][1]:
                    if z in POS: corner[POS[z]] = len(conv)-1
            if len(o) == 0: reflex.add(POS[p])
        inner = {}
        for i, p in enumerate(C):
            if i in reflex:
                a, b = C[i-1], C[(i+1) % N0]  # ring 1 around a reflex corner: three sites
                da = (p[0]-b[0], p[1]-b[1]); db = (p[0]-a[0], p[1]-a[1])
                inner[i] = [(p[0]+da[0], p[1]+da[1]), (p[0]+da[0]+db[0], p[1]+da[1]+db[1]), (p[0]+db[0], p[1]+db[1])]
            else: inner[i] = [z for z in nb(p) if z in r1][:1]
        depth = {p: 1 for p in r0}; layer = r0; k = 1
        while k < 6:
            k += 1; layer = {(p[0]+a, p[1]+b) for p in layer for a, b in box8 if reg((p[0]+a, p[1]+b)) and (p[0]+a, p[1]+b) not in depth}
            for p in layer: depth[p] = k
        special = set(corner) | reflex
        info[mode] = (C, POS, conv, inner); info['corner'][mode] = corner; info['depth'][mode] = depth
        info['places'][mode] = [i for i in range(N0-1) if all(min((i-z) % N0, (z-i) % N0) >= 3 for z in special)]
        info.setdefault('stat', {})[mode] = (len(conv), len(reflex))
    return info

if __name__ == "__main__":
    seed = int(sys.argv[1]); polys = int(sys.argv[2]); per = int(sys.argv[3]); rng = random.Random(seed); st = {}; tot = {'a': 0, 'b': 0}; mx = {'a': 0, 'b': 0}; cor = {'a': [0, 0], 'b': [0, 0]}
    for _ in range(polys):
        n = 3; P = polyomino(rng, rng.randrange(2, 8), n); info = prepare(P, n); w = n*A+2*MARG
        base = hampath(w, w, rng, 3000)
        for t in range(per):
            base = backbite(base, rng, 300); s = thin(list(base), rng, rng.choice([0, 0, 30, 200, 600]), rng.choice([20, 60, 200]))
            inP = lambda p: (p[0]//A, p[1]//A) in P
            out = [i for i, p in enumerate(s) if not inP(p)]
            i, j = sorted(rng.sample(out, 2)); q = s[i:j+1]
            for mode in 'ab':
                r = test(P, q, mode, rng, info)
                if r is None: continue
                tot[mode] += 1; mx[mode] = max(mx[mode], r[0]); cor[mode][0] += info['stat'][mode][0]; cor[mode][1] += info['stat'][mode][1]; st[(mode, 'level', r[1])] = st.get((mode, 'level', r[1]), 0)+1
    print('seed', seed, 'verified constructions', tot, 'largest number of active ports', mx, 'corners met (90, 270 degrees; summed over cases)', cor, st)

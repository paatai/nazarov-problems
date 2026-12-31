# Curated by Paata Ivanisvili
# Test of Sections 2 and 3 of targets/lpp-weights-2/constructor_B.md (contours of bad sites, blocked chords).
import random, sys

def run(a, b, turnp, q, rng, tri=False):
    # path from (0,0) to (b,a)
    N = a + b
    steps = []
    cur = rng.randint(0, 1); ra, rb = a, b
    while ra + rb:
        if rng.random() < turnp: cur ^= 1
        if cur == 0 and ra == 0: cur = 1
        if cur == 1 and rb == 0: cur = 0
        if cur == 0: steps.append((0, 1)); ra -= 1
        else: steps.append((1, 0)); rb -= 1
    P = [(0, 0)]
    for s in steps: P.append((P[-1][0] + s[0], P[-1][1] + s[1]))
    g = [r - p for p, r in P]
    onpath = {v: h for h, v in enumerate(P)}
    def inQ(v):
        p, r = v
        if p < 0 or r < 0: return False
        return p + r <= N if tri else (p <= b and r <= a)
    def inD(v):
        return inQ(v) and v[1] - v[0] < g[v[0] + v[1]]
    bad = {}
    def isbad(v):
        if v not in bad: bad[v] = rng.random() < q
        return bad[v]
    def reach(sources):
        # sites of D reachable from the sources by good directed paths in D
        A = set(); st = []
        for v in sources:
            for w in ((v[0] + 1, v[1]), (v[0], v[1] + 1)):
                if inD(w) and w not in A and not isbad(w): A.add(w); st.append(w)
        while st:
            v = st.pop()
            for w in ((v[0] + 1, v[1]), (v[0], v[1] + 1)):
                if inD(w) and w not in A and not isbad(w): A.add(w); st.append(w)
        return A
    K = lambda v: v in onpath or inD(v)
    # walk; dual vertex (i,j) stands for (i+1/2, j+1/2); directions R,D,L,U
    dirs = {'R': (1, 0), 'D': (0, -1), 'L': (-1, 0), 'U': (0, 1)}
    order = 'RDLU'  # turning right = next in this order
    def sides(u, d):
        i, j = u  # sites around: SW (i,j), SE (i+1,j), NW (i,j+1), NE (i+1,j+1)
        SW, SE, NW, NE = (i, j), (i + 1, j), (i, j + 1), (i + 1, j + 1)
        # (right-hand site, left-hand site) of the edge that leaves u in direction d
        return {'R': (SE, NE), 'D': (SW, SE), 'L': (NW, SW), 'U': (NE, NW)}[d]
    def contour(sig):
        A = reach(P[:sig + 1])
        F = A | set(P[:sig + 1])
        assert P[sig + 1] == (P[sig][0], P[sig][1] + 1)
        def edge(u, d):
            r, l = sides(u, d)
            return K(r) and K(l) and (r in F) and (l not in F)
        u = (P[sig][0] - 1, P[sig][1]); d = 'R'
        assert edge(u, d)
        trail = []; seen = set()
        while True:
            r, l = sides(u, d)
            assert (u, d) not in seen; seen.add((u, d))
            v = (u[0] + dirs[d][0], u[1] + dirs[d][1])
            trail.append((u, d, r, l, v))
            u = v
            k = order.index(d); nd = None
            for t in (1, 0, 3):  # right, straight, left
                e = order[(k + t) % 4]
                if edge(u, e): nd = e; break
            if nd is None: break
            d = nd
        # contacts
        last = 0; contacts = []
        for n, (uu, dd, r, l, v) in enumerate(trail):
            if n and dd in 'RD':
                if l in onpath:
                    assert dd == 'R' and r in A; contacts.append(onpath[l]); last = n
        G = trail[last + 1:]
        start = trail[last][4]
        # (2.3)
        end = trail[-1][4]
        haslev = any(sum(v) == N for v in A)
        if not tri: assert end[1] == -1 or end[0] == b, (end, a, b)
        elif not haslev: assert end[1] == -1, end
        # (2.4)
        for (uu, dd, r, l, v) in G:
            assert inD(r) or inD(l)
            if dd in 'RD': assert inD(l) and isbad(l)
        # (2.5)
        if contacts:
            h = contacts[-1]; assert start == (P[h][0], P[h][1] - 1)
            assert h > sig
        else: assert start == P[sig]
        return A, contacts, start, G
    lev = lambda u: u[0] + u[1] + 1
    hei = lambda u: u[1] - u[0]
    if tri: 
        sigs = [h for h in range(N) if g[h] >= 0 and steps[h] == (0, 1) and all(g[k] > g[h] for k in range(h + 1, N + 1))]
        cnt = 0
        for s in sigs:
            A, c, st, G = contour(s)
            if not any(sum(v) == N for v in A):
                cnt += 1
                assert hei(st) >= g[s] and len(G) >= g[s] + 1
                low = sum(1 for e in G if e[1] in 'RD'); assert 2 * low >= len(G)
        return cnt, len(sigs), 0
    # lower chords
    chords = []
    for t in range(1, N + 1):
        if steps[t - 1] == (1, 0):
            s = t - 1
            while s >= 0 and g[s] != g[t]: s -= 1
            if s >= 0 and all(g[k] > g[t] for k in range(s + 1, t)): chords.append((s, t))
    # blocked chords
    blocked = []
    for (s, t) in chords:
        A = reach(P[:s + 1])
        if not any((v[0], v[1] + 1) in onpath and onpath[(v[0], v[1] + 1)] >= t for v in A): blocked.append((s, t))
    if not blocked: return 0, len(chords), 0
    C = [c for c in blocked if rng.random() < 0.7] or blocked
    mins = sorted(c for c in C if not any(o != c and o[0] >= c[0] and o[1] <= c[1] for o in C))
    assert len(mins) <= sum(1 for h in range(1, N) if steps[h - 1] != steps[h])
    def belongs(u, c): return hei(u) == g[c[0]] and c[0] < lev(u) < c[1]
    V = []; edges = []; Lam = 0; lows = []; 
    for (s, t) in mins:
        A, con, st, G = contour(s)
        assert all(h < t for h in con)
        verts = [st] + [e[4] for e in G]
        for c in C:
            if c[0] <= s and t <= c[1]: assert any(belongs(u, c) for u in verts)
        D = [c for c in C if c[0] <= s and t <= c[1] and not any(belongs(u, c) for u in V)]
        if not D: continue
        big = min(D)
        n = next(i for i, u in enumerate(verts) if belongs(u, big))
        V += verts[:n + 1]; Lam += n
        edges += [frozenset((e[0], e[4])) for e in G[:n]]
        lo = [e[3] for e in G[:n] if e[1] in 'RD']; assert 2 * len(lo) >= n
        lows += lo
        starts = verts[0]
    assert len(set(edges)) == len(edges)
    assert all(any(belongs(u, c) for u in V) for c in C)
    assert Lam >= len(C) - len(mins)
    assert 4 * len(set(lows)) >= Lam and all(isbad(v) and inD(v) for v in lows)
    return len(C), len(chords), Lam

rng = random.Random(int(sys.argv[1]) if len(sys.argv) > 1 else 1)
tot = [0, 0, 0]; n = 0
for it in range(int(sys.argv[2]) if len(sys.argv) > 2 else 3000):
    a = rng.randint(1, 30); b = rng.randint(1, 30)
    q = rng.choice([0.05, 0.1, 0.2, 0.3, 0.5, 0.7]); tp = rng.choice([0.03, 0.1, 0.3, 0.5])
    x = run(a, b, tp, q, rng); n += 1
    tot = [tot[i] + x[i] for i in range(3)]
print('rectangle: runs', n, 'chords used', tot[0], 'chords', tot[1], 'edges', tot[2])
tot = [0, 0, 0]
for it in range(int(sys.argv[2]) if len(sys.argv) > 2 else 3000):
    a = rng.randint(5, 30); b = rng.randint(0, 6)
    q = rng.choice([0.2, 0.3, 0.5, 0.7]); tp = rng.choice([0.03, 0.1, 0.3])
    x = run(a, b, tp, q, rng, tri=True)
    tot = [tot[i] + x[i] for i in range(3)]
print('triangle: contours', tot[0], 'of', tot[1])

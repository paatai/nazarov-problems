# Curated by Paata Ivanisvili
"""Random test of the whole re-linking construction (constructor_A.md, Lemma 5.1).

Random dense self-avoiding paths (backbite moves on a Hamiltonian path of a square region, then optionally cut) are re-linked in the
square Q = {0,...,K-1}^2 exactly as in the proof; every property claimed in the lemma is checked.
"""
import random, sys
from collections import defaultdict
from corner_routing import solve, verify, M as BM


def nb(s):
    x, y = s
    return [(x + 1, y), (x - 1, y), (x, y + 1), (x, y - 1)]


def hamilton_backbite(lo, hi, steps, rng):
    pts = []
    for i, x in enumerate(range(lo, hi + 1)):
        ys = range(lo, hi + 1) if i % 2 == 0 else range(hi, lo - 1, -1)
        pts += [(x, y) for y in ys]
    path = pts
    n = len(path)
    pos = {s: i for i, s in enumerate(path)}
    for _ in range(steps):
        if rng.random() < 0.5:
            path.reverse()
            pos = None
        end = path[-1]
        cand = [w for w in nb(end) if lo <= w[0] <= hi and lo <= w[1] <= hi and w != path[-2]]
        w = rng.choice(cand)
        i = path.index(w)
        path[i + 1:] = path[i + 1:][::-1]
    return path


def relink(s, K):
    inQ = lambda z: 0 <= z[0] < K and 0 <= z[1] < K
    D = lambda z: 6 <= z[0] <= K - 7 and 6 <= z[1] <= K - 7
    assert not inQ(s[0]) and any(D(z) for z in s)
    # strands
    strands, i, n = [], 0, len(s)
    while i < n:
        if inQ(s[i]):
            j = i
            while j + 1 < n and inQ(s[j + 1]):
                j += 1
            strands.append((i, j))
            i = j + 1
        else:
            i += 1
    full = [t for t in strands if t[1] < n - 1]
    shat = s if len(full) == len(strands) else s[:strands[-1][0]]
    corners = [((0, 0), (0, 1), (1, 0)), ((K - 1, 0), (-1, 0), (0, 1)), ((K - 1, K - 1), (0, -1), (-1, 0)), ((0, K - 1), (1, 0), (0, -1))]
    # (corner, inward direction along the incoming side, along the outgoing side) in the cyclic order left(down), bottom, right, top
    keptsets = []
    for c, f, g in corners:
        add = lambda u, v: (u[0] + v[0], u[1] + v[1])
        p, q = add(c, f), add(c, g)
        a, b, d = add(p, f), add(q, g), add(p, g)
        keptsets += [{c, p, q, d}, {c, p, a}, {c, q, b}]
    cornerset = {c for c, _, _ in corners}
    S, Ob = [], set()
    for (i, j) in full:
        sites = set(s[i:j + 1])
        if any(sites <= ks for ks in keptsets):
            Ob |= sites
        else:
            S.append((i, j))
    if not S:
        return 'b', None
    P, removed_steps, removed_sites = [], set(), set()
    for (i, j) in S:
        u, v = i, j
        if s[i] in cornerset:
            Ob.add(s[i]); u = i + 1
        if s[j] in cornerset:
            Ob.add(s[j]); v = j - 1
        assert u < v
        P += [s[u], s[v]]
        if v == u + 1:
            removed_steps.add((u, v))
        removed_sites |= set(range(u + 1, v))
    assert len(set(P)) == len(P) and not (set(P) & Ob)
    # ring in the cyclic order: left side down, bottom right, right up, top left
    ring = [(0, y) for y in range(K - 1, 0, -1)] + [(x, 0) for x in range(0, K - 1)] + [(K - 1, y) for y in range(0, K - 1)] + [(x, K - 1) for x in range(K - 1, 0, -1)]
    assert len(ring) == 4 * K - 4 == len(set(ring))
    m = K // 2
    st = ring.index((0, m + 1))          # the step (0,m+1)->(0,m) lies on A_1
    order = ring[st + 1:] + ring[:st + 1]  # starts with (0,m), ends with (0,m+1)
    pl = [z for z in order if z in set(P)]
    pl = [pl[-1]] + pl[:-1]              # p_1 is the last port before the step, p_2 the first after it
    k2 = len(pl)
    k = k2 // 2
    # pieces as a graph
    adj = defaultdict(set)
    Pset = set(P)
    verts = [t for t in range(len(shat)) if t not in removed_sites]
    for t in verts:
        adj[shat[t]]
        if t + 1 < len(shat) and (t + 1) not in removed_sites and (t, t + 1) not in removed_steps:
            adj[shat[t]].add(shat[t + 1]); adj[shat[t + 1]].add(shat[t])
    # matching
    partner = {}
    for j in range(k):
        partner[pl[2 * j]] = pl[2 * j + 1]; partner[pl[2 * j + 1]] = pl[2 * j]

    def comp(z):
        seen, todo = {z}, [z]
        while todo:
            u = todo.pop()
            for w in list(adj[u]) + ([partner[u]] if u in partner else []):
                if w not in seen:
                    seen.add(w); todo.append(w)
        return seen
    for j in range(1, k):
        u, v = pl[2 * j - 1], pl[2 * j]
        if v not in comp(u):
            x, y = partner[u], partner[v]
            partner[u] = v; partner[v] = u; partner[x] = y; partner[y] = x
    assert len(comp(shat[0])) == len(verts)
    # states of the arcs A_1..A_{2k}
    idx = {z: i for i, z in enumerate(pl)}
    states = ['N0'] * k2
    for i in range(k2 - 1):               # the arc A_{2k} is never joined along the ring (an outer pair p_1 p_{2k} passes over A_1..A_{2k-1})
        if partner[pl[i]] == pl[i + 1]:
            states[i] = 'S0'
    for i in range(k2):
        j = idx[partner[pl[i]]]
        if j > i + 1:
            for r in range(i, j):
                states[r] = states[r][0] + '1'
    # state of every ring step in cyclic order starting from p_1
    r0 = ring.index(pl[0])
    cyc = ring[r0:] + ring[:r0]
    stepstate, cur = {}, -1
    for t, z in enumerate(cyc):
        if z in idx:
            cur = idx[z]
        stepstate[(z, cyc[(t + 1) % len(cyc)])] = states[cur]
    newsteps = set()

    def use(u, v):
        newsteps.add(frozenset((u, v)))
    inner = {}
    # side zones and blocks via local coordinates: site(corner, i along the incoming side, j along the outgoing side)
    for ci, (c, f, g) in enumerate(corners):
        loc = lambda x, y: (c[0] + y * f[0] + x * g[0], c[1] + y * f[1] + x * g[1])   # (x,y): x along g, y along f
        blockring = [loc(0, y) for y in range(BM, 0, -1)] + [loc(0, 0)] + [loc(x, 0) for x in range(1, BM + 1)]
        locring = [(0, y) for y in range(BM, 0, -1)] + [(0, 0)] + [(x, 0) for x in range(1, BM + 1)]
        Pl = {lz for lz, z in zip(locring, blockring) if z in Pset}
        obl = {(x, y) for x in range(BM + 1) for y in range(BM + 1) if loc(x, y) in Ob}
        sts = [stepstate[(loc(0, BM + 1), loc(0, BM))]]
        for lz in locring:
            if lz in Pl:
                z = loc(*lz)
                sts.append(stepstate[(z, cyc[(cyc.index(z) + 1) % len(cyc)])])
        res, links = solve(Pl, obl, sts)
        assert res is not None, (Pl, obl, sts)
        verify(Pl, obl, links, res)
        for path in res:
            for u, v in zip(path, path[1:]):
                use(loc(*u), loc(*v))
        # incoming side zone: rows y = BM+1 .. K-2-BM ; steps between y+1 and y for y = BM .. K-2-BM
        for y in range(BM, K - 1 - BM):
            sst = stepstate[(loc(0, y + 1), loc(0, y))]
            if sst[0] == 'S':
                use(loc(0, y + 1), loc(0, y))
            if sst[1] == '1':
                use(loc(1, y + 1), loc(1, y))
        for y in range(BM + 1, K - 1 - BM):
            z = loc(0, y)
            if z in Pset:
                before, after = stepstate[(loc(0, y + 1), z)], stepstate[(z, loc(0, y - 1))]
                if (before, after) in (('N0', 'N1'), ('N1', 'N0')):
                    use(z, loc(1, y))
    # access step
    A1 = stepstate[((0, m + 1), (0, m))]
    assert A1 in ('S0', 'N1')
    x0 = 0 if A1 == 'S0' else 1
    assert frozenset(((x0, m), (x0, m + 1))) in newsteps
    newsteps.remove(frozenset(((x0, m), (x0, m + 1))))
    for x in range(x0, 6):
        use((x, m), (x + 1, m)); use((x, m + 1), (x + 1, m + 1))
    use((6, m), (6, m + 1))
    # assemble
    g = defaultdict(set)
    for u in adj:
        g[u] |= adj[u]
    for e in newsteps:
        u, v = tuple(e)
        g[u].add(v); g[v].add(u)
    assert all(len(v) <= 2 for v in g.values())
    path, prev, cur = [s[0]], None, s[0]
    while True:
        nxt = [w for w in g[cur] if w != prev]
        if not nxt:
            break
        assert len(nxt) == 1
        prev, cur = cur, nxt[0]
        path.append(cur)
    assert len(set(path)) == len(path) == len([u for u in g if g[u] or u == s[0]])
    assert {z for z in path if not inQ(z)} == {z for z in s if not inQ(z)}
    assert {z for z in path if D(z)} == {(6, m), (6, m + 1)}
    outsteps = lambda t: {frozenset((u, v)) for u, v in zip(t, t[1:]) if not inQ(u) and not inQ(v)}
    assert outsteps(s) <= outsteps(path)
    assert sum(1 for z in path if inQ(z) and not D(z)) <= 24 * K
    if not inQ(s[-1]):
        assert path[-1] == s[-1]
    return 'a', k


def main():
    rng = random.Random(int(sys.argv[1]) if len(sys.argv) > 1 else 1)
    trials = int(sys.argv[2]) if len(sys.argv) > 2 else 200
    stat = defaultdict(int)
    kmax = 0
    done = 0
    while done < trials:
        K = rng.choice([20, 21, 23, 26])
        w = rng.choice([1, 2, 4, 8])
        path = hamilton_backbite(-w, K - 1 + w, rng.choice([300, 3000, 12000]), rng)
        # random cut and random orientation, first site outside Q
        if rng.random() < 0.7:
            i = rng.randrange(len(path) // 2); j = rng.randrange(len(path) // 2, len(path))
            path = path[i:j + 1]
        if rng.random() < 0.5:
            path.reverse()
        while path and 0 <= path[0][0] < K and 0 <= path[0][1] < K:
            path.pop(0)
        if not path or not any(6 <= x <= K - 7 and 6 <= y <= K - 7 for x, y in path):
            continue
        case, k = relink(path, K)
        stat[case] += 1
        if k:
            kmax = max(kmax, k)
        done += 1
    print(dict(stat), "largest number of re-linked strands", kmax)


if __name__ == "__main__":
    main()

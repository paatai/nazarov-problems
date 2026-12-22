# Curated by Paata Ivanisvili
"""Random test of Lemma 4.1 of constructor_A_part2.md (re-linking along the boundary of a domain with convex and reflex corners).

mode 'in'  : part (i), the domain F is finite, the pieces of the path are outside F, links inside F;
mode 'out' : part (ii), the region is the complement of the finite domain F, the pieces are the parts of the path in F, links outside F.
Blocks of side 20 are used here (the proof uses 40; corner blocks of side 6 fit into both).
"""
import random, sys
from collections import defaultdict
from corner_routing import solve, verify, M as BM
from relink_test import hamilton_backbite

BL = 20
LEFT = {(1, 0): (0, 1), (0, 1): (-1, 0), (-1, 0): (0, -1), (0, -1): (1, 0)}
RIGHT = {v: k for k, v in LEFT.items()}
add = lambda u, v: (u[0] + v[0], u[1] + v[1])
neg = lambda u: (-u[0], -u[1])
nbs = lambda s: [add(s, d) for d in LEFT]


def connected(S, univ_nb):
    S = set(S)
    if not S:
        return False
    st = [next(iter(S))]; seen = {st[0]}
    while st:
        u = st.pop()
        for w in univ_nb(u):
            if w in S and w not in seen:
                seen.add(w); st.append(w)
    return len(seen) == len(S)


def random_domain(g, target, rng):
    while True:
        F = {(g // 2, g // 2)}
        while len(F) < target:
            F.add(rng.choice([w for u in F for w in nbs(u) if 0 <= w[0] < g and 0 <= w[1] < g and w not in F]))
        frame = {(x, y) for x in range(-1, g + 1) for y in range(-1, g + 1)}
        if connected(frame - F, nbs):
            return F           # F and its complement are connected


def trace(F, mode):
    """boundary of the region as a list of sides (first site, direction, length, corner type at the end); region on the left"""
    inF = lambda b: b in F
    reg = inF if mode == 'in' else (lambda b: not inF(b))
    # start: a block b of the region whose right-hand neighbour (seen in direction t) is not in the region
    for b in sorted({w for u in F for w in nbs(u) + [u]}):
        if reg(b) and not reg(add(b, (0, -1))):
            start = (b, (1, 0)); break
    sides, b, t = [], start[0], start[1]
    unit = []
    while True:
        # moving along the block side that lies on the right of b, direction t
        ahead = add(b, t)
        diag = add(ahead, RIGHT[t])
        unit.append((b, t))
        if not reg(ahead):
            unit[-1] += ('convex',); t = LEFT[t]
        elif reg(diag):
            unit[-1] += ('reflex',); b = diag; t = RIGHT[t]
        else:
            unit[-1] += ('straight',); b = ahead
        if (b, t) == start:
            break
    # first site of a block side
    def first(b, t):
        x0, y0 = b[0] * BL, b[1] * BL
        return {(1, 0): (x0, y0), (0, 1): (x0 + BL - 1, y0), (-1, 0): (x0 + BL - 1, y0 + BL - 1), (0, -1): (x0, y0 + BL - 1)}[t]
    k = next(i for i, u in enumerate(unit) if u[2] != 'straight')
    unit = unit[k + 1:] + unit[:k + 1]
    cur = None
    for b, t, typ in unit:
        if cur is None:
            cur = [first(b, t), t, 0]
        cur[2] += BL
        if typ != 'straight':
            sides.append((cur[0], cur[1], cur[2], typ)); cur = None
    return sides


def run(s, F, mode, rng):
    inF = lambda z: (z[0] // BL, z[1] // BL) in F
    inR = inF if mode == 'in' else (lambda z: not inF(z))
    sides = trace(F, mode)
    ns = len(sides)
    ring, kind = [], {}
    for i, (z0, t, L, typ) in enumerate(sides):
        prevtyp = sides[i - 1][3]
        for k in range(L):
            z = (z0[0] + k * t[0], z0[1] + k * t[1])
            if k == 0 and prevtyp == 'convex':
                continue            # already listed as last site of the previous side
            ring.append(z); kind[z] = ('side', LEFT[t])
        if typ == 'convex':
            kind[ring[-1]] = ('convex', None)
        else:
            r = add(ring[-1], t); ring.append(r); kind[r] = ('reflex', None)
    if sides[-1][3] == 'convex':
        pass
    # the very first site is a convex corner iff the last side ends convexly: it is then the last ring site
    assert len(set(ring)) == len(ring)
    assert all(inR(z) for z in ring)
    for a, b in zip(ring, ring[1:] + ring[:1]):
        assert abs(a[0] - b[0]) + abs(a[1] - b[1]) == 1
    # corner sets
    keptsets, cornerset = [], set()
    cornerdata = []
    for i, (z0, t, L, typ) in enumerate(sides):
        if typ == 'convex':
            c = (z0[0] + (L - 1) * t[0], z0[1] + (L - 1) * t[1]); f = neg(t); g = LEFT[t]
            cornerdata.append((c, f, g)); cornerset.add(c)
            p, q = add(c, f), add(c, g)
            keptsets += [{c, p, q, add(p, g)}, {c, p, add(p, f)}, {c, q, add(q, g)}]
    # strands in the region
    n = len(s)
    strands, i = [], 0
    while i < n:
        if inR(s[i]):
            j = i
            while j + 1 < n and inR(s[j + 1]):
                j += 1
            strands.append((i, j)); i = j + 1
        else:
            i += 1
    P, Ob, removed_steps, removed = [], set(), set(), set()
    nk = 0
    for (i, j) in strands:
        a_end, b_end = i > 0, j < n - 1       # end next to a piece
        if mode == 'in':
            assert a_end and b_end
        sites = set(s[i:j + 1])
        if a_end and b_end and any(sites <= ks for ks in keptsets):
            Ob |= sites; continue
        nk += 1
        u, v = i, j
        if a_end:
            if s[i] in cornerset:
                Ob.add(s[i]); u = i + 1
            P.append(s[u])
        if b_end:
            if s[j] in cornerset:
                Ob.add(s[j]); v = j - 1
            P.append(s[v])
        if a_end and b_end:
            assert u < v
            if v == u + 1:
                removed_steps.add((u, v))
            removed |= set(range(u + 1, v))
        elif b_end:
            removed |= set(range(i, v))
        else:
            removed |= set(range(u + 1, j + 1))
    if nk == 0:
        return None
    Pset = set(P)
    assert len(Pset) == len(P) and not (Pset & Ob) and len(P) % 2 == 0 and Pset <= set(ring)
    # step f in the middle of a random side
    z0, t, L, typ = rng.choice(sides)
    k0 = L // 2 - 1
    f0, f1 = (z0[0] + k0 * t[0], z0[1] + k0 * t[1]), (z0[0] + (k0 + 1) * t[0], z0[1] + (k0 + 1) * t[1])
    st = ring.index(f0)
    order = ring[st + 1:] + ring[:st + 1]
    pl = [z for z in order if z in Pset]
    pl = [pl[-1]] + pl[:-1]
    k2 = len(pl); k = k2 // 2
    adj = defaultdict(set)
    for tt in range(n):
        if tt in removed:
            continue
        adj[s[tt]]
        if tt + 1 < n and (tt + 1) not in removed and (tt, tt + 1) not in removed_steps:
            adj[s[tt]].add(s[tt + 1]); adj[s[tt + 1]].add(s[tt])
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
    idx = {z: i for i, z in enumerate(pl)}
    states = ['N0'] * k2
    for i in range(k2 - 1):
        if partner[pl[i]] == pl[i + 1]:
            states[i] = 'S0'
    for i in range(k2):
        j = idx[partner[pl[i]]]
        if j > i + 1:
            for r in range(i, j):
                states[r] = states[r][0] + '1'
    r0 = ring.index(pl[0])
    cyc = ring[r0:] + ring[:r0]
    pos = {z: i for i, z in enumerate(cyc)}
    nxt = {z: cyc[(i + 1) % len(cyc)] for i, z in enumerate(cyc)}
    state, cur = {}, None
    for z in cyc:
        if z in idx:
            cur = idx[z]
        state[z] = states[cur]          # state of the ring step z -> nxt[z]
    prv = {b: a for a, b in nxt.items()}
    new = set()
    use = lambda u, v: new.add(frozenset((u, v)))
    blocksites = set()
    for (c, f, g) in cornerdata:
        loc = lambda x, y: (c[0] + y * f[0] + x * g[0], c[1] + y * f[1] + x * g[1])
        locring = [(0, y) for y in range(BM, 0, -1)] + [(0, 0)] + [(x, 0) for x in range(1, BM + 1)]
        blocksites |= {loc(x, y) for x in range(BM + 1) for y in range(BM + 1)}
        Pl = {lz for lz in locring if loc(*lz) in Pset}
        obl = {(x, y) for x in range(BM + 1) for y in range(BM + 1) if loc(x, y) in Ob}
        sts = [state[loc(0, BM + 1)]] + [state[loc(*lz)] for lz in locring if lz in Pl]
        res, links = solve(Pl, obl, sts)
        assert res is not None, (Pl, obl, sts)
        verify(Pl, obl, links, res)
        for path in res:
            for u, v in zip(path, path[1:]):
                use(loc(*u), loc(*v))
    for z in ring:
        w = nxt[z]
        if z in blocksites and w in blocksites:
            continue
        stt = state[z]
        if stt[0] == 'S':
            use(z, w)
        if stt[1] == '1':
            if kind[z][0] == 'reflex':
                nu = kind[w][1]
                use(add(z, nu), add(w, nu))
            elif kind[w][0] == 'reflex':
                nu = kind[z][1]; tt = (w[0] - z[0], w[1] - z[1])
                use(add(z, nu), add(w, nu)); use(add(w, nu), add(add(w, nu), tt)); use(add(add(w, nu), tt), add(w, tt))
            else:
                nu = kind[z][1] or kind[w][1]
                use(add(z, nu), add(w, nu))
        if z in Pset and z not in blocksites and (state[prv[z]], stt) in (('N0', 'N1'), ('N1', 'N0')):
            use(z, add(z, kind[z][1]))
    # access
    nu = LEFT[t]
    A1 = state[f0]
    assert A1 in ('S0', 'N1')
    d0 = 0 if A1 == 'S0' else 1
    sh = lambda z, d: (z[0] + d * nu[0], z[1] + d * nu[1])
    e = frozenset((sh(f0, d0), sh(f1, d0)))
    assert e in new
    new.remove(e)
    for d in range(d0, 6):
        use(sh(f0, d), sh(f0, d + 1)); use(sh(f1, d), sh(f1, d + 1))
    e1, e2 = sh(f0, 6), sh(f1, 6)
    if mode == 'in':
        use(e1, e2)
    G = defaultdict(set)
    for u in adj:
        G[u] |= adj[u]
    for ee in new:
        u, v = tuple(ee)
        G[u].add(v); G[v].add(u)
        assert inR(u) and inR(v)
    assert all(len(v) <= 2 for v in G.values())
    first = s[0] if mode == 'in' else e1
    path, prev, cur = [first], None, first
    while True:
        cand = [w for w in G[cur] if w != prev]
        if not cand:
            break
        assert len(cand) == 1
        prev, cur = cur, cand[0]
        path.append(cur)
        assert len(path) <= len(G)
    assert len(path) == len(G) == len(set(path))
    if mode == 'in':
        assert path[-1] == s[-1]
        assert {z for z in path if not inR(z)} == {z for z in s if not inR(z)}
        steps = lambda q: {frozenset(x) for x in zip(q, q[1:]) if not (inR(x[0]) and inR(x[1]))}
        assert steps(path) == steps(s)
    else:
        assert path[-1] == e2
        assert {z for z in path if inF(z)} == {z for z in s if inF(z)}
    # depth of the new sites
    for z in path:
        if inR(z) and z not in (e1, e2):
            assert min(max(abs(dx), abs(dy)) for dx in range(-7, 8) for dy in range(-7, 8) if not inR((z[0] + dx, z[1] + dy))) - 1 <= 5
    return k, sum(1 for x in sides if x[3] == 'reflex')


def main():
    rng = random.Random(int(sys.argv[1]) if len(sys.argv) > 1 else 1)
    trials = int(sys.argv[2]) if len(sys.argv) > 2 else 40
    out = defaultdict(lambda: [0, 0, 0])
    done = 0
    while done < trials:
        g = rng.choice([2, 3])
        F = random_domain(g, rng.randrange(2, g * g), rng)
        mode = rng.choice(['in', 'out'])
        w = rng.choice([2, 8, 9])
        path = hamilton_backbite(-w, g * BL - 1 + w, rng.choice([1000, 8000]), rng)
        inF = lambda z: (z[0] // BL, z[1] // BL) in F
        if rng.random() < 0.5:
            i = rng.randrange(len(path) // 2); j = rng.randrange(len(path) // 2, len(path)); path = path[i:j + 1]
        if mode == 'out':
            # first and last site far from F: prolong the path artificially by moving its ends out of the picture
            ends_ok = lambda z: all(not inF((z[0] + dx, z[1] + dy)) for dx in range(-8, 9) for dy in range(-8, 9))
        else:
            ends_ok = lambda z: not inF(z)
        while path and not ends_ok(path[0]):
            path.pop(0)
        while path and not ends_ok(path[-1]):
            path.pop()
        if len(path) < 50 or not any(inF(z) for z in path):
            continue
        res = run(path, F, mode, rng)
        if res is None:
            continue
        o = out[mode]; o[0] += 1; o[1] = max(o[1], res[0]); o[2] = max(o[2], res[1])
        done += 1
    print({m: dict(tests=v[0], max_pairs=v[1], max_reflex_corners=v[2]) for m, v in out.items()})


if __name__ == "__main__":
    main()

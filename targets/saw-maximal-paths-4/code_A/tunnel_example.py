# Exact check for Section 3 of constructor_A.md: in the torus graph (Z/T) x (Z/3M)^2 there is a Hamiltonian cycle of the
# complement of the "tunnels" {(x1,x2,x3): x2 = x3 = 1 mod 3} without bumps and without free turns (all sites open).
# Standard library only.
import random, sys
def build(T, M, seed):
    rnd = random.Random(seed); L = 3*M; nb = {}
    w = lambda x: (x[0] % T, x[1] % L, x[2] % L)
    add = lambda x, a: w((x[0]+a[0], x[1]+a[1], x[2]+a[2]))
    E2, E3 = (0,1,0), (0,0,1); neg = lambda a: (-a[0],-a[1],-a[2])
    rot = {E2: E3, E3: neg(E2), neg(E2): neg(E3), neg(E3): E2}
    tunnel = lambda x: x[1] % 3 == 1 and x[2] % 3 == 1
    edges = set(); ed = lambda x, y: edges.add(frozenset((x, y)))
    for t in range(T):
        for i in range(M):
            for j in range(M):
                v = (t, 3*i+1, 3*j+1)
                for a in rot:
                    ed(add(v, a), add(add(v, a), a)); ed(add(v, a), add(add(v, a), rot[a]))
                c = [w((t, 3*i+2, 3*j+2)), w((t, 3*i+3, 3*j+2)), w((t, 3*i+2, 3*j+3)), w((t, 3*i+3, 3*j+3))]
                if rnd.random() < .5: ed(c[0], c[1]); ed(c[2], c[3])
                else: ed(c[0], c[2]); ed(c[1], c[3])
    sites = [(t, a, b) for t in range(T) for a in range(L) for b in range(L) if not tunnel((t, a, b))]
    def comps():
        deg = {x: [] for x in sites}
        for e in edges:
            x, y = tuple(e); deg[x].append(y); deg[y].append(x)
        assert all(len(z) == 2 for z in deg.values()), "degree"
        comp = {}; k = 0
        for x in sites:
            if x in comp: continue
            prev, cur = None, x
            while cur not in comp:
                comp[cur] = k; n = [y for y in deg[cur] if y != prev] or deg[cur]; prev, cur = cur, n[0]
            k += 1
        return comp, k, deg
    comp, k, _ = comps()
    # merge cycles: (i) a pair of parallel plaquette edges ab (layer t), a'b' (layer t+1) -> aa', bb'; (ii) switch a plaquette pairing
    moves = []
    for t in range(T):
        for i in range(M):
            for j in range(M):
                c = [w((t, 3*i+2, 3*j+2)), w((t, 3*i+3, 3*j+2)), w((t, 3*i+2, 3*j+3)), w((t, 3*i+3, 3*j+3))]
                moves.append(('sw', c))
                for a, b in ((0,1),(2,3),(0,2),(1,3)): moves.append(('up', c[a], c[b]))
    for _ in range(60):
        if k == 1: break
        rnd.shuffle(moves)
        for m in moves:
            if m[0] == 'sw':
                a, b, c_, d = m[1]
                old, new = ((frozenset((a,b)), frozenset((c_,d))), (frozenset((a,c_)), frozenset((b,d)))) if frozenset((a,b)) in edges else ((frozenset((a,c_)), frozenset((b,d))), (frozenset((a,b)), frozenset((c_,d))))
                if not all(e in edges for e in old): continue
            else:
                a, b = m[1], m[2]; a1, b1 = add(a, (1,0,0)), add(b, (1,0,0))
                old = (frozenset((a,b)), frozenset((a1,b1))); new = (frozenset((a,a1)), frozenset((b,b1)))
                if not all(e in edges for e in old): continue
            if comp[tuple(old[0])[0]] == comp[tuple(old[1])[0]]: continue
            edges.difference_update(old); edges.update(new); comp, k, _ = comps()
            if k == 1: break
    comp, k, deg = comps()
    return sites, deg, k, tunnel, add, T, L
def check(sites, deg, tunnel, add):
    dirs = [(1,0,0),(-1,0,0),(0,1,0),(0,-1,0),(0,0,1),(0,0,-1)]
    for x in sites:
        for y in deg[x]:
            a = next(e for e in dirs if add(x, e) == y)
            for e in dirs:
                if e != a and e != tuple(-c for c in a):
                    if tunnel(add(x, e)) and tunnel(add(y, e)): return 'bump at %s %s' % (x, y)
        y, z = deg[x]
        a = next(e for e in dirs if add(x, e) == y); b = next(e for e in dirs if add(x, e) == z)
        if b != tuple(-c for c in a):
            s = add(add(x, a), b)
            if tunnel(s): return 'free turn at %s' % (x,)
    return 'ok'
for T, M, seed in ((6,2,1),(6,3,2),(9,4,3),(12,4,4)):
    sites, deg, k, tunnel, add, T, L = build(T, M, seed)
    print('T=%d L=%d: sites on cycle %d, free sites %d, cycles %d, check: %s' % (T, L, len(sites), T*M*M, k, check(sites, deg, tunnel, add)))

# Second example: the same planar pattern in every layer, consecutive layers traversed in opposite directions.  Then every tunnel insertion
# (remove v+a - v+a+rot a in layers t and t+1, add v+a - v - v' - v'+a and v+a+rot a - v'+a+rot a) splits the cycle; "parallel" counts the others.
def layered(T, M, seeds=200000):
    rnd = random.Random(7); L = 3*M; w = lambda x: (x[0] % T, x[1] % L, x[2] % L)
    add = lambda x, a: w((x[0]+a[0], x[1]+a[1], x[2]+a[2])); E2, E3 = (0,1,0), (0,0,1); neg = lambda a: (-a[0],-a[1],-a[2])
    rot = {E2: E3, E3: neg(E2), neg(E2): neg(E3), neg(E3): E2}
    tunnel = lambda x: x[1] % 3 == 1 and x[2] % 3 == 1
    def plane(pairs):
        ed = {}
        def e(x, y): ed.setdefault(x, []).append(y); ed.setdefault(y, []).append(x)
        for i in range(M):
            for j in range(M):
                v = (0, 3*i+1, 3*j+1)
                for a in rot:
                    if add(v, a) < add(add(v, a), a) or True:
                        y = add(add(v, a), a)
                        if y not in ed.get(add(v, a), []): e(add(v, a), y)
                    e(add(v, a), add(add(v, a), rot[a]))
                c = [w((0, 3*i+2, 3*j+2)), w((0, 3*i+3, 3*j+2)), w((0, 3*i+2, 3*j+3)), w((0, 3*i+3, 3*j+3))]
                if pairs[i][j]: e(c[0], c[1]); e(c[2], c[3])
                else: e(c[0], c[2]); e(c[1], c[3])
        return ed
    for _ in range(seeds):
        pairs = [[rnd.random() < .5 for _ in range(M)] for _ in range(M)]
        ed = plane(pairs)
        assert all(len(set(z)) == 2 for z in ed.values())
        s = next(iter(ed)); order = [s]; prev, cur = None, s
        while True:
            n = [y for y in ed[cur] if y != prev]; prev, cur = cur, n[0]
            if cur == s: break
            order.append(cur)
        if len(order) == L*L - M*M: break
    else: return None
    # one cycle per layer; layer t traversed forwards for even t, backwards for odd t; join layers t, t+1 at two different plaquette edges
    pos = {x: i for i, x in enumerate(order)}; n = len(order)
    corner = [x for x in order if not any(tunnel(add(x, a)) for a in rot)]
    cut = [i for i in range(n) if order[i] in corner and order[(i+1) % n] in corner]
    assert len(cut) >= 2
    c0, c1 = cut[0], cut[len(cut)//2]; full = []
    lay = lambda x, t: (t, x[1], x[2])
    seq = [order[(c0+1+k) % n] for k in range(n)]                      # starts at order[c0+1], ends at order[c0]
    k1 = seq.index(order[c1])                                          # seq[k1], seq[k1+1] is the second joining edge
    up, down = [], []
    for t in range(T):
        s = seq if t % 2 == 0 else seq[::-1]
        full.append([lay(x, t) for x in s])
    # snake: layer 0 fully, up at the ends (c0) , layer 1 fully backwards, ... closes in the torus direction because T is even
    cyc = [x for l in full for x in l]; m = len(cyc); deg = {}
    for i, x in enumerate(cyc): deg[x] = [cyc[i-1], cyc[(i+1) % m]]
    dirs = [(1,0,0),(-1,0,0),(0,1,0),(0,-1,0),(0,0,1),(0,0,-1)]
    assert all(any(add(x, e) == y for e in dirs) for x in cyc for y in deg[x]) and len(set(cyc)) == m
    step = {}
    for i, x in enumerate(cyc): step[(x, cyc[(i+1) % m])] = 1
    par = anti = 0
    for t in range(T):
        for i in range(M):
            for j in range(M):
                v = (t, 3*i+1, 3*j+1)
                for a in rot:
                    p, q = add(v, a), add(add(v, a), rot[a]); p1, q1 = add(p, (1,0,0)), add(q, (1,0,0))
                    if ((p, q) in step or (q, p) in step) and ((p1, q1) in step or (q1, p1) in step):
                        if ((p, q) in step) == ((p1, q1) in step): par += 1
                        else: anti += 1
    return m, check(cyc, deg, tunnel, add), par, anti
for T, M in ((6,2),(6,4),(8,4)):
    print('layered T=%d L=%d: (length, check, parallel insertions, blocked insertions) = %s' % (T, 3*M, layered(T, M)))

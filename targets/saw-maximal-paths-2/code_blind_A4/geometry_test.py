# Curated by Paata Ivanisvili
# Tests of the deterministic parts of blind_reconstruction_A4.md (evidence only).
# (1) K2: dense self-avoiding cycles/paths that hug an empty disc (doubled random spanning trees of 2x2 cells, then random local pushes into free sites);
#     for every lattice point xi in the empty region with distance rho to s and every nearest site y the choice of c and of the lattice path in Section 5
#     is checked directly against the statement, for both signs.
# (2) 6.1: the set Sigma for random squares and random zeta, zeta'.
import numpy as np, random, sys, math
random.seed(int(sys.argv[1]) if len(sys.argv) > 1 else 1)
N4 = [(1, 0), (0, 1), (-1, 0), (0, -1)]

def dense_path(R, disc):
    """self-avoiding path in the box |x|<=R outside the open disc (cx,cy,rad)"""
    cx, cy, rad = disc; ox, oy = random.randint(0, 1), random.randint(0, 1)
    free = lambda x: abs(x[0]) <= R and abs(x[1]) <= R and (x[0] - cx) ** 2 + (x[1] - cy) ** 2 >= rad * rad
    m = R // 2 - 1; cells = {(i, j) for i in range(-m, m) for j in range(-m, m) if all(free((2 * i + ox + a, 2 * j + oy + b)) for a in (0, 1) for b in (0, 1)) and random.random() < .97}
    start = max(cells); tree = {start}; st = [start]; edges = set()
    while st:                                                   # random depth first tree
        k = len(st) - 1 if random.random() < .7 else random.randrange(len(st)); c = st[k]; nb = [(c[0] + d[0], c[1] + d[1]) for d in N4]; nb = [x for x in nb if x in cells and x not in tree]
        if not nb: st.pop(k); continue
        x = random.choice(nb); tree.add(x); edges.add(frozenset((c, x))); st.append(x)
    nxt = {}                                                    # walk around the tree
    for (i, j) in tree:
        a, b = 2 * i + ox, 2 * j + oy; E = frozenset(((i, j), (i + 1, j))) in edges; Wt = frozenset(((i, j), (i - 1, j))) in edges; No = frozenset(((i, j), (i, j + 1))) in edges; So = frozenset(((i, j), (i, j - 1))) in edges
        nxt[(a, b)] = (a, b - 1) if So else (a + 1, b); nxt[(a + 1, b)] = (a + 2, b) if E else (a + 1, b + 1); nxt[(a + 1, b + 1)] = (a + 1, b + 2) if No else (a, b + 1); nxt[(a, b + 1)] = (a - 1, b + 1) if Wt else (a, b)
    prv = {b: a for a, b in nxt.items()}
    keys = list(nxt)
    for _ in range(6 * len(keys)):                              # pushes: p,q -> p,p',q',q
        p = random.choice(keys); q = nxt.get(p)
        if q is None: continue
        d = (q[0] - p[0], q[1] - p[1]); s = random.choice((1, -1)); e = (-d[1] * s, d[0] * s); p1 = (p[0] + e[0], p[1] + e[1]); q1 = (q[0] + e[0], q[1] + e[1])
        if p1 in nxt or q1 in nxt or not free(p1) or not free(q1): continue
        nxt[p] = p1; nxt[p1] = q1; nxt[q1] = q; prv[p1] = p; prv[q1] = p1; prv[q] = q1; keys += [p1, q1]
    for _ in range(3 * len(keys)):                              # corner flips
        p = random.choice(keys)
        if p not in nxt: continue
        a, b = prv[p], nxt[p]; x = (a[0] + b[0] - p[0], a[1] + b[1] - p[1])
        if x == p or x in nxt or not free(x) or a[0] == b[0] or a[1] == b[1]: continue
        nxt[a] = x; nxt[x] = b; prv[x] = a; prv[b] = x; del nxt[p], prv[p]; keys.append(x)
    far = max(nxt, key=lambda x: (x[0] - cx) ** 2 + (x[1] - cy) ** 2); s = [far]; x = nxt[far]
    while x != far: s.append(x); x = nxt[x]
    return s

def k2(s, pos, xi, y, sign):
    """c and lattice path from the proof; returns None or an error"""
    m = pos[y]; ux, uy = xi[0] - y[0], xi[1] - y[1]; rho2 = ux * ux + uy * uy; sx = 1 if ux >= 0 else -1; sy = 1 if uy >= 0 else -1; swap = abs(ux) > abs(uy)
    u1, u2 = sorted((abs(ux), abs(uy)))
    def back(a, b):                                             # normalized coordinates (0<=u1<=u2) -> plane
        if swap: a, b = b, a
        return (y[0] + sx * a, y[1] + sy * b)
    case2 = u2 - u1 <= 1; up = [(0, t) for t in range(1, u2 + 1)] + [(j, u2) for j in range(1, u1 + 1)]
    path = up
    if case2:
        assert {s[m - 1], s[m + 1]} == {back(-1, 0), back(0, -1)}, "neighbours of y"
        sg = 1 if s[m + 1] == back(-1, 0) else -1
        if sign != sg: path = [(t, 0) for t in range(1, u1 + 1)] + [(u1, j) for j in range(1, u2 + 1)]
    L = [back(*z) for z in path]
    assert L[-1] == xi and all((z[0] - xi[0]) ** 2 + (z[1] - xi[1]) ** 2 < rho2 for z in L)
    for k, z in enumerate(L):
        for d in N4:
            w = (z[0] + d[0], z[1] + d[1])
            if w in pos: assert k == 0 and pos[w] in (m, m + 2 * sign), ("bad neighbour", k, pos[w] - m)
    return case2, sum((L[0][0] + d[0], L[0][1] + d[1]) in pos for d in N4)

tot = {}; two = 0
for rad, R, reps in ((12.3, 40, 60), (15.7, 45, 60), (25.2, 60, 25), (101.5, 150, 3)):
    cnt = c2 = 0
    for _ in range(reps):
        disc = (random.uniform(-3, 3), random.uniform(-3, 3), rad); s = dense_path(R, disc); assert len(set(s)) == len(s) and all(abs(a[0] - b[0]) + abs(a[1] - b[1]) == 1 for a, b in zip(s, s[1:]))
        pos = {x: i for i, x in enumerate(s)}; P = np.array(s); lo = 100 if rad > 100 else 9
        for a in range(int(disc[0] - rad), int(disc[0] + rad) + 1):
            for b in range(int(disc[1] - rad), int(disc[1] + rad) + 1):
                if (a - disc[0]) ** 2 + (b - disc[1]) ** 2 > (rad - lo + 2) ** 2: continue
                D = ((P - (a, b)) ** 2).sum(1); q = D.min()
                if q < lo * lo: continue
                for i in np.flatnonzero(D == q):
                    if 3 < i < len(s) - 4:
                        for sign in (1, -1): cs, k = k2(s, pos, (a, b), s[i], sign); cnt += 1; c2 += cs; two += k == 2
    print(f"K2, radius of the empty disc {rad}: {cnt} pairs (xi,y,sign) correct, {c2} of them in the diagonal case")
print(f"   the second neighbour s_(m+-2) of c occurs in {two} cases")
two = 0
for u1, u2 in ((71, 71), (72, 72), (75, 75), (71, 72), (72, 73)):   # rho >= 100 with y in the diagonal directions from xi = 0
    cnt = c2 = 0; r = math.hypot(u1, u2)
    for _ in range(12):
        s = dense_path(int(r) + 12, (0, 0, r - 1e-9)); pos = {x: i for i, x in enumerate(s)}; P = np.array(s); D = (P ** 2).sum(1); q = D.min()
        for i in np.flatnonzero(D == q):
            if 3 < i < len(s) - 4:
                for sign in (1, -1): cs, k = k2(s, pos, (0, 0), s[i], sign); cnt += 1; c2 += cs; two += k == 2
    print(f"K2, empty disc of radius {r:.2f} around xi: {cnt} pairs (y,sign) correct, {c2} of them in the diagonal case")
print(f"   the second neighbour s_(m+-2) of c occurs in {two} cases")

def sigma(l, z, z1):
    """Sigma of 6.1; z, z1 boundary sites"""
    ring = lambda x: min(x[0], x[1], l - 1 - x[0], l - 1 - x[1])
    def inward(x, k):
        d = (1, 0) if x[0] == 0 else (-1, 0) if x[0] == l - 1 else (0, 1) if x[1] == 0 else (0, -1); return [(x[0] + i * d[0], x[1] + i * d[1]) for i in range(k + 1)]
    def ringpath(k, a, b, avoid):                               # along ring k from a to b, not through avoid
        c = [(i, k) for i in range(k, l - 1 - k)] + [(l - 1 - k, i) for i in range(k, l - 1 - k)] + [(i, l - 1 - k) for i in range(l - 1 - k, k, -1)] + [(k, i) for i in range(l - 1 - k, k, -1)]
        i, j = c.index(a), c.index(b); n = len(c); w1 = [c[(i + t) % n] for t in range((j - i) % n + 1)]; w2 = [c[(i - t) % n] for t in range((i - j) % n + 1)]
        w = [p for p in (w1, w2) if avoid not in p]; assert len(w) == 1; return w[0]
    beta = []; right = True; r = 10
    while r <= l - 11:
        row = [(x, r) for x in range(10, l - 10)]; beta += row if right else row[::-1]
        if r + 2 <= l - 11: beta.append((beta[-1][0], r + 1))
        right = not right; r += 2
    E = beta[-1]; e = [(E[0] - i, E[1]) for i in range(1, 6)] if E[0] == 10 else [(E[0] + i, E[1]) for i in range(1, 6)]; assert ring(e[-1]) == 5
    p1 = inward(z, 2); p1 += ringpath(2, p1[-1], (10, 2), inward(z1, 2)[-1])[1:] + [(10, i) for i in range(3, 10)]
    p2 = inward(z1, 5); arc = ringpath(5, p2[-1], e[-1], (10, 5)); p2 += arc[1:] + e[::-1][1:]
    path = p1 + beta + p2[::-1]; S = set(path); assert len(S) == len(path)
    idx = {x: i for i, x in enumerate(path)}
    for x in path:
        for d in N4:
            w = (x[0] + d[0], x[1] + d[1]); assert w not in idx or abs(idx[w] - idx[x]) == 1, "not induced"
    assert [x for x in path if ring(x) == 0] == [z, z1]
    k = next(k for k in range(6, len(arc) - 9) if ring(arc[k]) == 5 and len({arc[k + t][0] for t in range(-3, 6)}) == 1 or len({arc[k + t][1] for t in range(-3, 6)}) == 1)
    u2, u3 = arc[k], arc[k + 1]; new = []
    for rr in (4, 6):
        a, b = [[w for d in N4 for w in [(u[0] + d[0], u[1] + d[1])] if ring(w) == rr] for u in (u2, u3)]; assert len(a) == len(b) == 1; new.append((a[0], b[0]))
    ears = {x for t in new for x in t}; assert len(ears) == 4 and not ears & S
    for a, b in new:
        assert abs(a[0] - b[0]) + abs(a[1] - b[1]) == 1
        for x, u, o in ((a, u2, b), (b, u3, a)): assert {w for d in N4 for w in [(x[0] + d[0], x[1] + d[1])] if w in S or w in ears} == {u, o}, "ear"
    return len(path) + 2

cnt = 0; worst = 1
for l in (150, 151, 152, 153, 200, 333):
    bd = [(i, 0) for i in range(l)] + [(l - 1, i) for i in range(1, l)] + [(i, l - 1) for i in range(l - 1)] + [(0, i) for i in range(1, l - 1)]; cor = [(a, b) for a in (0, l - 1) for b in (0, l - 1)]
    bd = [x for x in bd if min(math.dist(x, c) for c in cor) >= 50]
    for _ in range(60):
        z, z1 = random.sample(bd, 2)
        if math.dist(z, z1) < 50: continue
        worst = min(worst, sigma(l, z, z1) / l ** 2); cnt += 1
print(f"6.1: {cnt} cases correct (induced path, two ears), at least {worst:.3f} l^2 sites (l >= 150)")

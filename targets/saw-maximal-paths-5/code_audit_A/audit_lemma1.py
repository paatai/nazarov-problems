# Curated by Paata Ivanisvili
"""Hostile audit: Lemma 1 of constructor_A.md, tested on configurations in B_n (d = 2, 3).
Random networks of thin strands (spacing 9) with noise give many good edges; edges are marked (A_e = 1) at random.
For every pivotal site x that is found (closed or open, near 0, near the boundary, outside B_n, in the bulk) the change of
Sections 3.3-3.5 is carried out, with the first / last site at distance 2, gamma, step and room of the proof, and with the
SMALLEST radius T that the proof needs.  Then (1) all changes lie in B(x,T); (2) the edge is good and pivotal: the event
is recomputed from scratch with the edge kept and with the edge deleted.  usage: audit_lemma1.py d n runs seed q"""
import sys
import numpy as np
from scipy.sparse import coo_matrix
from scipy.sparse.csgraph import breadth_first_order, connected_components
import audit_lemma3 as L3

d, n, runs, seed = map(int, sys.argv[1:5])
Q = float(sys.argv[5])                                      # density of the strands
rng = np.random.default_rng(seed)
PAD = 9
W = n + 7 + PAD
side = 2 * W + 1
E = [L3.unit(d, i) for i in range(d)]
UN = E + [L3.mul(-1, e) for e in E]
idx = lambda x: tuple(t + W for t in x)
sup = lambda x: max(map(abs, x))
grid = np.indices((side,) * d).reshape(d, -1).T - W
norm = np.abs(grid).max(1).reshape((side,) * d)
ROOMS = []
for i, e in enumerate(E):
    for f in UN:
        if f[i] == 0:
            for c in (-2, -1, 0):
                U = L3.room((0,) * d, e, f, c)
                N = (U | {L3.add(z, g) for z in U for g in UN}) - {(0,) * d, e}
                ROOMS.append((i, np.array(sorted(N))))


def good_edges(om, us, ii):
    """us: k x d array of lower ends of open edges, ii: directions"""
    g = np.zeros(len(us), bool)
    for i, N in ROOMS:
        m = np.where((ii == i) & ~g)[0]
        if len(m):
            p = us[m][:, None, :] + N[None] + W
            g[m] = ~om[tuple(np.moveaxis(p, 2, 0))].any(1)
    return g


def graph(om, A):
    """sites and edges of H inside B_n; returns site list, map, edges, flags"""
    inside = om & (norm <= n)
    s = np.argwhere(inside) - W
    num = -np.ones(om.shape, int)
    num[tuple((s + W).T)] = np.arange(len(s))
    us, ii, a, b = [], [], [], []
    for i, e in enumerate(E):
        t = s + np.array(e)
        ok = inside[tuple((t + W).T)]
        us.append(s[ok]); ii.append(np.full(ok.sum(), i)); a.append(np.where(ok)[0]); b.append(num[tuple((t[ok] + W).T)])
    us, ii, a, b = map(np.concatenate, (us, ii, a, b))
    mark = A[(ii,) + tuple((us + W).T)]
    good = np.zeros(len(us), bool)
    w = np.where(mark)[0]
    good[w] = good_edges(om, us[w], ii[w])
    keep = ~(mark & good)
    return s, num, a[keep], b[keep], us[~keep], ii[~keep]


def clusters(om, A):
    s, num, a, b, du, di = graph(om, A)
    k = len(s)
    G = coo_matrix((np.ones(len(a)), (a, b)), (k, k)).tocsr()
    lab = connected_components(G, False)[1]
    o = num[idx((0,) * d)]
    bd = np.abs(s).max(1) == n
    return s, num, G, lab, o, bd, du, di


def event(om, A):
    s, num, G, lab, o, bd, _, _ = clusters(om, A)
    return o >= 0 and bool((lab[bd] == lab[o]).any())


def path_to_boundary(om, A):
    s, num, G, lab, o, bd, _, _ = clusters(om, A)
    order, pred = breadth_first_order(G, o, False)
    t = next(i for i in order if bd[i])
    p = [t]
    while p[-1] != o:
        p.append(pred[p[-1]])
    return [tuple(int(v) for v in s[i]) for i in p[::-1]]


def eset(A, u, v, val):
    d_ = L3.sub(v, u)
    if sum(d_) < 0:
        u, d_ = v, L3.mul(-1, d_)
    A[(E.index(d_),) + idx(u)] = val


def near(om, B):
    """indices of the sites at distance <= 2 from B"""
    r = [range(l - 2, h + 3) for l, h in zip(B.lo, B.hi)]
    return [z for z in L3.itertools.product(*r) if B.dist(z) <= 2]


def surgery(om, A, x):
    """om, A with x pivotal; returns case, radius, om', A', edge"""
    o1, o0 = om.copy(), om.copy()
    o1[idx(x)], o0[idx(x)] = True, False
    m = sup(x)
    mode = 'outside' if m > n else 'near 0' if m <= 12 else 'near boundary' if m >= n - 12 else 'bulk'
    T = {'outside': 9, 'near 0': 52, 'near boundary': 60, 'bulk': 20}[mode]
    A0 = A.copy()
    sl = tuple(slice(max(t - T + W, 0), t + T + W) for t in x)
    for i in range(d):                                      # edges with both ends in B(x,T)
        s2 = tuple(slice(q.start, q.stop + (j != i)) for j, q in enumerate(sl))
        A0[(i,) + s2] = False
    if event(o0, A0):
        diff = np.argwhere(A & ~A0)
        cur = A.copy()
        lo, hi = 0, len(diff)                               # monotone: bisection for the edge at which the event starts
        while hi - lo > 1:
            mid = (lo + hi) // 2
            cur = A.copy(); cur[tuple(diff[:mid].T)] = False
            lo, hi = (lo, mid) if event(o0, cur) else (mid, hi)
        cur = A.copy(); cur[tuple(diff[:lo].T)] = False
        i, u = diff[lo][0], tuple(int(t) - W for t in diff[lo][1:])
        return mode + ', step 1', T, o0, cur, (u, L3.add(u, E[i]))
    assert m <= n, 'outside case must end in step 1'
    p = path_to_boundary(o1, A0)
    om2 = om.copy()
    if mode == 'near 0':
        B = L3.Box((-30,) * d, (30,) * d)
        b = [z for z in p if B.dist(z) <= 2][-1]
        assert B.dist(b) == 2 and B.has(x)
        path, st, _, _, _ = L3.lemma2(B, (0,) * d, B.proj(b))
        new, keep = path + [L3.add(B.proj(b), L3.rnd.choice(sorted(B.S(b))))], {b}
    elif mode == 'bulk':
        B = L3.Box(tuple(t - 10 for t in x), tuple(t + 10 for t in x))
        i = p.index(x)
        a = [z for z in p[:i] if B.dist(z) <= 2][0]
        b = [z for z in p[i + 1:] if B.dist(z) <= 2][-1]
        assert B.dist(a) == B.dist(b) == 2 and sum(map(abs, L3.sub(a, b))) > 1
        new, st, _, _, _ = L3.construct(B, a, b)
        keep = {a, b}
    else:
        i = L3.rnd.choice([i for i in range(d) if abs(x[i]) >= n - 12])
        lo = [L3.rnd.randint(max(-n, t - 40), min(t, n - 40)) for t in x]
        lo[i] = n - 40 if x[i] > 0 else -n
        B = L3.Box(tuple(lo), tuple(t + 40 for t in lo))
        k = next(j for j, z in enumerate(p) if sup(z) == n)
        p = p[:k + 1]
        a = [z for z in p[:p.index(x)] if B.dist(z) <= 2][0]
        v = B.proj(a)
        w = tuple((n if x[i] > 0 else -n) if j == i else t for j, t in enumerate(v))
        g = L3.add(v, L3.rnd.choice(sorted(B.S(a))))
        assert sup(v) < n and sup(g) < n and B.dist(a) == 2 and B.has(x)
        path, st, _, _, case = L3.lemma2(B, v, w)
        assert sum(sup(z) == n for z in path) == 1
        new, keep = [g] + path, {a}
    for z in near(om, B):
        if z not in keep:
            om2[idx(z)] = False
    for z in new:
        om2[idx(z)] = True
    return mode, T, om2, A0, st


def network():
    s = 9
    om = np.zeros((side,) * d, bool)
    q = Q
    ticks = [t for t in range(-W, W + 1) if t % s == 0]
    for i in range(d):
        for v in L3.itertools.product(ticks, repeat=d):
            if rng.random() < q:
                for k in range(s + 1):
                    z = L3.add(v, L3.mul(k, E[i]))
                    if sup(z) <= W:
                        om[idx(z)] = True
    om |= rng.random(om.shape) < .012
    om &= norm <= n + 7
    om[idx((0,) * d)] = True
    return om, rng.random((d,) + om.shape) < MARK


def verify(om, A, x):
    """carries out the change for the pivotal site x; returns case, verdict, details"""
    mode, T, w1, A1, (u, v) = surgery(om, A, x)
    ch = np.argwhere(w1 != om) - W
    ce = np.argwhere(A1 != A)[:, 1:] - W
    r = max([np.abs(c - np.array(x)).max() for c in (ch, ce) if len(c)] + [0])
    low = u if sum(L3.sub(v, u)) > 0 else v
    g = good_edges(w1, np.array([low]), np.array([[abs(t) for t in L3.sub(v, u)].index(1)]))[0]
    A2 = A1.copy(); eset(A2, u, v, False); yes = event(w1, A2)
    eset(A2, u, v, True); no = event(w1, A2)
    ok = r <= T and g and yes and not no and max(sup(L3.sub(u, x)), sup(L3.sub(v, x))) <= T
    return mode, ok, ((u, v), r, bool(g), yes, no)


def outside_example():
    """a site outside B_n that is pivotal: it alone makes a marked edge of a straight strand not good"""
    tail = (0,) * (d - 2)
    om, A = np.zeros((side,) * d, bool), np.zeros((d,) + (side,) * d, bool)
    for k in range(n + 1):
        om[idx((k, 0) + tail)] = True
    om[idx((n - 4, 4) + tail)] = True                       # spoils c = -2, -1 above the strand
    for j in range(1, d):
        for s in (1, -1):
            if (j, s) != (1, 1):
                om[idx(L3.add((n - 2,) + (0,) * (d - 1), L3.unit(d, j, 4 * s)))] = True
    A[(0,) + idx((n - 2, 0) + tail)] = True
    x = (n + 1, 4) + tail
    o1 = om.copy(); o1[idx(x)] = True
    assert event(o1, A) and not event(om, A), 'x is not pivotal'
    return verify(om, A, x)


print('pivotal site outside B_n:', outside_example())
MARK = {2: .02, 3: .02}[d]
stat, fails = {}, 0
for run in range(runs):
    om, A = network()
    s, num, G, lab, o, bd, du, di = clusters(om, A)
    ev = bool((lab[bd] == lab[o]).any())
    cand, far = [], []
    if ev:                                                  # open sites whose closing destroys the event
        p = path_to_boundary(om, A)
        end = [i for i in range(1, len(p)) if sup(p[i]) >= n - 12]
        cand = [p[i] for i in sorted({*range(1, min(40, len(p)), 4), *end[::2], *range(1, len(p), 9)})]
    else:                                                   # closed sites next to both clusters, or that spoil a deleted edge
        hit = np.unique(lab[bd])
        c0, c1 = lab == lab[o], np.isin(lab, hit)
        m0, m1 = np.zeros(om.shape, bool), np.zeros(om.shape, bool)
        for c, m in ((c0, m0), (c1, m1)):
            for e in UN:
                t = s[c] + np.array(e) + W
                m[tuple(t.T)] = True
        cand = [tuple(int(t) for t in z - W) for z in np.argwhere(m0 & m1 & ~om)]
        for u, i in zip(du, di):
            a, b = num[tuple(u + W)], num[tuple(u + np.array(E[i]) + W)]
            if (c0[a] and c1[b]) or (c0[b] and c1[a]):
                for j, N in ROOMS:
                    if j == i:
                        for z in N[rng.permutation(len(N))[:6]]:
                            cand.append(tuple(int(t) for t in z + u))
                        if sup(u) >= n - 7:                 # sites outside B_n that spoil this edge
                            far += [y for y in (tuple(int(t) for t in z + u) for z in N) if n < sup(y) <= n + 7]
    rng.shuffle(cand)
    cand.sort(key=lambda x: -min(sup(x), n - 12))           # sites near and outside the boundary first
    rng.shuffle(far)
    for x in [tuple(y) for y in far[:12]] + list(cand[:30]):
        x = tuple(int(t) for t in x)
        if sup(x) > n + 7:
            continue
        o2 = om.copy(); o2[idx(x)] ^= True
        if event(o2, A) == ev:
            continue
        mode, ok, info = verify(om, A, x)
        stat[mode] = stat.get(mode, 0) + 1
        if not ok:
            fails += 1
            print('FAIL', mode, x, info, flush=True)
print(f'd={d}, n={n}, q={Q}, configurations {runs}: pivotal sites treated {sum(stat.values())} {dict(sorted(stat.items()))}, failures {fails}')

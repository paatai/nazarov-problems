# Curated by Paata Ivanisvili
# Evidence only: carries out the construction of Lemma 2.1 (re-linking in an l1-ball) for random dense port sets and random pairings and verifies the result.
import sys, random, itertools
from collections import deque
def layer(d, m):
    if d == 1: return [(m,), (-m,)] if m else [(0,)]
    return [(a,)+r for a in range(-m, m+1) for r in layer(d-1, m-abs(a))]
def top(x):
    M = max(map(abs, x)); return next(i for i, v in enumerate(x) if abs(v) == M)
def add(x, i, c): return x[:i]+(x[i]+c,)+x[i+1:]
def sg(v): return 1 if v > 0 else -1
def inner(x): i = top(x); return add(x, i, -sg(x[i]))                    # phi
def level(x):
    i = top(x); return min(abs(x[i])-abs(x[k])-(k < i) for k in range(len(x)) if k != i)
def moves(x):
    i = top(x); return [add(add(x, i, sg(x[i])), k, -sg(x[k])) for k in range(len(x)) if k != i and x[k]]
def chains(L):                                                          # vertex-disjoint chains from the deficient sites (level 0) to levels 4, 5
    D = [x for x in L if level(x) == 0]; nxt, prv = {}, {}
    for x in D: assert top(inner(x)) != top(x)
    for s in D:
        # augmenting search on states (x, 'in') / (x, 'out')
        start = (s, 1); par = {start: None}; q = deque([start]); end = None
        while q and end is None:
            v = q.popleft(); x, out = v
            if out:
                for y in moves(x):
                    if nxt.get(x) != y and (y, 0) not in par:
                        par[(y, 0)] = v; q.append((y, 0))
                if x in prv or x in nxt:                                # x is used: may cancel the vertex arc backwards
                    if (x, 0) not in par and x in prv: par[(x, 0)] = v; q.append((x, 0))
            else:
                used = x in prv
                if not used:
                    if level(x) >= 4: end = v; break
                    if (x, 1) not in par: par[(x, 1)] = v; q.append((x, 1))
                else:                                                    # go back along the incoming arc
                    p = prv[x]
                    if (p, 1) not in par: par[(p, 1)] = v; q.append((p, 1))
        if end is None: return None, len(D)
        path = []; v = end
        while v: path.append(v); v = par[v]
        path.reverse(); addarc, delarc = [], []
        for a, b in zip(path, path[1:]):
            if a[1] == 1 and b[1] == 0 and a[0] != b[0]: addarc.append((a[0], b[0]))
            if a[1] == 0 and b[1] == 1 and a[0] != b[0]: delarc.append((b[0], a[0]))
        for a, b in delarc: del nxt[a]; del prv[b]
        for a, b in addarc: nxt[a] = b; prv[b] = a
    res = []
    for s in D:
        c = [s]
        while c[-1] in nxt: c.append(nxt[c[-1]])
        assert len(c) >= 3 and level(c[-1]) >= 4; res.append(c)
    allv = [x for c in res for x in c]; assert len(set(allv)) == len(allv)
    return res, len(D)
class State:
    def __init__(s): s.partner, s.tail, s.links, s.inner = {}, {}, [], set()     # live end label -> partner label; label = original port
    def join(s, a, b, path):
        assert s.partner.get(a) != b
        pa, pb = s.partner.pop(a), s.partner.pop(b)
        if pa is not None: s.partner[pa] = pb
        if pb is not None: s.partner[pb] = pa
        s.links.append((a, b, path))
def step(st, m, d, pos, L):                                              # layer step L_m -> L_{m-1}; pos: site -> label
    ch, nD = chains(L); assert ch is not None, 'flow fails m=%d' % m
    new, used, instair, nl = {}, [], set(), 0
    for c in ch:
        instair.update(c); y = [None]+[inner(x) for x in c[1:]]; live = [x in pos for x in c]
        if all(live):
            j = 0 if st.partner.get(pos[c[0]]) != pos[c[1]] else 1
            a, b = pos[c[j]], pos[c[j+1]]; st.join(a, b, st.tail[a]+[y[j+1]]+st.tail[b][::-1]); used += [c[j], c[j+1], y[j+1]]; nl += 1
            asg = [(x, y[t+1] if t < j else y[t]) for t, x in enumerate(c) if t not in (j, j+1)]
        else:
            g = live.index(False); asg = [(x, y[t+1] if t < g else y[t]) for t, x in enumerate(c) if live[t]]
        for x, z in asg: assert sum(abs(p-q) for p, q in zip(x, z)) == 1; assert z not in new; new[z] = pos[x]
    for x, a in pos.items():
        if x not in instair: z = inner(x); assert z not in new; new[z] = a
    for z, a in new.items():
        if a in st.inner: st.tail[a] = [z]
        else: st.tail[a] = st.tail[a]+[z]
    assert not (set(new) & set(used)); return new, used, nl
def run(d, M, dens, seed, case):
    rnd = random.Random(seed); L = {m: layer(d, m) for m in (M,)}
    X = [x for x in L[M] if rnd.random() < dens]
    if (len(X) % 2 == 0) == (case == 'I'): X.pop()
    rnd.shuffle(X); st = State(); order = X[:]
    if case == 'I': st.partner[X[0]] = None; X = X[1:]
    if rnd.random() < .5: X.sort()                                       # neighbouring partners (adversarial)
    for a, b in zip(X[::2], X[1::2]): st.partner[a] = b; st.partner[b] = a
    outside = dict(st.partner); pos = {x: x for x in order}; st.tail = {x: [x] for x in order}; m = M; hist = [len(pos)]; dead = set(); lines = None
    while True:
        if case == 'E' and lines is None and m < M:
            for z in itertools.product(range(-(M//6), M//6+1), repeat=d-1):
                w = add(z, 0, 1); p, q = [(m-sum(map(abs, t)),)+t for t in (z, w)]
                if p not in pos and q not in pos and level(p) > 5 and level(q) > 5:
                    lines = (z, w); A, B = ('in', 1), ('in', 2); st.inner = {A, B}; st.partner[A] = B; st.partner[B] = A; pos[p], pos[q] = A, B; st.tail[A], st.tail[B] = [p], [q]; break
        final = len(pos) == (2 if case == 'E' else 1) and (case == 'I' or lines is not None)
        if m < M//2: return None, hist
        used = set(dead_sites(dead, m-1)+dead_sites(dead, m-2))
        pos, u1, n1 = step(st, m, d, pos, layer(d, m)); up = {a: x for x, a in pos.items()}
        L1 = layer(d, m-1); pos, u2, n2 = step(st, m-1, d, pos, L1); lo = {a: x for x, a in pos.items()}
        obs = set(u1+u2); m -= 2
        if final and case == 'I': break
        H = set(L1) | set(layer(d, m)); H -= used; root = next(iter(sorted(H))); par = {}
        colof = {}
        for a in lo: colof[up[a]] = a; colof[lo[a]] = a; assert up[a] in H and lo[a] in H
        seen = {root}; dq = deque([root]); par[root] = None; seq = []
        if root in colof:
            a = colof[root]; o = lo[a] if root == up[a] else up[a]; seen.add(o); par[o] = root; dq.append(o)
        while dq:                                                        # spanning tree containing all column edges
            x = dq.popleft(); seq.append(x)
            for i in range(d):
                for c in (1, -1):
                    y = add(x, i, c)
                    if y in H and y not in seen:
                        seen.add(y); par[y] = x; dq.append(y)
                        if y in colof:
                            a = colof[y]; o = lo[a] if y == up[a] else up[a]; assert o not in seen; seen.add(o); par[o] = y; dq.append(o)
        assert len(seen) == len(H), 'H not connected'
        depth = {root: 0}
        for x in seq:
            if x != root: depth[x] = depth[par[x]]+1
        cap = {}                                                         # marks collected in subtrees: list of (kind, label, path to the vertex)
        child = {}
        for x in seq: child.setdefault(par[x], []).append(x)
        nl = 0
        for x in sorted(seq, key=lambda t: -depth[t]):
            bag = [];
            for y in child.get(x, []): bag += [(k, a, p+[x]) for k, a, p in cap.pop(y)]
            if x in colof: bag = bag+[('c', colof[x], [x])] if not any(k == 'c' and a == colof[x] for k, a, p in bag) else bag
            elif x in obs: bag.append(('o', None, [x]))
            labels = {a for k, a, p in bag if k == 'c'}; nm = len(labels)+sum(k == 'o' for k, a, p in bag)
            need = 2 if final else 3
            # a column edge is contracted: decide only at the upper vertex of a column edge
            if x in colof:
                a = colof[x]; o = lo[a] if x == up[a] else up[a]
                if par.get(x) == o: cap[x] = bag; continue
            if nm >= need:
                if not any(k == 'o' for k, a, p in bag):
                    ok = link_in_subtree(st, bag, x, colof, up, lo, par, final)
                    if ok:
                        nl += 1
                        for a in ok:
                            if a in st.inner: dead.add(lines[0] if a == ('in', 1) else lines[1])
                            pos.pop(lo[a])
                bag = []
            cap[x] = bag
        hist.append(len(pos))
        if final: break
    return verify(st, outside, d, M, m, case, pos), hist
def dead_sites(dead, m): return [(m-sum(map(abs, z)),)+z for z in dead]
def link_in_subtree(st, bag, v, colof, up, lo, par, final):
    cols = {}
    for k, a, p in bag:
        if a not in cols or len(p) < len(cols[a]): cols[a] = p
    lab = list(cols)
    def tree_path(a, b):
        pa = anc(up[a], v, par); pb = anc(up[b], v, par); sb = {x: i for i, x in enumerate(pb)}
        i = next(i for i, x in enumerate(pa) if x in sb); return pa[:i+1]+pb[:sb[pa[i]]][::-1]
    for a in lab:
        for b in lab:
            if a == b or (st.partner.get(a) == b and not final): continue
            P = tree_path(a, b); own = {up[a], lo[a], up[b], lo[b]}
            if any(x in colof and x not in own for x in P): continue
            while P[1] in (up[a], lo[a]): P = P[1:]
            while P[-2] in (up[b], lo[b]): P = P[:-1]
            def tail(e, site):
                if e in st.inner: return [lo[e], up[e]] if site == up[e] else [lo[e]]
                t = st.tail[e]; return t[:-1] if site == up[e] else t
            path = tail(a, P[0])+P[1:-1]+tail(b, P[-1])[::-1]
            if final: st.links.append((a, b, path)); st.partner = {}
            else: st.join(a, b, path)
            return (a, b)
    return None
def anc(x, v, par):
    r = [x]
    while r[-1] != v:
        r.append(par[r[-1]])
    return r
def verify(st, outside, d, M, m, case, pos):
    seen = set(); mate = {}
    for a, b, p in st.links:
        assert all(sum(abs(s-t) for s, t in zip(x, y)) == 1 for x, y in zip(p, p[1:])), 'step'
        assert not (seen & set(p)) and len(set(p)) == len(p), 'disjoint'; seen |= set(p)
        assert all(m <= sum(map(abs, x)) <= M for x in p); mate[a] = b; mate[b] = a
        for e, s in ((a, p[0]), (b, p[-1])): assert e in st.inner or s == e
    part = dict(outside)
    if case == 'E': part[('in', 1)] = ('in', 2); part[('in', 2)] = ('in', 1)
    n = len(part)
    if case == 'E':
        s = next(iter(part)); x = s; c = 0
        while True:
            x = mate[part[x]]; c += 2
            if x == s: break
        assert c == n, 'one cycle'
    else:
        s = next(a for a in part if part[a] is None); x = s; c = 1
        while x in mate: x = part[mate[x]]; c += 2
        assert c == n, 'one path'; assert len(pos) == 1
    return True
if __name__ == '__main__':
    print('Curated by Paata Ivanisvili')
    for d, ms in ((2, (20, 50)), (3, (24, 40, 60)), (4, (20, 26))):
        for m in ms:
            L = layer(d, m); c, n = chains(L); print('chains d=%d m=%d |L_m|=%d deficient=%d disjoint chains: %s' % (d, m, len(L), n, 'yes' if c is not None else 'NO'), flush=True)
    for d, M, dens, reps in ((2, 60, 1.0, 6), (2, 60, .6, 6), (3, 60, 1.0, 4), (3, 60, .9, 4), (3, 60, .4, 4), (4, 26, 1.0, 2), (4, 26, .7, 2)):
        for seed in range(reps):
            case = 'EI'[seed % 2]; r, h = run(d, M, dens, seed, case)
            print('relink d=%d M=%d density=%.1f seed=%d case %s: %s, live ends after the double layers: %s' % (d, M, dens, seed, case, 'verified' if r else 'too few layers', h), flush=True)

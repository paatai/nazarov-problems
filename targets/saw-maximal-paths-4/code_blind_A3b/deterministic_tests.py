# Curated by Paata Ivanisvili
# Tests of deterministic facts used in blind_reconstruction_A3b.md: (2.2), (3.1), (8.3), Lemma 4.1(b).
import random, itertools
from collections import deque
random.seed(20261222)

def nbrs(x, box):
    for k in range(len(x)):
        for e in (-1, 1):
            y = x[:k] + (x[k] + e,) + x[k+1:]
            if all(0 <= y[i] < box[i] for i in range(len(x))): yield y
def comps(S, box, star=False):
    S = set(S); out = []
    while S:
        q = [S.pop()]; c = {q[0]}
        while q:
            x = q.pop()
            it = nbrs(x, box) if not star else (tuple(a+b for a, b in zip(x, v)) for v in itertools.product((-1, 0, 1), repeat=len(x)))
            for y in it:
                if y in S: S.remove(y); c.add(y); q.append(y)
        out.append(c)
    return out
diam = lambda S: max(max(x[k] for x in S) - min(x[k] for x in S) for k in range(len(next(iter(S)))))

def test_22(trials):
    bad = 0; n = 0
    for _ in range(trials):
        d = random.choice((2, 2, 3)); N = random.randint(4, 9) if d == 2 else random.randint(3, 5)
        box = (N,)*d; V = list(itertools.product(range(N), repeat=d))
        A = max(comps([x for x in V if random.random() < random.choice((.5, .65, .8))], box) or [set(V[:1])], key=len)
        for Th in comps(set(V) - A, box):
            S = {x for x in A if any(y in Th for y in nbrs(x, box))}
            S2 = {x for x in Th if any(y in A for y in nbrs(x, box))}
            for s in (S, S2):
                n += 1
                if len(comps(s, box, True)) != 1 or len(s) < min(diam(A), diam(Th), N): bad += 1
    return n, bad

def good(op, m, d):                      # block 0 in the cube of side 3m, coordinates 0..3m-1
    box = (3*m,)*d; big = [c for c in comps(op, box) if diam(c) >= m/4]
    if len(big) != 1: return False
    for j in itertools.product(range(3), repeat=d):
        sub = {x for x in op if all(m*j[k] <= x[k] < m*(j[k]+1) for k in range(d))}
        if not any(diam(c) >= m/4 for c in comps(sub, box)): return False
    return True
def test_31(trials):
    n = bad = 0
    for _ in range(trials):
        d = random.choice((2, 2, 2, 3)); m = random.choice((5, 7, 9)) if d == 2 else 5
        p = random.uniform(.68, .85) if d == 2 else random.uniform(.45, .7)
        op = {x for x in itertools.product(range(3*m), repeat=d) if random.random() < p}
        if not good(op, m, d): continue
        lo = [random.randint(0, 2) for _ in range(d)]; hi = [random.randint(lo[k], 2) for k in range(d)]
        H = {x for x in itertools.product(range(3*m), repeat=d) if all(m*lo[k] <= x[k] < m*(hi[k]+1) for k in range(d))}
        n += 1; bad += not good(op | H, m, d)
    return n, bad

def maxflow_from(adj, A, B, start):      # vertex-disjoint A-B paths, augmenting a given system (list of paths)
    nxt = {}; prv = {}; used = set(); first = set(); last = set()
    for P in start:
        first.add(P[0]); last.add(P[-1]); used.update(P)
        for a, b in zip(P, P[1:]): nxt[a] = b; prv[b] = a
    while True:                          # residual graph on (v,in),(v,out)
        q = deque(); par = {}
        for a in A:
            if a not in first: par[(a, 0)] = None; q.append((a, 0))
        end = None
        while q and end is None:
            v, side = q.popleft()
            mv = []
            if side == 0:                # arrived at the in-copy
                if v not in used: mv.append((v, 1))
                elif v in prv: mv.append((prv[v], 1))
            else:
                if v in B and v not in last: end = (v, 1); break
                mv += [(w, 0) for w in adj[v] if nxt.get(v) != w]
                if v in used: mv.append((v, 0))
            for s in mv:
                if s not in par: par[s] = (v, side); q.append(s)
        if end is None: break
        path = [end]
        while par[path[-1]] is not None: path.append(par[path[-1]])
        path.reverse()
        edges = {(a, b) for a, b in nxt.items()}; F = set(first); L = set(last); F.add(path[0][0]); L.add(path[-1][0])
        for (a, sa), (b, sb) in zip(path, path[1:]):
            if sa == 1 and sb == 0 and a != b: edges.add((a, b))
            elif sa == 0 and sb == 1 and a != b: edges.discard((b, a))
        nxt = dict(edges); prv = {b: a for a, b in edges}; first, last = F, L
        used = set(first) | set(last) | set(nxt) | set(prv)
    return first, last, nxt
def test_83(trials):
    n = bad = 0
    for _ in range(trials):
        N = random.randint(4, 7); box = (N, N); op = [x for x in itertools.product(range(N), repeat=2) if random.random() < .75]
        o = set(op); adj = {x: [y for y in nbrs(x, box) if y in o] for x in op}
        A = {x for x in op if x[0] == 0}; B = {x for x in op if x[0] == N-1} | {x for x in op if x[0] > 1 and random.random() < .2}
        B -= A; start = []; occ = set()
        for a in sorted(A, key=lambda _: random.random()):      # greedy random system of A-B paths
            if random.random() < .5: continue
            par = {a: None}; q = deque([a]); e = None
            while q:
                v = q.popleft()
                if v in B: e = v; break
                ns = adj[v][:]; random.shuffle(ns)
                for w in ns:
                    if w not in par and w not in occ and w not in A: par[w] = v; q.append(w)
            if e is None: continue
            P = [e]
            while par[P[-1]] is not None: P.append(par[P[-1]])
            P.reverse(); start.append(P); occ.update(P)
        f0, l0 = {P[0] for P in start}, {P[-1] for P in start}
        f, l, nx = maxflow_from(adj, A, B, start); fm, lm, _ = maxflow_from(adj, A, B, [])
        n += 1; bad += not (f0 <= f and l0 <= l and len(l) == len(lm))
    return n, bad

def test_41(trials):                     # two vertices not separated from a cycle O by one vertex: path through >= |O|/2 sites of O
    n = bad = 0
    for _ in range(trials):
        N = random.randint(5, 6); box = (N, N); ring = [(1, j) for j in range(1, N-1)] + [(i, N-2) for i in range(2, N-1)] + [(N-2, j) for j in range(N-3, 0, -1)] + [(i, 1) for i in range(N-3, 1, -1)]
        O = set(ring); op = O | {x for x in itertools.product(range(N), repeat=2) if random.random() < .7}
        out = [x for x in op if x not in O and (x[0] in (0, N-1) or x[1] in (0, N-1))]
        if len(out) < 2: continue
        a, b = random.sample(out, 2); adj = {x: [y for y in nbrs(x, box) if y in op] for x in op}
        def reach(y):
            S = {v for v in (a, b) if v != y}; q = list(S)
            while q:
                v = q.pop()
                if v in O: return True
                for w in adj[v]:
                    if w != y and w not in S: S.add(w); q.append(w)
            return False
        if not all(reach(y) for y in op): continue
        best = 0; stack = [(a, frozenset([a]))]; cnt = 0
        while stack:                          # exhaustive search, stopped as soon as the bound is reached
            v, S = stack.pop(); cnt += 1
            if v == b: best = max(best, len(S & O)); 
            if best >= len(O)//2: break
            if v == b: continue
            for w in adj[v]:
                if w not in S: stack.append((w, S | {w}))
        n += 1; bad += best < len(O)//2
    return n, bad
for name, f, t in (("(2.2) boundary *-connected and large", test_22, 6000), ("(3.1) opening whole blocks keeps a block good", test_31, 1500), ("(8.3) augmentation keeps the ends, maximal size", test_83, 4000), ("4.1(b) detour through half of a cycle", test_41, 1500)):
    n, bad = f(t); print("%-50s cases %6d  failures %d" % (name, n, bad), flush=True)

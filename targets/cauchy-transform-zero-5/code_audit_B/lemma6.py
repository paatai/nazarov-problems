# Curated by Paata Ivanisvili
# Lemma 6, Steps 1-3, implemented with exact rational arithmetic.  Input: a random comb with many intervals (it plays the role of an
# arbitrary comb; its intervals have nothing to do with the grid).  Output: the finite comb of Step 3.  Test: (C2)-(C5) hold exactly,
# for every d and every grid N, also for coarse grids; and the distances of Step 4.
import random
from fractions import Fraction as Q
def rand_comb(rng, pairs):
    """random node tree; blocks (pairs and lower classes) are inserted in random order, each as a consecutive block: all non-crossing cases"""
    cnt = [0]
    def node(level, budget):
        own = rng.randint(1, max(1, min(4, budget))); budget -= own; kids = []
        while budget > 0 and rng.random() < .8:
            b = rng.randint(1, budget); budget -= b; kids.append(node(level-Q(rng.randint(1, 60), 40), b))
        items = [('p', None)]*own+[('k', w) for w in kids]; rng.shuffle(items); w = []
        for kind, x in items:
            if kind == 'p': cnt[0] += 1; x = [(cnt[0], [level]), (cnt[0], [level])]
            else:
                tag = object(); x = [(i, p+[(tag, level)]) for i, p in x]; r = rng.randrange(len(x)); x = x[r:]+x[:r]
            i = rng.randint(0, len(w)); w = w[:i]+x+w[i:]
        return w
    w = node(Q(0), pairs); L = {i: Q(rng.randint(1, 50), rng.choice([7, 11, 13, 40])) for i, _ in w}
    # J of two letters: level of the lowest node that contains both
    n = len(w); H = [p[0] for _, p in w]; first = {}; st = [0]*n
    for a, (i, _) in enumerate(w):
        if i in first: st[a] = first[i]; st[first[i]] = a
        else: first[i] = a
    def J(a, b):
        pa, pb = w[a][1], w[b][1]
        if w[a][0] == w[b][0]: return H[a]
        # chains of (tag, level): node of a, then parents.  common ancestor
        ca = [('own', H[a])]+pa[1:]; cb = [('own', H[b])]+pb[1:]
        ta = [t for t, _ in pa[1:]]; tb = [t for t, _ in pb[1:]]
        # number of common tags at the outer end
        k = 0
        while k < min(len(ta), len(tb)) and ta[-1-k] is tb[-1-k]: k += 1
        lev = [H[a]]+[l for _, l in pa[1:]]
        return lev[len(ta)-k]
    return [L[i] for i, _ in w], st, H, [[J(a, b) for b in range(n)] for a in range(n)]
def ok_comb(st, H, J):
    n = len(st); sep = lambda a, b, x: (min(a, b) < x < max(a, b)); err = []
    for a in range(n):
        if J[a][a] != H[a] or st[st[a]] != a or st[a] == a: err.append('C1')
        for b in range(n):
            if J[a][b] != J[b][a] or J[a][b] < H[a] or J[st[a]][b] != J[a][b]: err.append('C2')
            if len({a, b, st[a], st[b]}) == 4 and sep(a, st[a], b) != sep(a, st[a], st[b]): err.append('C3')
    vals = sorted({x for r in J for x in r})
    for a in range(n):
        lo, hi = min(a, st[a]), max(a, st[a]); ins = range(lo+1, hi); out = [x for x in range(n) if x < lo or x > hi]
        for x in ins:
            for y in out:
                if J[a][x] > J[x][y] or J[a][y] > J[x][y]: err.append('C4')
    for t in vals:                       # classes {J <= t}: equivalence relation and non-crossing <=> (C2 ultrametric), (C5)
        cl = [None]*n; c = 0
        for a in range(n):
            if H[a] <= t and cl[a] is None:
                for b in range(n):
                    if J[a][b] <= t:
                        if cl[b] is not None: err.append('ultra')
                        cl[b] = c
                c += 1
        for k in range(c):
            K = [a for a in range(n) if cl[a] == k]
            if any(J[a][b] > t for a in K for b in K): err.append('ultra')
            for p in range(len(K)):
                q = K[(p+1) % len(K)]; gap = set(range(K[p]+1, q)) if q > K[p] else set(range(K[p]+1, n)) | set(range(0, q))
                for b in gap:
                    if cl[b] is not None and any(cl[x] == cl[b] and x not in gap for x in range(n)): err.append('C5')
    return err
def lemma6(L, st, H, J, d, N):
    n = len(L); pos = [Q(0)]
    for x in L: pos.append(pos[-1]+x)
    S = pos[-1]; B = max(map(max, J)); h = S/N
    lo = min(H); s = sorted(H); t = [B+d]
    while sum(L[a] for a in range(n) if H[a] < t[-1]) >= d and t[-1] > lo: t.append(t[-1]-d)
    t.append(t[-1]-d) if len(t) < 2 else None
    t.reverse(); k = len(t)-1
    cls = []                                                     # classes of level t_j
    for j in range(k+1):
        seen = set(); C = []
        for a in range(n):
            if H[a] < t[j] and a not in seen: K = frozenset(b for b in range(n) if J[a][b] < t[j]); seen |= K; C.append(K)
        cls.append(C)
    assert cls[k] == [frozenset(range(n))]
    m = lambda K: sum(L[a] for a in K); keep = [set() for _ in range(k+1)]; keep[k] = {cls[k][0]}
    for j in range(1, k):
        C = sorted(cls[j], key=m); r = Q(0)
        for K in C:
            if r+m(K) < d/k: r += m(K)
            else: keep[j].add(K)
    for j in range(1, k):
        for K in keep[j]: keep[j+1].add(next(K2 for K2 in cls[j+1] if K <= K2))
    typ = []
    for a in range(n):
        j = next(j for j in range(1, k+1) if any(a in K for K in keep[j])); typ.append((j, next(K for K in keep[j] if a in K)))
    def Jt(T, U):
        for i in range(max(T[0], U[0]), k+1):
            if any(T[1] <= K and U[1] <= K for K in keep[i]): return t[i]
    ov = lambda x0, x1, a: max(Q(0), min(x1, pos[a+1])-max(x0, pos[a]))
    T = [None]*N
    for c in range(N):
        me = {}
        for a in range(n):
            o = ov(c*h, (c+1)*h, a)
            if o: me[typ[a]] = me.get(typ[a], 0)+o
        b = max(me, key=lambda z: me[z])
        if me[b] > (1-d)*h: T[c] = b
    p = {}
    for a in range(n):                                           # piece a -> piece st[a] by reflection
        b = st[a]
        for c in range(N):
            x0, x1 = max(c*h, pos[a]), min((c+1)*h, pos[a+1])
            if x0 >= x1 or T[c] != typ[a]: continue
            y1, y0 = pos[b]+pos[a+1]-x0, pos[b]+pos[a+1]-x1       # image interval (y0,y1)
            for e in range(int(y0/h), min(N-1, int(y1/h))+1):
                o = min(y1, (e+1)*h)-max(y0, e*h)
                if o > 0 and e != c and T[e] == T[c]: p[c, e] = p.get((c, e), 0)+o
    assert all(p[c, e] == p[e, c] for c, e in p)
    P = []                                                       # pieces: (interval, partner interval or 'r1','r2', length)
    for c in range(N):
        part = [e % N for e in range(c+1, c+N) if (c, e % N) in p]; rest = h
        for e in reversed(part): P.append((c, e, p[c, e])); rest -= p[c, e]
        assert rest >= 0
        if rest > 0: P += [(c, 'r1', rest/2), (c, 'r2', rest/2)]
    idx = {(c, e): i for i, (c, e, _) in enumerate(P)}
    st2 = [idx[e, c] if not isinstance(e, str) else idx[c, 'r2' if e == 'r1' else 'r1'] for c, e, _ in P]
    H2 = [t[k] if T[c] is None else Jt(T[c], T[c]) for c, _, _ in P]
    J2 = [[t[k] if T[c] is None or T[e] is None else Jt(T[c], T[e]) for e, _, _ in P] for c, _, _ in P]
    # distance of J_n and J: measure of {|J_n-J| > d}
    x = [Q(0)]
    for q in P: x.append(x[-1]+q[2])
    badH = Q(0)
    for i in range(len(P)):
        for a in range(n):
            o = ov(x[i], x[i+1], a)
            if o and abs(H2[i]-H[a]) > d: badH += o
    return st2, H2, J2, float(badH/S), sum(z is None for z in T)
rng = random.Random(7); runs = 0; size = 0; bads = []; e0 = 0; hist = {}
for trial in range(260):
    L, st, H, J = rand_comb(rng, rng.randint(1, 14)); er = ok_comb(st, H, J); e0 += bool(er)
    for d in (Q(1, 3), Q(1, 10)):
        for N in (3, 8, 20):
            r = lemma6(L, st, H, J, d, N); er = ok_comb(*r[:3]); runs += 1; size = max(size, len(r[0]))
            if er: bads.append((trial, d, N, sorted(set(er))))
print("random combs that are no combs:", e0, "| runs of Steps 1-3:", runs, "| largest finite comb:", size, "intervals | violations of (C1)-(C5):", len(bads), bads[:5])
L, st, H, J = rand_comb(random.Random(12), 6)
print("Step 4, share of S where |H_n-H|>d (d=1/10):", [(N, round(lemma6(L, st, H, J, Q(1, 10), N)[3], 3)) for N in (20, 80, 200)])

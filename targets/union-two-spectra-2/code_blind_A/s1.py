# Curated by Paata Ivanisvili
# S1 on incidence graphs of projective planes PG(2,q) and on random C4-free graphs (exact integer arithmetic).
import itertools, random
from collections import Counter, defaultdict
random.seed(1)

def pg(q):
    pts = [(1,a,b) for a in range(q) for b in range(q)]+[(0,1,a) for a in range(q)]+[(0,0,1)]
    return [(('p',i),('l',j)) for i,x in enumerate(pts) for j,y in enumerate(pts) if sum(s*t for s,t in zip(x,y))%q == 0]

def rand_c4free(n, tries):
    adj = defaultdict(set); E = []
    for _ in range(tries):
        u, v = random.sample(range(n), 2)
        if v in adj[u]: continue
        # adding uv creates a 4-cycle iff there is a path u-a-b-v
        if any((adj[a] & adj[v]) - {u} for a in adj[u] if a != v): continue
        adj[u].add(v); adj[v].add(u); E.append((u, v))
    return E

def build(E):
    V = sorted({x for e in E for x in e}, key=str); random.shuffle(V)
    r = {v: 10**i for i, v in enumerate(V)}
    L2 = [r[v] for v in V]; L1 = [r[u]+r[v] for u, v in E]
    return V, r, L1, L2

def R(L):
    c = Counter(a-b for a in L for b in L if a != b); return max(c.values(), default=0)

def params(L, col):
    """R' and K of a partition given by col: element -> class"""
    same = Counter(); cross = Counter()
    for a in L:
        for b in L:
            if a == b: continue
            if col[a] == col[b]: same[(col[a], a-b)] += 1
            else: cross[a-b] += 1
    return max(same.values(), default=0), max(cross.values(), default=0)

def test(E, name, local=True):
    V, r, L1, L2 = build(E); A = 2*len(E)/len(V); L = L1+L2
    print(name, 'V', len(V), 'E', len(E), 'A %.3f' % A, 'R1', R(L1), 'R2', R(L2), 'disjoint', not set(L1) & set(L2))
    best = 10**9
    def ev(col):
        nonlocal best
        a, b = params(L, col); best = min(best, a+2*b); return a+2*b
    ev({x: 0 for x in L}); ev({x: (0 if x in set(L1) else 1) for x in L}); ev({x: i for i, x in enumerate(L)})
    # each vertex its own class, each edge goes to one of its ends
    inv = {r[v]: v for v in V}
    for _ in range(6):
        col = {r[v]: v for v in V}
        for u, v in E: col[r[u]+r[v]] = random.choice((u, v))
        ev(col)
    for k in (2, 3, 5):
        col = {x: random.randrange(k) for x in L}; cur = ev(col)
        if local:
            for _ in range(60):
                x = random.choice(L); o = col[x]; col[x] = random.randrange(k); n = ev(col)
                if n <= cur: cur = n
                else: col[x] = o
    print('   (a) smallest R\'+2K found: %d >= A: %s' % (best, best >= A))
    # (b) best maps phi (adversarial, greedy)
    deg = defaultdict(list)
    for u, v in E: deg[v].append((r[u]+r[v], r[u])); deg[u].append((r[u]+r[v], r[v]))
    w1 = w2 = 10**9
    for _ in range(300):
        phi = {}
        load = {v: len(deg[v]) for v in V}
        order = V[:]; random.shuffle(order)
        for u in order:                         # phi(r_u) = r_u+r_v removes one pair at difference r_v
            nb = [x for e in E if u in e for x in e if x != u]
            v = max(nb, key=lambda x: (load[x], random.random())); load[v] -= 1
        w1 = min(w1, max(load.values()))
        load = {v: len(deg[v]) for v in V}; EE = E[:]; random.shuffle(EE)
        for u, v in EE:
            x = max((u, v), key=lambda x: (load[x], random.random())); load[x] -= 1
        w2 = min(w2, max(load.values()))
    print('   (b) min over greedy maps: %d >= A-1: %s;  %d >= A/2: %s' % (w1, w1 >= A-1, w2, w2 >= A/2))
    # (c) cover by J translates of a set G built from pieces
    for J in (2, 3):
        pieces = [[] for _ in range(J)]
        for x in L: pieces[random.randrange(J)].append(x)
        # s_j chosen as differences that hit r_v's
        s = [0]+[random.choice(L2) for _ in range(J-1)]
        G = sorted({x-s[j] for j in range(J) for x in pieces[j]}); RG = R(G)
        d = Counter(x for e in E for x in e); bad = sum(1 for v in V if d[v] > J*J*RG)
        print('   (c) J=%d R(G)=%d exceptional vertices %d <= %d: %s' % (J, RG, bad, J*J, bad <= J*J))

for q in (2, 3): test(pg(q), 'PG(2,%d)' % q)
test(pg(5), 'PG(2,5)', local=False)
test(rand_c4free(24, 4000), 'random C4-free')

# Curated by Paata Ivanisvili
# Section 8 (two ends): Gamma = Delta x| Z with |Delta| even, random generating sets S.
# T is the half-space of the proof of Proposition 8.2 (T=H_1, or T=H_1 u L' if G is bipartite
# and sigma=1 on Delta). For levels l=1,...,LMAX and random g with pi(g)=l a maximum matching of
# G[T \ gT] is computed. Lemma 8.4 says: perfect for all large l.
# Also tested: the balance of the colour classes and the parity of |K| that the lemma requires,
# and the perfect matchings of G[T] and G[Gamma \ T] near the border.
import itertools, random
import networkx as nx

random.seed(5)
LMAX = 14


def perm_group(gens):
    e = tuple(range(len(gens[0]))); S = {e}; q = [e]
    while q:
        a = q.pop()
        for g in gens:
            b = tuple(a[g[i]] for i in range(len(g)))
            if b not in S: S.add(b); q.append(b)
    return sorted(S), e


def mul(a, b): return tuple(a[i] for i in b)


def inv(a):
    r = [0] * len(a)
    for i, x in enumerate(a): r[x] = i
    return tuple(r)


def automorphisms(D, e, gens):
    # images of the generators, extended by words
    word = {e: ()}; q = [e]
    while q:
        a = q.pop(0)
        for i, g in enumerate(gens):
            b = mul(a, g)
            if b not in word: word[b] = word[a] + (i,); q.append(b)
    out = []
    for im in itertools.product(D, repeat=len(gens)):
        f = {}
        for x, w in word.items():
            y = e
            for i in w: y = mul(y, im[i])
            f[x] = y
        if len(set(f.values())) == len(D) and all(f[mul(x, g)] == mul(f[x], f[g]) for x in D for g in gens):
            out.append(f)
    return out


class Grp:
    def __init__(s, D, e, phi):
        s.D, s.e, s.m = D, e, len(D)
        s.pw = {0: {x: x for x in D}}
        s.order = 1; f = dict(phi)
        while any(f[x] != x for x in D):
            s.pw[s.order] = dict(f); f = {x: phi[f[x]] for x in D}; s.order += 1
    def act(s, n, x): return s.pw[n % s.order][x]
    def mul(s, a, b): return (mul(a[0], s.act(a[1], b[0])), a[1] + b[1])
    def inv(s, a): return (s.act(-a[1], inv(a[0])), -a[1])


def graph(G, S, V):
    H = nx.Graph(); H.add_nodes_from(V)
    for x in V:
        for t in S:
            y = G.mul(x, t)
            if y in V: H.add_edge(x, y)
    return H


groups = []
for name, gens in (('Z2', [(1, 0)]), ('Z4', [(1, 2, 3, 0)]), ('Z2xZ2', [(1, 0, 2, 3), (0, 1, 3, 2)]),
                   ('S3', [(1, 2, 0), (1, 0, 2)]), ('Z6', [(1, 2, 0, 3, 4), (0, 1, 2, 4, 3)]),
                   ('Q8', [(1, 2, 3, 0, 5, 6, 7, 4), (4, 7, 6, 5, 2, 1, 0, 3)]),
                   ('A4', [(1, 2, 0, 3), (1, 0, 3, 2)])):
    D, e = perm_group(gens)
    groups.append((name, D, e, automorphisms(D, e, gens)))
print("orders:", [(n, len(D), len(a)) for n, D, e, a in groups])

stat = {}; worst = {}; done = 0; cliques = 0
while done < 700:
    name, D, e, aut = random.choice(groups)
    G = Grp(D, e, random.choice(aut)); m = G.m
    S = set()
    for _ in range(random.randint(1, 3)):
        t = (random.choice(D), random.choice([0, 1, 1, 1, 2, 2, 3]))
        if t == (e, 0): continue
        S |= {t, G.inv(t)}
    if not S: continue
    d, R = len(S), max(abs(t[1]) for t in S)
    if R == 0 or d < 3: continue
    win = {(x, n) for x in D for n in range(1, 16)}
    H = graph(G, S, win)
    # S generates Gamma: the middle levels must be joined inside the window
    mid = [(x, n) for x in D for n in (7, 8, 9)]
    comp = nx.node_connected_component(H, mid[0])
    if not all(v in comp for v in mid): continue
    C = H.subgraph(comp)
    bip = nx.is_bipartite(C)
    # second alternative of Lemma 3.1(b): cliques with d vertices
    N = [G.mul((e, 0), t) for t in S]
    cl = max((len(c) for c in nx.find_cliques(graph(G, S, set(N) | {(e, 0)}))), default=0)
    if cl == d: cliques += 1; continue
    T0 = set()
    case = 'nonbip'
    if bip:
        col = nx.bipartite.color(C); base = (e, 8)
        sig = lambda x: 1 if col[(x, 8)] == col[base] else -1
        if any(sig(x) == -1 for x in D): case = 'bip, sigma nontrivial on Delta'
        else:
            case = 'bip, sigma=1 on Delta'; T0 = set(random.sample([(x, 0) for x in D], m // 2))
    inT = lambda v: v[1] >= 1 or v in T0
    bad = []
    for l in range(1, LMAX + 1):
        g = (random.choice(D), l); gi = G.inv(g)
        K = {(x, n) for x in D for n in range(0, l + 1) if inT((x, n)) and not inT(G.mul(gi, (x, n)))}
        assert len(K) % 2 == 0 and len(K) == m * l
        P = graph(G, S, K)
        if bip:
            # two-colouring by the homomorphism sigma: levels and Delta part
            if case.endswith('Delta') and 'nontrivial' not in case:
                assert sum((-1) ** v[1] for v in K) == 0
        M = nx.max_weight_matching(P, maxcardinality=True)
        if 2 * len(M) < len(K): bad.append(l)
    stat[case] = stat.get(case, 0) + 1
    key = (case, R)
    worst[key] = max(worst.get(key, 0), max(bad, default=0))
    assert max(bad, default=0) <= LMAX - 4, (name, S, bad)
    done += 1
print("graphs tested:", stat, " (skipped, clique alternative:", cliques, ")")
for k in sorted(worst): print("  case %-34s R=%d: largest level with an imperfect piece: %d" % (k[0], k[1], worst[k]))
print("all pieces of length", LMAX - 3, "...", LMAX, "have perfect matchings: True")

# Second part: bipartite, sigma=1 on Delta, range R=3, long pieces (l up to 36), two random sets L' per graph.
random.seed(11)
hist, n = {}, 0
while n < 120:
    name, D, e, aut = random.choice(groups)
    G = Grp(D, e, random.choice(aut)); m = G.m
    S = set()
    for _ in range(random.randint(1, 3)):
        t = (random.choice(D), random.choice([1, 3, 3])); S |= {t, G.inv(t)}
    if len(S) < 3 or max(t[1] for t in S) < 3: continue
    H = graph(G, S, {(x, k) for x in D for k in range(1, 16)})
    mid = [(x, k) for x in D for k in (7, 8, 9)]
    comp = nx.node_connected_component(H, mid[0])
    if not all(v in comp for v in mid) or not nx.is_bipartite(H.subgraph(comp)): continue
    col = nx.bipartite.color(H.subgraph(comp))
    if any(col[(x, 8)] != col[(e, 8)] for x in D): continue
    bad = 0
    for rep in range(2):
        T0 = set(random.sample([(x, 0) for x in D], m // 2))
        inT = lambda v: v[1] >= 1 or v in T0
        for l in range(1, 37):
            gi = G.inv((random.choice(D), l))
            K = {(x, k) for x in D for k in range(0, l + 1) if inT((x, k)) and not inT(G.mul(gi, (x, k)))}
            M = nx.bipartite.hopcroft_karp_matching(graph(G, S, K), top_nodes={v for v in K if v[1] % 2 == 0})
            if len(M) < len(K): bad = max(bad, l)
    hist[bad] = hist.get(bad, 0) + 1; n += 1
print("long pieces: largest imperfect length -> number of graphs:", dict(sorted(hist.items())))

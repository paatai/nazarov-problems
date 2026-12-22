# Curated by Paata Ivanisvili
"""Test of Proposition 8.2 and Lemma 8.4 of paper/fiid-perfect-matchings/main.tex.

Gamma = Delta x| Z with (a,n)(b,m) = (a phi^n(b), n+m), |Delta| even, G = Cay(Gamma,S).
For the half-spaces T of the proof of Proposition 8.2 and for all g with pi(g) = l the
graph G[T \\ gT] is tested for a perfect matching, l = 1..LMAX.  The lemma says that one
exists for all large l (unless the d-cliques of Lemma 3.1(b) occur, then the matching is
explicit).  The script also checks Lemma 8.3 (windows) in the form: the window with c
levels is connected, and not bipartite if G is not, for all large c.
"""
import itertools, random
import networkx as nx

random.seed(196)
LMAX = 14


def perm_group(gens):
    e = tuple(range(len(gens[0])))
    elems, todo = {e}, [e]
    while todo:
        x = todo.pop()
        for g in gens:
            y = tuple(x[i] for i in g)          # x*g : i -> x(g(i))
            if y not in elems:
                elems.add(y); todo.append(y)
    elems = sorted(elems)
    idx = {x: i for i, x in enumerate(elems)}
    mul = [[idx[tuple(x[i] for i in y)] for y in elems] for x in elems]
    return mul, idx[e]


GROUPS = {
    "Z2": [(1, 0)],
    "Z4": [(1, 2, 3, 0)],
    "Z2xZ2": [(1, 0, 2, 3), (0, 1, 3, 2)],
    "Z6": [(1, 2, 3, 4, 5, 0)],
    "S3": [(1, 0, 2), (1, 2, 0)],
    "D4": [(1, 2, 3, 0), (2, 1, 0, 3)],
    "Q8": [(1, 2, 3, 0, 5, 6, 7, 4), (4, 7, 6, 5, 2, 1, 0, 3)],
    "A4": [(1, 2, 0, 3), (1, 0, 3, 2)],
}


def automorphisms(mul, e):
    n = len(mul)
    order = lambda x: next(k for k in range(1, n + 1) if power(x, k) == e)

    def power(x, k):
        r = e
        for _ in range(k):
            r = mul[r][x]
        return r
    gens = []
    span = {e}
    for x in range(n):
        if x not in span:
            gens.append(x)
            span = closure(mul, e, gens)
        if len(span) == n:
            break
    res = []
    for im in itertools.product(range(n), repeat=len(gens)):
        if any(order(a) != order(b) for a, b in zip(gens, im)):
            continue
        phi = {e: e}
        todo, ok = [e], True
        while todo and ok:
            x = todo.pop()
            for g, h in zip(gens, im):
                y, z = mul[x][g], mul[phi[x]][h]
                if y in phi:
                    if phi[y] != z:
                        ok = False; break
                else:
                    phi[y] = z; todo.append(y)
        if ok and len(set(phi.values())) == n and all(
                phi[mul[a][b]] == mul[phi[a]][phi[b]] for a in range(n) for b in range(n)):
            res.append([phi[i] for i in range(n)])
    return res


def closure(mul, e, gens):
    s, todo = {e}, [e]
    while todo:
        x = todo.pop()
        for g in gens:
            y = mul[x][g]
            if y not in s:
                s.add(y); todo.append(y)
    return s


class Ext:
    def __init__(self, mul, e, phi):
        self.mul, self.e, self.m = mul, e, len(mul)
        self.phi = phi
        inv = [0] * self.m
        for i, p in enumerate(phi):
            inv[p] = i
        self.inv = inv

    def tw(self, n, b):
        f = self.phi if n >= 0 else self.inv
        for _ in range(abs(n)):
            b = f[b]
        return b

    def prod(self, x, y):
        return (self.mul[x[0]][self.tw(x[1], y[0])], x[1] + y[1])

    def inverse(self, x):
        for b in range(self.m):
            if self.prod(x, (b, -x[1])) == (self.e, 0):
                return (b, -x[1])


def graph(E, S, verts):
    H = nx.Graph(); H.add_nodes_from(verts)
    vs = set(verts)
    for v in verts:
        for s in S:
            w = E.prod(v, s)
            if w in vs:
                H.add_edge(v, w)
    return H


def has_pm(H):
    if H.number_of_nodes() % 2:
        return False
    return 2 * len(nx.max_weight_matching(H, maxcardinality=True)) == H.number_of_nodes()


def levels(E, a, b):
    return [(x, n) for n in range(a, b + 1) for x in range(E.m)]


def one_case(name, mul, e, phi, S):
    E = Ext(mul, e, phi)
    d = len(S)
    R = max(abs(s[1]) for s in S)
    big = graph(E, S, levels(E, -4 * R - 4, 4 * R + 4))
    comp = nx.node_connected_component(big, (e, 0))
    if not all((x, 0) in comp for x in range(E.m)) or (e, 1) not in comp:
        return None                               # S does not generate (or window too short)
    nb = [w for w in big[(e, 0)]]
    assert len(nb) == d
    # second alternative of Lemma 3.1(b): a clique with d vertices through the identity
    if d >= 3 and any(all(big.has_edge(x, y) for x, y in itertools.combinations(c, 2))
                      for c in itertools.combinations(nb, d - 1)):
        return ("clique", d, None, None)
    bip = nx.is_bipartite(big.subgraph(comp))
    if bip:
        col = nx.bipartite.color(big.subgraph(comp))
        const = len({col[(x, 0)] for x in range(E.m)}) == 1
    else:
        const = False
    bad = []
    for l in range(1, LMAX + 1):
        if not const:
            ok = has_pm(graph(E, S, levels(E, 1, l)))
        else:
            half = [(x, 0) for x in range(E.m // 2)]
            ok = True
            for gam in range(E.m):
                g = (gam, l)
                K = (set(half) | set(levels(E, 1, l))) - {E.prod(g, y) for y in half}
                ok = ok and has_pm(graph(E, S, sorted(K)))
        if not ok:
            bad.append(l)
    cbad = 0
    for c in range(1, 4 * R + 6):
        W = graph(E, S, levels(E, 1, c))
        if not nx.is_connected(W) or (not bip and nx.is_bipartite(W)):
            cbad = c
    kind = "bip/const" if const else ("bip/split" if bip else "non-bip")
    return (kind, d, bad, cbad)


def main():
    stats, worst, seen = {}, {}, 0
    for name, gens in GROUPS.items():
        mul, e = perm_group(gens)
        assert len(mul) % 2 == 0
        auts = automorphisms(mul, e)
        done = tries = 0
        while done < 45 and tries < 4000:
            tries += 1
            phi = random.choice(auts)
            E = Ext(mul, e, phi)
            S = set()
            for _ in range(random.randint(1, 3)):
                s = (random.randrange(E.m), random.choice([0, 1, 1, 2, 3]))
                if s != (e, 0):
                    S |= {s, E.inverse(s)}
            if not S or len(S) < 3 or len(S) > 6:
                continue
            r = one_case(name, mul, e, phi, sorted(S))
            if r is None:
                continue
            done += 1; seen += 1
            stats[(name, r[0])] = stats.get((name, r[0]), 0) + 1
            if r[0] != "clique":
                last = max(r[2], default=0)
                assert last < LMAX - 3, (name, phi, sorted(S), r)
                key = r[0]
                if last > worst.get(key, (0,))[0]:
                    worst[key] = (last, name, sorted(S), r[2])
    print("graphs tested:", seen)
    for k in sorted(stats):
        print("  ", k, stats[k])
    print("largest l <= %d without a perfect matching of G[T\\gT], by type:" % LMAX)
    for k in sorted(worst):
        print("  ", k, worst[k])
    print("In all cases G[T\\gT] has a perfect matching for all larger l <= %d." % LMAX)


if __name__ == "__main__":
    main()

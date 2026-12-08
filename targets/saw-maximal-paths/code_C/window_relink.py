"""Exhaustive check of the window re-linkage property (W_K).

A configuration in the K x K window W = {0..K-1}^2 is
  E  : a set of internal edges (both ends in W),
  X  : a set of crossing edges (site of W, outward unit direction),
such that every site of W has degree exactly 2 in E u X and E has no cycle.
(The path visits every site of W, and neither endpoint of the path lies in W.)
Ports = crossing edges, in cyclic order around W.  Strands of E pair the ports.
An outside structure M is a choice of two special ports (joined to the path's two
ends) and a non-crossing perfect matching of the other ports.
(E, X, M) is admissible if tau(E) u M is a single path.
(W_K): for every admissible (E, X, M) there is E' != E with the same X such that
(E', X, M) is admissible.
"""
import sys, math, itertools
from collections import defaultdict

def run(K):
    sites = [(i, j) for i in range(K) for j in range(K)]
    idx = {s: t for t, s in enumerate(sites)}
    edges = []
    for (i, j) in sites:
        if i + 1 < K: edges.append((idx[(i, j)], idx[(i + 1, j)]))
        if j + 1 < K: edges.append((idx[(i, j)], idx[(i, j + 1)]))
    outdirs = []
    for (i, j) in sites:
        d = []
        if i == 0: d.append((-1, 0))
        if i == K - 1: d.append((1, 0))
        if j == 0: d.append((0, -1))
        if j == K - 1: d.append((0, 1))
        outdirs.append(d)
    nE = len(edges)
    inc = defaultdict(list)
    for e, (a, b) in enumerate(edges):
        inc[a].append(e); inc[b].append(e)
    last_edge_of = [max(inc[v]) for v in range(len(sites))]
    results = []  # list of (frozenset E)
    deg = [0] * len(sites)
    chosen = []
    parent = list(range(len(sites)))

    def find(x):
        while parent[x] != x:
            x = parent[x]
        return x

    def dfs(e):
        if e == nE:
            results.append(tuple(chosen)); return
        a, b = edges[e]
        # option: take edge e
        if deg[a] < 2 and deg[b] < 2:
            ra, rb = find(a), find(b)
            if ra != rb:
                deg[a] += 1; deg[b] += 1; chosen.append(e)
                parent[ra] = rb
                ok = True
                for v in (a, b):
                    if last_edge_of[v] == e and 2 - deg[v] > len(outdirs[v]): ok = False
                if ok: dfs(e + 1)
                parent[ra] = ra
                deg[a] -= 1; deg[b] -= 1; chosen.pop()
        # option: skip edge e
        ok = True
        for v in (a, b):
            if last_edge_of[v] == e and 2 - deg[v] > len(outdirs[v]): ok = False
        if ok: dfs(e + 1)

    dfs(0)
    # port angle for cyclic order
    c = (K - 1) / 2.0
    def angle(p):
        v, d = p
        x, y = sites[v]
        return math.atan2(y + 0.5 * d[1] - c, x + 0.5 * d[0] - c)
    groups = defaultdict(list)
    for E in results:
        dg = [0] * len(sites)
        for e in E:
            a, b = edges[e]; dg[a] += 1; dg[b] += 1
        opts = []
        for v in range(len(sites)):
            need = 2 - dg[v]
            opts.append([tuple(cmb) for cmb in itertools.combinations(outdirs[v], need)])
        for choice in itertools.product(*opts):
            X = tuple(sorted((v, d) for v in range(len(sites)) for d in choice[v]))
            groups[X].append(E)
    nviol = 0; nadm = 0; worst = []
    for X, Elist in groups.items():
        ports = sorted(X, key=angle)
        pid = {p: t for t, p in enumerate(ports)}
        m = len(ports)
        taus = defaultdict(int)
        for E in Elist:
            adj = defaultdict(list)
            for e in E:
                a, b = edges[e]; adj[a].append(b); adj[b].append(a)
            portsat = defaultdict(list)
            for p in ports: portsat[p[0]].append(p)
            tau = [None] * m
            for p in ports:
                if tau[pid[p]] is not None: continue
                v = p[0]
                if len(portsat[v]) == 2:
                    q = portsat[v][0] if portsat[v][1] == p else portsat[v][1]
                else:
                    prev, cur = None, v
                    while True:
                        nxt = [w for w in adj[cur] if w != prev]
                        if not nxt: break
                        prev, cur = cur, nxt[0]
                    q = portsat[cur][0]
                tau[pid[p]] = pid[q]; tau[pid[q]] = pid[p]
            taus[tuple(tau)] += 1
        taulist = list(taus.items())
        for sp in itertools.combinations(range(m), 2):
            rest = [t for t in range(m) if t not in sp]
            for M in noncrossing(rest):
                mate = {}
                for a, b in M: mate[a] = b; mate[b] = a
                comp = 0; comp_tau = None
                for tau, mult in taulist:
                    # walk from sp[0]
                    cur = sp[0]; seen = 1
                    while True:
                        o = tau[cur]; seen += 1
                        if o == sp[1]: break
                        cur = mate[o]; seen += 1
                    if seen == m:
                        comp += mult; comp_tau = tau
                if comp >= 1: nadm += 1
                if comp == 1:
                    nviol += 1
                    if len(worst) < 5: worst.append((X, sp, M, comp_tau))
    print(f"K={K}: internal edge sets {len(results)}, port patterns X {len(groups)}, "
          f"admissible (X,M) pairs {nadm}, violations (unique linkage) {nviol}")
    for w in worst:
        print("  violation:", w)
    return nviol

def noncrossing(items):
    if not items:
        yield []; return
    a = items[0]
    for k in range(1, len(items), 2):
        b = items[k]
        inside = items[1:k]; outside = items[k + 1:]
        for M1 in noncrossing(inside):
            for M2 in noncrossing(outside):
                yield [(a, b)] + M1 + M2

if __name__ == "__main__":
    for K in map(int, sys.argv[1:]):
        run(K)

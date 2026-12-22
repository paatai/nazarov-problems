# Curated by Paata Ivanisvili
# Hostile audit A of N196.  Exact checks of Lemma 2 and Lemma 3 on concrete vertex-transitive graphs by maximum flow.
#  * min real cut: minimum of |dF| over finite F containing a given edge, F inside a ball (Lemma 2(b): > d or cliques)
#  * r1*: the smallest r for which Lemma 3 holds.  For fixed a, the statement concerns only the edges with an endpoint in
#    B(a,r); (i) is min cut(y | a) >= d and (ii) is min cut({y,z} | {a,b}) >= d+1 for all z ~ y, b ~ a (z in K, b not in K),
#    because "y is not isolated in G[K]" means that such z exists, and "a is not isolated in G[V-K]" that such b exists.
#  * r0: the smallest radius of a ball with an odd cycle.
import sys, time
from collections import deque
from graphs import GRAPHS, ball


def maxflow(edges, src, snk, limit):
    """unit-capacity undirected max flow, stopped at `limit`"""
    adj = {}
    cap = {}
    for (u, v) in edges:
        adj.setdefault(u, []).append(v); adj.setdefault(v, []).append(u); cap[(u, v)] = 1; cap[(v, u)] = 1
    src = set(src); snk = set(snk); f = 0
    while f < limit:
        par = {s: None for s in src}; q = deque(src); end = None
        while q and end is None:
            u = q.popleft()
            for w in adj.get(u, []):
                if w not in par and cap[(u, w)] > 0:
                    par[w] = u
                    if w in snk: end = w; break
                    q.append(w)
        if end is None: break
        w = end
        while par[w] is not None:
            u = par[w]; cap[(u, w)] -= 1; cap[(w, u)] += 1; w = u
        f += 1
    return f


def edges_touching(nb, dist, r):
    E = set()
    for v, k in dist.items():
        if k <= r:
            for w in nb(v): E.add((v, w) if repr(v) < repr(w) else (w, v))
    return E


def odd_radius(G, Rmax=12):
    o, nb = G
    for R in range(1, Rmax + 1):
        L, dist = ball(G, R)
        # G[B(o,R)] is bipartite iff every component is; the ball is connected, colour by distance
        col = {o: 0}; q = deque([o]); ok = True
        while q and ok:
            u = q.popleft()
            for w in nb(u):
                if w in dist:
                    if w not in col: col[w] = 1 - col[u]; q.append(w)
                    elif col[w] == col[u]: ok = False; break
        if not ok: return R
    return None


def analyse(name, mk, R=6, rmax=8):
    G = mk(); o, nb = G; N = nb(o); d = len(N)
    assert len(set(N)) == d and o not in N
    while True:                                      # do not let balls explode
        L, dist = ball(G, R)
        if len(L) <= 6000 or R <= 3: break
        R -= 1
    for v in L[:200]:
        assert len(set(nb(v))) == d and all(v in nb(w) for w in nb(v))
    sizes = [sum(1 for v in L if dist[v] <= k) for k in range(R + 1)]
    r0 = odd_radius(G, min(R, 6))
    E = edges_touching(nb, dist, R - 1)
    S = [v for v in L if dist[v] == R]
    single = maxflow(E, [o], S, d + 1)
    real = min(maxflow(E, [o, s], S, 2 * d) for s in N)
    r1 = None
    for r in range(1, min(rmax, R - 1) + 1):
        E = edges_touching(nb, dist, r)
        good = all(maxflow(E, [y], [o], d) >= d for y in N)
        if good:
            for y in N:
                for z in nb(y):
                    if z == o: continue
                    for b in N:
                        if b == y or b == z: continue
                        if maxflow(E, [y, z], [o, b], d + 1) < d + 1: good = False; break
                    if not good: break
                if not good: break
        if good: r1 = r; break
    print(f"{name:38s} d={d:2d} |B_n|={sizes} r0={r0} min|dF|: {single} (|F|>=1), {real} (F contains an edge); r1*={r1}", flush=True)
    return d, r0, real, r1


if __name__ == "__main__":
    t = time.time()
    names = sys.argv[1:] or list(GRAPHS)
    for n in names:
        analyse(n, GRAPHS[n])
    print("time %.1f s" % (time.time() - t))

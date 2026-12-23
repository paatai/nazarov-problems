# Curated by Paata Ivanisvili
"""
Illustration (NOT part of the proof) of Proposition 5 on finite quotients.

Given a matching M with nmono unmatched points (nmono even), compute the perfect matching M' that minimizes |M sym.diff. M'|
(maximum weight perfect matching with weight +1 on M and -1 off M) and print the fraction of vertices whose status changes.
Expected: the fraction tends to 0 with the density of unmatched points for non-bipartite one-ended graphs.
Bipartite control: the square torus with the strip matching described in Section 9 (black points matched to the right in
one strip and to the left in the next one); there the fraction stays bounded below although the density tends to 0.
"""
import random, sys, time
import networkx as nx
from check_z import bs12, triangular, cayley


def nearest_perfect(n, E, M):
    H = nx.Graph()
    H.add_nodes_from(range(n))
    for e in E:
        H.add_edge(*e, weight=1 if e in M else -1)
    MM = set(tuple(sorted(e)) for e in nx.max_weight_matching(H, maxcardinality=True))
    assert 2 * len(MM) == n
    return MM


def changed(n, M, N):
    pm = {}; pn = {}
    for u, v in M:
        pm[u] = v; pm[v] = u
    for u, v in N:
        pn[u] = v; pn[v] = u
    return sum(pm.get(x) != pn.get(x) for x in range(n)) / n


def random_matching(n, E, nmono, seed):
    rnd = random.Random(seed)
    U = set(rnd.sample(range(n), nmono))
    perm = list(range(n)); rnd.shuffle(perm); inv = [0] * n
    for i, p in enumerate(perm):
        inv[p] = i
    order = list(E); rnd.shuffle(order)
    H = nx.Graph(); H.add_nodes_from(perm[v] for v in range(n) if v not in U)
    H.add_edges_from((perm[a], perm[b]) for a, b in order if a not in U and b not in U)
    MM = nx.max_weight_matching(H, maxcardinality=True)
    M = set(tuple(sorted((inv[a], inv[b]))) for a, b in MM)
    return M, n - 2 * len(M)


def square_strips(l, rows):
    n1 = 2 * l
    el = [(x, y) for x in range(n1) for y in range(rows)]
    n, E = cayley(el, lambda g, h: ((g[0] + h[0]) % n1, (g[1] + h[1]) % rows), [(1, 0), (n1 - 1, 0), (0, 1), (0, rows - 1)])
    idx = {g: i for i, g in enumerate(el)}
    M = set(); used = set()
    for x in range(n1):
        for y in range(rows):
            if (x + y) % 2 == 0:
                s = 1 if x < l else -1
                a, b = idx[(x, y)], idx[((x + s) % n1, y)]
                if a not in used and b not in used:
                    M.add((min(a, b), max(a, b))); used.add(a); used.add(b)
    return n, E, M


if __name__ == "__main__":
    print("Curated by Paata Ivanisvili")
    for nm, (n, E) in [("BS(1,2) quotient k=8 m=255", bs12(8, 255)), ("triangular torus 40x40", triangular(40, 40))]:
        for nmono in (256, 128, 64, 32, 16, 8, 4, 2):
            M, unm = random_matching(n, E, nmono, seed=nmono)
            t0 = time.time()
            N = nearest_perfect(n, E, M)
            print(f"{nm}: n={n} unmatched={unm} density={unm/n:.4f} changed fraction={changed(n, M, N):.4f} ({time.time()-t0:.0f}s)", flush=True)
    for l in (6, 10, 16, 24):
        n, E, M = square_strips(l, 16)
        N = nearest_perfect(n, E, M)
        print(f"BIPARTITE CONTROL square torus {2*l}x16 strips: unmatched density={(n-2*len(M))/n:.4f} changed fraction={changed(n, M, N):.4f}", flush=True)

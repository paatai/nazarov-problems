# Curated by Paata Ivanisvili
# Hostile audit A of N196: vertex-transitive one-ended graphs, given by a base vertex and a neighbour function.
# Every graph is explored lazily, so no boundary effects occur in the balls that are produced.
import itertools
from functools import lru_cache


def zn(gens):
    gens = [tuple(g) for g in gens]
    S = gens + [tuple(-x for x in g) for g in gens]
    S = sorted(set(S))
    return tuple([0] * len(gens[0])), (lambda v: [tuple(a + b for a, b in zip(v, s)) for s in S])


def zn_times_cyclic(gens, m, last_only=False):
    """Z^k x Z/m, generators given as tuples (z.., c)"""
    S = []
    for g in gens:
        S.append(tuple(g)); S.append(tuple(-x for x in g[:-1]) + ((-g[-1]) % m,))
    S = sorted(set(tuple(s[:-1]) + (s[-1] % m,) for s in S))
    o = tuple([0] * len(gens[0]))
    return o, (lambda v: sorted(set(tuple(a + b for a, b in zip(v[:-1], s[:-1])) + ((v[-1] + s[-1]) % m,) for s in S)))


def product(G1, G2):
    o1, n1 = G1; o2, n2 = G2
    return (o1, o2), (lambda v: [(a, v[1]) for a in n1(v[0])] + [(v[0], b) for b in n2(v[1])])


def lexicographic(G1, m, clique):
    """G1[K_m] (clique=True) or G1[empty graph on m vertices]"""
    o1, n1 = G1
    def nb(v):
        a, i = v
        r = [(b, j) for b in n1(a) for j in range(m)]
        if clique: r += [(a, j) for j in range(m) if j != i]
        return r
    return (o1, 0), nb


def line_graph(G1):
    o1, n1 = G1
    def key(a, b): return (a, b) if a <= b else (b, a)
    def nb(e):
        a, b = e
        return sorted(set([key(a, c) for c in n1(a) if c != b] + [key(b, c) for c in n1(b) if c != a]))
    return key(o1, n1(o1)[0]), nb


def finite(adj):
    return 0, (lambda v: list(adj[v]))


def petersen():
    V = list(itertools.combinations(range(5), 2)); idx = {v: i for i, v in enumerate(V)}
    return finite([[idx[w] for w in V if not set(v) & set(w)] for v in V])


def cycle(m): return finite([[(i - 1) % m, (i + 1) % m] for i in range(m)])
def complete(m): return finite([[j for j in range(m) if j != i] for i in range(m)])


def zx3_fibre():
    """two-ended control: Z x Z/3 with all generators +-e and the triangle"""
    return product(zn([(1,)]), complete(3))


def heisenberg(gens):
    """integer Heisenberg group (a,b,c)(a',b',c') = (a+a', b+b', c+c'+a b')"""
    mul = lambda g, h: (g[0] + h[0], g[1] + h[1], g[2] + h[2] + g[0] * h[1])
    inv = lambda g: (-g[0], -g[1], -g[2] + g[0] * g[1])
    S = sorted(set(list(gens) + [inv(g) for g in gens]))
    return (0, 0, 0), (lambda v: [mul(v, s) for s in S])


def semidirect(rho, k, gens):
    """Z^2 x|_rho Z/k (k>0) or Z^2 x|_rho Z (k=0): (v,n)(w,m) = (v+rho^n w, n+m)"""
    def ap(M, w): return (M[0][0] * w[0] + M[0][1] * w[1], M[1][0] * w[0] + M[1][1] * w[1])
    def mm(A, B): return tuple(tuple(sum(A[i][l] * B[l][j] for l in range(2)) for j in range(2)) for i in range(2))
    I = ((1, 0), (0, 1)); det = rho[0][0] * rho[1][1] - rho[0][1] * rho[1][0]
    R = ((rho[1][1] * det, -rho[0][1] * det), (-rho[1][0] * det, rho[0][0] * det))
    @lru_cache(None)
    def pw(n):
        M = I
        for _ in range(abs(n)): M = mm(M, rho if n > 0 else R)
        return M
    red = (lambda n: n % k) if k else (lambda n: n)
    def mul(g, h):
        w = ap(pw(g[2]), (h[0], h[1])); return (g[0] + w[0], g[1] + w[1], red(g[2] + h[2]))
    def inv(g):
        w = ap(pw(-g[2]), (g[0], g[1])); return (-w[0], -w[1], red(-g[2]))
    S = sorted(set([(g[0], g[1], red(g[2])) for g in gens] + [inv(g) for g in gens]))
    return (0, 0, 0), (lambda v: [mul(v, s) for s in S])


def truncated_hexagonal():
    """3.12.12: vertices = (vertex of the honeycomb lattice, one of its three edges); degree 3, partitioned into triangles"""
    hexn = lambda v: [(v[0], v[1], 1 - v[2]), (v[0] + (1 if v[2] else -1), v[1], 1 - v[2]), (v[0], v[1] + (1 if v[2] else -1), 1 - v[2])]
    def nb(x):
        v, i = x
        return [(v, j) for j in range(3) if j != i] + [(hexn(v)[i], i)]
    return ((0, 0, 0), 0), nb


def fabrykowski_gupta(depth=6):
    """<a,t>, both of order 3, acting on the ternary tree; elements are stored by their action on level `depth`
    (faithful on the small balls used here); intermediate growth; Cayley graph for {a^+-1, t^+-1}: degree 4, triangles"""
    N = 3 ** depth
    import numpy as np
    def perm(f): return np.array([f(x) for x in range(N)], dtype=np.int32)
    def digs(x):
        r = []
        for _ in range(depth): r.append(x % 3); x //= 3
        return r            # r[0] = first letter
    def und(r):
        x = 0
        for d in reversed(r): x = 3 * x + d
        return x
    def fa(x):
        r = digs(x); r[0] = (r[0] + 1) % 3; return und(r)
    def ft(x):               # t = (a, 1, t)
        r = digs(x); i = 0
        while i < depth and r[i] == 2: i += 1
        if i < depth and r[i] == 0 and i + 1 < depth: r[i + 1] = (r[i + 1] + 1) % 3
        return und(r)
    A, T = perm(fa), perm(ft)
    Ai, Ti = A[A], T[T]
    gens = [A, Ai, T, Ti]
    o = tuple(range(N))
    store = {}
    def key(p):
        b = p.tobytes(); store.setdefault(b, p); return b
    o = key(np.arange(N, dtype=np.int32))
    return o, (lambda v: [key(store[v][g]) for g in gens])      # right multiplication (x -> v(g(x)))


def ball(G, R):
    """list of vertices (BFS order), dict vertex->distance"""
    o, nb = G; dist = {o: 0}; L = [o]; i = 0
    while i < len(L):
        v = L[i]; i += 1
        if dist[v] == R: continue
        for w in nb(v):
            if w not in dist: dist[w] = dist[v] + 1; L.append(w)
    return L, dist


RHO3 = ((0, -1), (1, -1)); RHO4 = ((0, -1), (1, 0)); RHO6 = ((1, -1), (1, 0))

GRAPHS = {
    # control, bipartite: Lemma 4 must fail
    "square lattice (bipartite control)": lambda: zn([(1, 0), (0, 1)]),
    "Heisenberg <x,y> (bipartite control)": lambda: heisenberg([(1, 0, 0), (0, 1, 0)]),
    # planar lattices
    "triangular lattice": lambda: zn([(1, 0), (0, 1), (1, 1)]),
    "king's graph": lambda: zn([(1, 0), (0, 1), (1, 1), (1, -1)]),
    "Z^2, (1,0),(2,0),(0,1)": lambda: zn([(1, 0), (2, 0), (0, 1)]),
    "Z^2, (1,0),(0,1),(4,0)": lambda: zn([(1, 0), (0, 1), (4, 0)]),
    "kagome = L(honeycomb), p3": lambda: line_graph(((0, 0, 0), lambda v: [(v[0], v[1], 1 - v[2]), (v[0] + (1 if v[2] else -1), v[1], 1 - v[2]), (v[0], v[1] + (1 if v[2] else -1), 1 - v[2])])),
    "L(square lattice)": lambda: line_graph(zn([(1, 0), (0, 1)])),
    "p3, <r,t>: triangles plus lines": lambda: semidirect(RHO3, 3, [(0, 0, 1), (1, 0, 0)]),
    "p4, <r,t>": lambda: semidirect(RHO4, 4, [(0, 0, 1), (1, 0, 0)]),
    "snub square 3.3.4.3.4 (p4)": lambda: semidirect(RHO4, 4, [(0, 0, 1), (1, 0, 1), (0, 1, 2)]),   # r, s of order 4 and rs
    "3.12.12 (triangles, degree 3)": truncated_hexagonal,
    # partitions into odd cliques / odd fibres
    "Z^2 x Z/3 (triangle fibres)": lambda: product(zn([(1, 0), (0, 1)]), complete(3)),
    "Z^2 x Z/3, (1,0,1),(0,1,1),(1,1,0)": lambda: zn_times_cyclic([(1, 0, 1), (0, 1, 1), (1, 1, 0)], 3),   # shortest odd cycle: 9
    "Z^2 x K_5": lambda: product(zn([(1, 0), (0, 1)]), complete(5)),
    "Z^2 x C_5": lambda: product(zn([(1, 0), (0, 1)]), cycle(5)),
    "Z^2 x C_7": lambda: product(zn([(1, 0), (0, 1)]), cycle(7)),
    "Z^2 x C_9": lambda: product(zn([(1, 0), (0, 1)]), cycle(9)),
    "Z^2 x C_11": lambda: product(zn([(1, 0), (0, 1)]), cycle(11)),
    "Z^2 x C_15": lambda: product(zn([(1, 0), (0, 1)]), cycle(15)),
    "Z^2 x Petersen": lambda: product(zn([(1, 0), (0, 1)]), petersen()),
    "Z^2[K_3]": lambda: lexicographic(zn([(1, 0), (0, 1)]), 3, True),
    "triangular[3K_1]": lambda: lexicographic(zn([(1, 0), (0, 1), (1, 1)]), 3, False),
    # three-dimensional, nilpotent, intermediate growth
    "Z^3, e1,e2,e3,e1+e2": lambda: zn([(1, 0, 0), (0, 1, 0), (0, 0, 1), (1, 1, 0)]),
    "Heisenberg x,y,z": lambda: heisenberg([(1, 0, 0), (0, 1, 0), (0, 0, 1)]),
    "Heisenberg x,y,xy": lambda: heisenberg([(1, 0, 0), (0, 1, 0), (1, 1, 1)]),
    "tricosm group t,e1": lambda: semidirect(RHO3, 0, [(0, 0, 1), (1, 0, 0)]),
    "Fabrykowski-Gupta group a,t": fabrykowski_gupta,
}
TWO_ENDED = {"Z, +-1,+-2": lambda: zn([(1,), (2,)]), "Z x Z/3": zx3_fibre}      # controls: Theorem 1 is false here
EXCEPTIONAL = ["3.12.12 (triangles, degree 3)"]          # second case of Lemma 2
BIPARTITE = ["square lattice (bipartite control)", "Heisenberg <x,y> (bipartite control)"]

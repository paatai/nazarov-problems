"""Finite sanity checks for blind reconstruction C (N196).  Evidence only, not proofs.

(1) Factor-criticality: for odd-order groups A and EVERY symmetric generating set T_A (1 not in T_A),
    Cay(A, T_A) minus one vertex has a perfect matching (the finite fact of V7).
(2) The odd-coset contraction of V7 on finite quotients: build the coset multigraph on K/A, take a
    perfect matching of it (bipartite regular multigraph), lift it, fill each coset by a perfect
    matching of Cay(A,T_A) - {v}, and verify the result is a perfect matching of Cay(K,T).
    Quotients used: p3m1/mL and p31m/mL (K = <r,g>, T = {r^+-1, g^+-1}), and B wr Z/n with n even.
(3) Element types in p3m1, p31m, p6 (translation / rotation of order 3 / reflection / glide; in p6
    the elements outside p3 have order 2 or 6).
"""
import itertools
import random
import networkx as nx
from fractions import Fraction as F

random.seed(196)


# ---------------------------------------------------------------- (1) factor-criticality
def cyclic(n):
    els = list(range(n))
    return els, (lambda a, b: (a + b) % n), 0


def prod2(n):
    els = [(a, b) for a in range(n) for b in range(n)]
    return els, (lambda x, y: ((x[0] + y[0]) % n, (x[1] + y[1]) % n)), (0, 0)


def semidirect(p, q, r):
    """Z/p x| Z/q, generator of Z/q acts by multiplication by r (r^q = 1 mod p)."""
    assert pow(r, q, p) == 1
    els = [(a, b) for a in range(p) for b in range(q)]
    return els, (lambda x, y: ((x[0] + pow(r, x[1], p) * y[0]) % p, (x[1] + y[1]) % q)), (0, 0)


def heis3():
    els = list(itertools.product(range(3), repeat=3))
    return els, (lambda u, v: ((u[0] + v[0]) % 3, (u[1] + v[1]) % 3, (u[2] + v[2] + u[0] * v[1]) % 3)), (0, 0, 0)


def inverse_map(els, mul, e):
    return {x: next(y for y in els if mul(x, y) == e) for x in els}


def generated(gens, els, mul, e):
    H = {e}
    fr = [e]
    while fr:
        nf = []
        for x in fr:
            for g in gens:
                y = mul(x, g)
                if y not in H:
                    H.add(y)
                    nf.append(y)
        fr = nf
    return H


def check_factor_critical(name, grp, max_sets=None):
    els, mul, e = grp
    inv = inverse_map(els, mul, e)
    pairs = []
    seen = set()
    for x in els:
        if x == e or x in seen:
            continue
        assert inv[x] != x  # odd order: no involutions
        pairs.append((x, inv[x]))
        seen |= {x, inv[x]}
    subsets = range(1, 2 ** len(pairs))
    if max_sets is not None and 2 ** len(pairs) > max_sets:
        subsets = random.sample(range(1, 2 ** len(pairs)), max_sets)
    tested = bad = 0
    for mask in subsets:
        T = [z for i, p in enumerate(pairs) if mask >> i & 1 for z in p]
        if len(generated(T, els, mul, e)) != len(els):
            continue
        G = nx.Graph()
        G.add_nodes_from(els)
        G.add_edges_from((x, mul(x, t)) for x in els for t in T)
        G.remove_node(e)
        M = nx.max_weight_matching(G, maxcardinality=True)
        tested += 1
        if 2 * len(M) != len(els) - 1:
            bad += 1
    return f"{name:16s} |A|={len(els):3d} generating symmetric sets tested={tested:5d} failures={bad}"


# ---------------------------------------------------------------- (2) V7 on finite quotients
def v7_reduction(K_els, mul, e, T, A, f):
    """Coset contraction on a finite group K with T, odd A <= K, f: K -> Z/2 (f(t)=1 off A)."""
    TA = [t for t in T if t in A]
    Tout = [t for t in T if t not in A]
    assert all(f(t) == 1 for t in Tout) and all(f(a) == 0 for a in A)
    # left cosets xA
    coset_of = {}
    reps = []
    for x in K_els:
        if x in coset_of:
            continue
        C = frozenset(mul(x, a) for a in A)
        for y in C:
            coset_of[y] = C
        reps.append(C)
    # coset multigraph as bipartite graph with one node per (inter-coset Cayley edge)
    cay_edges = {frozenset((x, mul(x, t))) for x in K_els for t in T}
    inter = [tuple(ed) for ed in cay_edges if coset_of[tuple(ed)[0]] != coset_of[tuple(ed)[1]]]
    intra = [tuple(ed) for ed in cay_edges if coset_of[tuple(ed)[0]] == coset_of[tuple(ed)[1]]]
    # bipartite check on cosets
    for (x, y) in inter:
        assert f(x) != f(y)
    # perfect matching of the coset multigraph: choose one Cayley edge per matched coset pair
    MG = nx.MultiGraph()
    MG.add_nodes_from(reps)
    for (x, y) in inter:
        MG.add_edge(coset_of[x], coset_of[y], cay=(x, y))
    G = nx.Graph()
    G.add_nodes_from(reps)
    for u, v, d in MG.edges(data=True):
        if not G.has_edge(u, v):
            G.add_edge(u, v, cay=d["cay"])
    top = [C for C in reps if f(next(iter(C))) == 0]
    Mq = nx.bipartite.hopcroft_karp_matching(G, top_nodes=top)
    if any(C not in Mq for C in reps):
        return False, "coset graph has no perfect matching"
    chosen = {frozenset(G.edges[C, Mq[C]]["cay"]) for C in top}
    used = {v for ed in chosen for v in ed}
    assert all(sum(1 for v in C if v in used) == 1 for C in reps)
    # fill each coset minus its used vertex with a matching of Cay(A,TA) - {1}, transported by v
    Ag = nx.Graph()
    Ag.add_nodes_from(A)
    Ag.add_edges_from((a, mul(a, t)) for a in A for t in TA)
    Ag.remove_node(e)
    N0 = nx.max_weight_matching(Ag, maxcardinality=True)
    assert 2 * len(N0) == len(A) - 1
    M = set(chosen)
    for C in reps:
        v = next(x for x in C if x in used)
        for (a, b) in N0:
            M.add(frozenset((mul(v, a), mul(v, b))))
    # verify perfect matching of Cay(K,T)
    assert all(ed in cay_edges for ed in M)
    deg = {x: 0 for x in K_els}
    for ed in M:
        for x in ed:
            deg[x] += 1
    return all(d == 1 for d in deg.values()), f"|K|={len(K_els)} |A|={len(A)} cosets={len(reps)}"


def affine_quotient(ops_lat, m, D):
    """Finite group Gamma/mL with elements (A,b) in lattice coords, b scaled by D, mod mD."""
    mod = m * D

    def mul(x, y):
        A, a = x
        B, b = y
        C = tuple(tuple(sum(A[i][k] * B[k][j] for k in range(2)) for j in range(2)) for i in range(2))
        c = tuple((sum(A[i][k] * b[k] for k in range(2)) + a[i]) % mod for i in range(2))
        return (C, c)
    I = ((1, 0), (0, 1))
    e = (I, (0, 0))
    return mul, e, mod


def parse(s):
    from cryst import parse_op
    A, b = parse_op(s, 2)
    return tuple(tuple(int(x) for x in row) for row in A), tuple(b)


def closure(gens, mul, e):
    H = {e}
    fr = [e]
    while fr:
        nf = []
        for x in fr:
            for g in gens:
                y = mul(x, g)
                if y not in H:
                    H.add(y)
                    nf.append(y)
        fr = nf
    return H


def inv_el(x, mul, e):
    y, prev = x, e
    while y != e:
        prev = y
        y = mul(y, x)
    return prev


def wallpaper_v7(name, rot, glide, m):
    """K = <r, g> in name/mL, r rotation of order 3, g glide reflection; D = 2 (glides have 1/2)."""
    D = 6
    mul, e, mod = affine_quotient(None, m, D)
    def el(s):
        A, b = parse(s)
        return (A, tuple(int(x * D) % mod for x in b))
    r, g = el(rot), el(glide)
    T = [r, inv_el(r, mul, e), g, inv_el(g, mul, e)]
    K = closure(T, mul, e)
    A = closure([r], mul, e)
    def det(x):
        (a, b), (c, d) = x[0]
        return a * d - b * c
    f = lambda x: 0 if det(x) == 1 else 1
    ok, info = v7_reduction(sorted(K), mul, e, T, A, f)
    return f"{name:5s} r='{rot}' g='{glide}' m={m}: {info} -> perfect matching of Cay(K/mL,T): {ok}"


def lamplighter_v7(Bn, Bgens, n):
    """B wr Z/n (n even), B = Z/Bn (odd), S = S_B at coordinate 0 plus t^{+-1}."""
    els = [(lamps, s) for lamps in itertools.product(range(Bn), repeat=n) for s in range(n)]
    def mul(x, y):
        (l1, s1), (l2, s2) = x, y
        l = tuple((l1[i] + l2[(i - s1) % n]) % Bn for i in range(n))
        return (l, (s1 + s2) % n)
    e = (tuple([0] * n), 0)
    T = []
    for b in Bgens:
        for bb in (b, (-b) % Bn):
            T.append((tuple([bb] + [0] * (n - 1)), 0))
    T += [(tuple([0] * n), 1), (tuple([0] * n), n - 1)]
    T = list(dict.fromkeys(T))
    A = [(tuple([a] + [0] * (n - 1)), 0) for a in range(Bn)]
    f = lambda x: x[1] % 2
    ok, info = v7_reduction(els, mul, e, T, set(A), f)
    return f"B=Z/{Bn} S_B=+-{Bgens} wr Z/{n}: {info} -> perfect matching: {ok}"


# ---------------------------------------------------------------- (3) element types
def element_types(name, ops, box=3):
    D = 6
    out = {}
    for s in ops:
        A, b0 = parse(s)
        for l in itertools.product(range(-box, box + 1), repeat=2):
            b = (b0[0] + l[0], b0[1] + l[1])
            det = A[0][0] * A[1][1] - A[0][1] * A[1][0]
            if A == ((1, 0), (0, 1)):
                kind = "translation" if any(b) else "identity"
            elif det == 1:
                # rotation: order = order of A
                k, X = 1, A
                while X != ((1, 0), (0, 1)):
                    X = tuple(tuple(sum(X[i][t] * A[t][j] for t in range(2)) for j in range(2)) for i in range(2))
                    k += 1
                kind = f"rotation of order {k}"
            else:
                w = tuple(sum(A[i][t] * b[t] for t in range(2)) + b[i] for i in range(2))
                kind = "reflection" if not any(w) else "glide"
            out[kind] = out.get(kind, 0) + 1
    return f"{name:5s}: " + ", ".join(f"{k}: {v}" for k, v in sorted(out.items()))


if __name__ == "__main__":
    print("== (1) factor-criticality of Cay(A,T_A) for odd |A| ==")
    groups = [("Z/3", cyclic(3)), ("Z/5", cyclic(5)), ("Z/7", cyclic(7)), ("Z/9", cyclic(9)),
              ("Z/11", cyclic(11)), ("Z/15", cyclic(15)), ("Z/3xZ/3", prod2(3)), ("Z/7:Z/3", semidirect(7, 3, 2)),
              ("Z/5xZ/5", prod2(5)), ("Z/9:Z/3", semidirect(9, 3, 4)), ("Heis(3)", heis3()),
              ("Z/13:Z/3", semidirect(13, 3, 3))]
    for name, grp in groups:
        print(check_factor_critical(name, grp, max_sets=3000))
    print()
    print("== (2) V7 coset contraction on finite quotients ==")
    P3M1 = ["x,y", "-y,x-y", "-x+y,-x", "-y,-x", "-x+y,y", "x,x-y"]
    # rotation of order 3 and glide reflections (reflection part + translation not killing it)
    print(wallpaper_v7("p3m1", "-y,x-y", "-y+1,-x", 4))
    print(wallpaper_v7("p3m1", "-y,x-y", "x+1,x-y", 6))
    print(wallpaper_v7("p31m", "-y,x-y", "y+1,x+1", 4))
    print(wallpaper_v7("p31m", "-y+1,x-y", "x-y+1,-y", 6))
    print(lamplighter_v7(3, [1], 4))
    print(lamplighter_v7(3, [1], 6))
    print(lamplighter_v7(5, [1], 4))
    print(lamplighter_v7(5, [1, 2], 4))
    print()
    print("== (3) element types (translation parts in a box) ==")
    WP = {
        "p3m1": P3M1,
        "p31m": ["x,y", "-y,x-y", "-x+y,-x", "y,x", "x-y,-y", "-x,-x+y"],
        "p6": ["x,y", "-y,x-y", "-x+y,-x", "-x,-y", "y,-x+y", "x-y,x"],
    }
    for name, ops in WP.items():
        print(element_types(name, ops))

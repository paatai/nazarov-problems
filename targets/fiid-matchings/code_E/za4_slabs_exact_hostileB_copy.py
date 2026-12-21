"""Hostile audit of constructor_B.md, Proposition 4.3 / Remark 4.4 (two-ended groups, slab criterion).

Independent EXACT recomputation (no randomness in any certificate):
  * every "l in P" is certified by an explicit perfect matching of the slab, checked edge by edge;
  * every "l not in P" is certified by a Tutte barrier U (odd(G - U) > |U|), counted directly;
  * subgroups <T> cap Delta are computed exactly by Schreier generators (no level window);
  * bipartiteness of Cay(<T>,T) is decided exactly (is 1 a product of an odd number of elements of T?);
  * coverage by earlier results includes Weilacher (arXiv:2104.14646) Corollary 2, which the constructor's script omits.

Part A: the example Gamma = Z x A4, S = {(+-1,c), (0,c'^+-1)}, c = (0 1 2), c' = (1 2 3).
Part B: the 27 "uncovered" non-bipartite examples of code_B/two_ended_slabs.py (regenerated with the same random seed).
Part C: brute-force validation of the matching routine on random small graphs.
"""

import importlib.util
import itertools
import math
import os
import random
import sys
import time

sys.dont_write_bytecode = True
HERE = os.path.dirname(os.path.abspath(__file__))
CODE_B = os.path.join(HERE, "..", "code_B", "two_ended_slabs.py")
LMAX = 7


# ----------------------------------------------------------------------------------------------------------------------------
# permutations and the group Z x|_phi Delta, written independently of code_B: elements (n, d) mean t^n d with t d t^-1 = p d p^-1
# ----------------------------------------------------------------------------------------------------------------------------

def pcomp(a, b):  # (a b)(i) = a(b(i))
    return tuple(a[b[i]] for i in range(len(a)))


def pinv(a):
    r = [0] * len(a)
    for i, x in enumerate(a):
        r[x] = i
    return tuple(r)


def pid(k):
    return tuple(range(k))


def ppow(a, m):
    k = len(a)
    r = pid(k)
    base = a if m >= 0 else pinv(a)
    for _ in range(abs(m)):
        r = pcomp(r, base)
    return r


def pgroup(gens, k):
    e = pid(k)
    elems = {e}
    frontier = [e]
    while frontier:
        new = []
        for x in frontier:
            for g in gens:
                y = pcomp(x, g)
                if y not in elems:
                    elems.add(y)
                    new.append(y)
        frontier = new
    return frozenset(elems)


def porder(a):
    e = pid(len(a))
    x, n = a, 1
    while x != e:
        x, n = pcomp(x, a), n + 1
    return n


class SemiDirect:
    """Gamma = <t> x| Delta, (n,d)(m,e) = (n+m, p^-m d p^m e)."""

    def __init__(self, delta_gens, p):
        self.k = len(p)
        self.p = p
        self.D = pgroup(delta_gens, self.k)
        self.e = pid(self.k)
        for d in self.D:
            assert pcomp(pcomp(p, d), pinv(p)) in self.D, "p must normalise Delta"
        self.ordp = porder(p)

    def conj_t(self, d, m):  # t^-m d t^m = p^-m d p^m
        q = ppow(self.p, m % self.ordp)
        return pcomp(pcomp(pinv(q), d), q)

    def mul(self, g, h):
        (n, d), (m, e) = g, h
        return (n + m, pcomp(self.conj_t(d, m), e))

    def inv(self, g):
        n, d = g
        # (n,d)^-1 = (-n, x) with (n,d)(-n,x) = (0, conj_t(d,-n) x) = 1
        return (-n, pinv(self.conj_t(d, -n)))

    def power(self, g, m):
        r = (0, self.e)
        base = g if m >= 0 else self.inv(g)
        for _ in range(abs(m)):
            r = self.mul(r, base)
        return r


def kernel_and_level_gcd(G, T):
    """Exact: g = gcd of levels of T (pi(<T>) = gZ) and K = <T> cap Delta, by Schreier's lemma with transversal {h0^j}."""
    levels = [s[0] for s in T]
    g = 0
    for l in levels:
        g = math.gcd(g, l)
    if g == 0:  # T inside Delta: <T> finite
        return 0, pgroup([s[1] for s in T], G.k)
    # h0 in <T> with level g: write g = sum c_s pi(s) (extended Euclid) and multiply
    coeffs = [0] * len(T)
    cur = 0
    for i, s in enumerate(T):
        if s[0] == 0:
            continue
        x, y, gg = ext_euclid(cur, s[0])
        coeffs = [c * x for c in coeffs]
        coeffs[i] += y
        cur = gg
    assert cur == g and sum(c * s[0] for c, s in zip(coeffs, T)) == g
    h0 = (0, G.e)
    for c, s in zip(coeffs, T):
        h0 = G.mul(h0, G.power(s, c))
    assert h0[0] == g
    xs = []
    for s in T:
        x = G.mul(s, G.power(h0, -(s[0] // g)))
        assert x[0] == 0
        xs.append(x[1])
    # conjugation by h0 on Delta has finite order; close the set of Schreier generators under it
    gens = set(xs)
    frontier = list(xs)
    while frontier:
        new = []
        for d in frontier:
            c = G.mul(G.mul(h0, (0, d)), G.inv(h0))
            assert c[0] == 0
            if c[1] not in gens:
                gens.add(c[1])
                new.append(c[1])
        frontier = new
    K = pgroup(sorted(gens) or [G.e], G.k)
    # sanity: K is normalised by T
    for s in T:
        for d in K:
            c = G.mul(G.mul(s, (0, d)), G.inv(s))
            assert c[0] == 0 and c[1] in K
    return g, K


def ext_euclid(a, b):
    """(x, y, g) with x*a + y*b = g = gcd(|a|, |b|) >= 0 (any signs)."""
    old_r, r, old_s, s, old_t, t = a, b, 1, 0, 0, 1
    while r != 0:
        q = old_r // r
        old_r, r = r, old_r - q * r
        old_s, s = s, old_s - q * s
        old_t, t = t, old_t - q * t
    if old_r < 0:
        old_r, old_s, old_t = -old_r, -old_s, -old_t
    assert old_s * a + old_t * b == old_r
    return old_s, old_t, old_r


def cayley_bipartite_exact(G, T):
    """Cay(<T>,T) is bipartite iff (1, odd) is not in <(s, odd) : s in T> inside (Z x| Delta) x C2."""
    k = G.k
    # encode Delta x C2 as permutations on 2k points: d acts on 0..k-1, the C2 swaps k+i <-> ... use block form
    def lift(d, eps):
        return tuple(list(d) + [k + (1 - i) if eps else k + i for i in range(2)])
    p2 = tuple(list(G.p) + [k, k + 1])
    G2 = SemiDirect([lift(d, 0) for d in G.D] + [lift(G.e, 1)], p2)
    T2 = [(s[0], lift(s[1], 1)) for s in T]
    _, K2 = kernel_and_level_gcd(G2, T2)
    return lift(G.e, 1) not in K2


def subgroups_of(K, k):
    K = sorted(K)
    subs = set()
    for r in range(0, 4):
        for gens in itertools.combinations(K, r):
            subs.add(pgroup(list(gens) or [pid(k)], k))
    return subs


def edge_chromatic_is_degree(vertices, edges, degree):
    """Exact: does the finite graph have a proper edge colouring with `degree` colours? (backtracking)"""
    edges = sorted(edges)
    used = {v: set() for v in vertices}
    colour = {}

    def bt(i):
        if i == len(edges):
            return True
        u, v = edges[i]
        for c in range(degree):
            if c in used[u] or c in used[v]:
                continue
            if i == 0 and c != 0:
                break
            used[u].add(c)
            used[v].add(c)
            colour[edges[i]] = c
            if bt(i + 1):
                return True
            used[u].discard(c)
            used[v].discard(c)
        return False

    return bt(0)


def finite_cayley(G, T1):
    H = pgroup(list(T1), G.k)
    V = sorted(H)
    E = set()
    for x in V:
        for s in T1:
            y = pcomp(x, s)
            if y != x:
                E.add((min(x, y), max(x, y)))
    return V, E


def coverage(G, S):
    """All reasons (if any) why Cay(Gamma,S) is covered by earlier results via some symmetric T in S and Prop. 1 of
    constructor_A: (F) <T> finite of even order; (B) <T> infinite, |<T> cap Delta| even, Cay(<T>,T) bipartite [BKS Thm 1.4];
    (A) <T> infinite abelian with even torsion [Weilacher Thm 2]; (W2) Weilacher Cor. 2 for <T> with some finite normal
    N <= <T> cap Delta: T cap N nonempty, Cay(<T cap N>, T cap N) class 1, and every s in T \\ N has image of non-odd order."""
    pairs = []
    for s in S:
        if not any(s in q for q in pairs):
            pairs.append(frozenset({s, G.inv(s)}))
    reasons = []
    for mask in range(1, 2 ** len(pairs)):
        T = sorted(set().union(*[pairs[i] for i in range(len(pairs)) if mask >> i & 1]))
        g, K = kernel_and_level_gcd(G, T)
        if g == 0:
            if len(K) % 2 == 0:
                reasons.append(("F", T))
            continue
        if len(K) % 2 == 0:
            if cayley_bipartite_exact(G, T):
                reasons.append(("B", T))
            if all(G.mul(s, u) == G.mul(u, s) for s in T for u in T):
                reasons.append(("A", T))
        for N in subgroups_of(K, G.k):
            normal = all(G.mul(G.mul(s, (0, d)), G.inv(s))[1] in N for s in T for d in N)
            if not normal:
                continue
            T1 = [s[1] for s in T if s[0] == 0 and s[1] in N]
            if not T1:
                continue
            ok = True
            for s in T:
                if s[0] == 0 and s[1] not in N:
                    # order of the image of s[1] in K/N
                    x, o = s[1], 1
                    while x not in N:
                        x, o = pcomp(x, s[1]), o + 1
                    if o % 2 == 1:
                        ok = False
            if not ok:
                continue
            V1, E1 = finite_cayley(G, T1)
            if edge_chromatic_is_degree(V1, E1, len(set(T1))):
                reasons.append(("W2", T, len(N)))
    return reasons


# ----------------------------------------------------------------------------------------------------------------------------
# exact maximum matching (Edmonds' blossom algorithm) with independent certificates
# ----------------------------------------------------------------------------------------------------------------------------

def max_matching(n, adj):
    match = [-1] * n

    def find_path(root):
        used = [False] * n
        p = [-1] * n
        base = list(range(n))
        used[root] = True
        q = [root]
        qi = 0

        def lca(a, b):
            seen = [False] * n
            while True:
                a = base[a]
                seen[a] = True
                if match[a] == -1:
                    break
                a = p[match[a]]
            while True:
                b = base[b]
                if seen[b]:
                    return b
                b = p[match[b]]

        def mark(v, b, child, blossom):
            while base[v] != b:
                blossom[base[v]] = blossom[base[match[v]]] = True
                p[v] = child
                child = match[v]
                v = p[match[v]]

        while qi < len(q):
            v = q[qi]
            qi += 1
            for to in adj[v]:
                if base[v] == base[to] or match[v] == to:
                    continue
                if to == root or (match[to] != -1 and p[match[to]] != -1):
                    cb = lca(v, to)
                    blossom = [False] * n
                    mark(v, cb, to, blossom)
                    mark(to, cb, v, blossom)
                    for i in range(n):
                        if blossom[base[i]]:
                            base[i] = cb
                            if not used[i]:
                                used[i] = True
                                q.append(i)
                elif p[to] == -1:
                    p[to] = v
                    if match[to] == -1:
                        return to, p
                    used[match[to]] = True
                    q.append(match[to])
        return -1, p

    for i in range(n):
        if match[i] == -1:
            v, p = find_path(i)
            while v != -1:
                pv = p[v]
                ppv = match[pv]
                match[v] = pv
                match[pv] = v
                v = ppv
    return match


def components(n, adj, removed):
    seen = [False] * n
    comps = []
    for s in range(n):
        if removed[s] or seen[s]:
            continue
        seen[s] = True
        stack, size = [s], 0
        while stack:
            u = stack.pop()
            size += 1
            for w in adj[u]:
                if not removed[w] and not seen[w]:
                    seen[w] = True
                    stack.append(w)
        comps.append(size)
    return comps


def certified_pm(vertices, edges):
    """Return ('yes', matching) with a checked perfect matching, or ('no', U) with a checked Tutte barrier U."""
    idx = {v: i for i, v in enumerate(vertices)}
    n = len(vertices)
    adj = [[] for _ in range(n)]
    eset = set()
    for u, v in edges:
        a, b = idx[u], idx[v]
        if a == b or (min(a, b), max(a, b)) in eset:
            continue
        eset.add((min(a, b), max(a, b)))
        adj[a].append(b)
        adj[b].append(a)
    m = max_matching(n, adj)
    if all(x != -1 for x in m):
        pairs = sorted({(min(i, m[i]), max(i, m[i])) for i in range(n)})
        assert len(pairs) * 2 == n
        assert all(p in eset for p in pairs)
        assert sorted(x for p in pairs for x in p) == list(range(n))
        return "yes", [(vertices[a], vertices[b]) for a, b in pairs]
    nu = sum(1 for x in m if x != -1) // 2
    # Gallai-Edmonds: D = vertices missed by some maximum matching, A = N(D) \ D; U = A is a Tutte-Berge barrier
    D = []
    for v in range(n):
        adj_v = [[w for w in adj[u] if w != v] if u != v else [] for u in range(n)]
        mv = max_matching(n, adj_v)
        if sum(1 for i, x in enumerate(mv) if x != -1 and i != v) // 2 == nu:
            D.append(v)
    Dset = set(D)
    A = sorted({w for v in D for w in adj[v]} - Dset)
    removed = [False] * n
    for a in A:
        removed[a] = True
    odd = sum(1 for c in components(n, adj, removed) if c % 2 == 1)
    assert odd - len(A) == n - 2 * nu, "Tutte-Berge certificate failed"
    assert odd > len(A)
    return "no", [vertices[a] for a in A]


def slab(G, S, lo, hi):
    V = [(n, d) for n in range(lo, hi + 1) for d in sorted(G.D)]
    Vs = set(V)
    E = set()
    for g in V:
        for s in S:
            h = G.mul(g, s)
            if h in Vs and h != g:
                E.add((min(g, h), max(g, h)))
    return V, E


def exact_P(G, S, lmax=LMAX):
    P, certs = [], {}
    for l in range(1, lmax + 1):
        verdict, cert = certified_pm(*slab(G, S, 1, l))
        certs[l] = (verdict, cert)
        if verdict == "yes":
            P.append(l)
    return P, certs


# ----------------------------------------------------------------------------------------------------------------------------

def part_A():
    print("== Part A: Gamma = Z x A4, S = {(+-1,c), (0,c'^+-1)}, c = (0 1 2), c' = (1 2 3)")
    c = (1, 2, 0, 3)     # 0->1->2->0
    c2 = (0, 2, 3, 1)    # 1->2->3->1
    a4 = pgroup([c, c2], 4)
    assert len(a4) == 12 and all(sum(1 for i in range(4) if pcomp(x, pid(4))[i] != i) in (0, 3, 4) for x in a4)
    G = SemiDirect([c, c2], pid(4))  # phi = id: direct product
    S = sorted({(1, c), G.inv((1, c)), (0, c2), (0, pinv(c2))})
    assert G.inv((1, c)) == (-1, pinv(c))
    g, K = kernel_and_level_gcd(G, S)
    assert g == 1 and len(K) == 12, "S must generate Z x A4"
    print("   S generates Gamma: pi(<S>) = Z and <S> cap Delta = A4 (exact Schreier computation)")
    assert not cayley_bipartite_exact(G, S)
    print("   Cay(Gamma,S) is not bipartite (contains the triangles of <c'>-cosets)")
    s = (1, c)
    assert G.power(s, 3) == (3, pid(4)) and kernel_and_level_gcd(G, [s, G.inv(s)])[1] == frozenset({pid(4)})
    print("   <(1,c)> is infinite cyclic with trivial intersection with Delta; <c'> has order 3")
    P, certs = exact_P(G, S)
    print("   exact P cap [1,7] =", P)
    assert P == [2, 3, 4, 5, 6, 7]
    assert certs[1][0] == "no" and certs[1][1] == []
    V1, E1 = slab(G, S, 1, 1)
    adj = {v: [] for v in V1}
    for u, v in E1:
        adj[u].append(v)
        adj[v].append(u)
    assert all(len(adj[v]) == 2 for v in V1) and len(E1) == 12
    print("   l = 1: the slab is 4 disjoint triangles (12 vertices, 12 edges, U = {} leaves 4 odd components): 1 not in P")

    def label(x):
        n, d = x
        return f"({n},{''.join(map(str, d))})"

    def gen_of(u, v):
        for t in S:
            if G.mul(u, t) == v:
                return "(%d,%s)" % (t[0], "".join(map(str, t[1])))
            if G.mul(v, t) == u:
                return "(%d,%s)^-1" % (t[0], "".join(map(str, t[1])))
        raise AssertionError

    for l in (2, 3):
        M = certs[l][1]
        print(f"   l = {l}: explicit perfect matching ({len(M)} edges; vertex (n, image of 0123); edge = vertex -- vertex*s):")
        for u, v in M:
            print(f"      {label(u)} -- {label(v)}   via s = {gen_of(u, v)}")
    reasons = coverage(G, S)
    print("   symmetric T in S: {(+-1,c)} [<T> = Z, trivial kernel], {(0,c'^+-1)} [<T> = C3, odd], S [kernel A4, not bipartite,"
          " not abelian; S cap N for normal N in {1, V4, A4}: empty, empty, {c'^+-1} whose Cayley graph is a triangle, class 2]")
    print("   coverage by earlier results:", reasons if reasons else "NONE")
    assert not reasons
    # Proposition 4.3 then applies: gcd(P) = 1 with 2, 3 in P
    assert math.gcd(2, 3) == 1
    return G, S


def load_code_B():
    spec = importlib.util.spec_from_file_location("two_ended_slabs", CODE_B)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


def part_B():
    print("== Part B: regenerate the examples of code_B/two_ended_slabs.py (seed 4242) and recheck exactly")
    mod = load_code_B()
    rng = random.Random(4242)
    rows = []
    for name, (gens, p) in mod.GROUPS.items():
        Gm = mod.TwoEnded(gens, p)
        Gx = SemiDirect(gens, p)
        assert len(Gx.D) == len(Gm.D)
        # independent multiplication agrees with code_B's on a window
        to_perm = lambda g: (g[0], Gm.D[g[1]])
        for _ in range(300):
            a = (random.randint(-3, 3), random.randrange(len(Gm.D)))
            b = (random.randint(-3, 3), random.randrange(len(Gm.D)))
            assert to_perm(Gm.mul(a, b)) == Gx.mul(to_perm(a), to_perm(b))
        tried = 0
        while tried < 40:
            S = mod.random_S(Gm, rng)
            if not mod.generates(Gm, S):
                continue
            tried += 1
            Pm = [l for l in range(1, mod.LMAX + 1) if mod.has_pm(*mod.slab(Gm, S, 1, l), rng)]
            bip = mod.bipartite(Gm, S)
            cov = None if bip else mod.covered(Gm, S)
            rows.append((name, Gx, [to_perm(s) for s in S], Pm, bip, cov))
    nonbip = [r for r in rows if not r[4]]
    uncov = [r for r in nonbip if r[5] is None]
    print(f"   regenerated: {len(rows)} examples, {len(nonbip)} non-bipartite, {len(uncov)} 'uncovered' by code_B's test")
    t0 = time.time()
    n_w2, n_other, agree_P, still_uncov = 0, 0, 0, []
    for name, Gx, S, Pm, bip, cov in uncov:
        g, K = kernel_and_level_gcd(Gx, S)
        assert g == 1 and K == Gx.D, "S must generate Gamma"
        assert not cayley_bipartite_exact(Gx, S)
        P, _ = exact_P(Gx, S)
        agree_P += P == Pm
        reasons = coverage(Gx, S)
        kinds = sorted({r[0] for r in reasons})
        if "W2" in kinds:
            n_w2 += 1
        if kinds and kinds != ["W2"]:
            n_other += 1
        if not reasons:
            still_uncov.append((name, S, P))
        assert math.gcd(*P) == 1 if len(P) > 1 else P == [1]
    print(f"   exact P (certified) agrees with code_B's randomized P on {agree_P}/{len(uncov)} uncovered examples; "
          f"all have gcd(P) = 1")
    print(f"   of the {len(uncov)}: covered by Weilacher Cor. 2 (with J1): {n_w2}; covered by another listed criterion "
          f"under the exact subgroup computation: {n_other}; still uncovered: {len(still_uncov)}")
    for name, S, P in still_uncov:
        print("      ", name, "S =", [(s[0], "".join(map(str, s[1]))) for s in S], "P =", P)
    print(f"   (time {time.time() - t0:.1f}s)")
    return len(uncov), n_w2, len(still_uncov)


def part_C():
    print("== Part C: matching routine vs brute force on random graphs")
    rnd = random.Random(7)

    def brute_nu(n, edges):
        best = 0
        edges = list(edges)

        def bt(i, used, size):
            nonlocal best
            best = max(best, size)
            if size + (n - len(used)) // 2 <= best:
                return
            for j in range(i, len(edges)):
                u, v = edges[j]
                if u not in used and v not in used:
                    used.add(u)
                    used.add(v)
                    bt(j + 1, used, size + 1)
                    used.discard(u)
                    used.discard(v)

        bt(0, set(), 0)
        return best

    for trial in range(400):
        n = rnd.randint(2, 11)
        pr = rnd.choice([0.2, 0.35, 0.5])
        edges = [(i, j) for i in range(n) for j in range(i + 1, n) if rnd.random() < pr]
        adj = [[] for _ in range(n)]
        for u, v in edges:
            adj[u].append(v)
            adj[v].append(u)
        m = max_matching(n, adj)
        nu = sum(1 for x in m if x != -1) // 2
        assert all(m[m[i]] == i for i in range(n) if m[i] != -1)
        assert all((min(i, m[i]), max(i, m[i])) in set(edges) for i in range(n) if m[i] != -1)
        assert nu == brute_nu(n, edges), (n, edges)
        V = list(range(n))
        if n % 2 == 0:
            verdict, cert = certified_pm(V, edges)
            assert (verdict == "yes") == (2 * nu == n)
    print("   400 random graphs: blossom matching size = brute force; certificates verified")


def main():
    t0 = time.time()
    part_C()
    part_A()
    n_unc, n_w2, n_still = part_B()
    print(f"SUMMARY: Z x A4 example: P cap [1,7] = [2..7] (certified), not covered; code_B 'uncovered' examples: {n_unc}, "
          f"of which {n_w2} are covered by Weilacher Cor. 2, {n_still} remain uncovered.  Total time {time.time() - t0:.1f}s")
    print("ALL EXACT SLAB CHECKS PASSED")


if __name__ == "__main__":
    main()

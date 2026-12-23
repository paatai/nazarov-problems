# Curated by Paata Ivanisvili
"""Hostile audit A of constructor_A.md: independent tests of the lower bounds (evidence only).

  SAT  finite actions of F_2 (pairs of permutations) in which no s in S has a fixed point.  By
       Proposition 7 such a Schreier graph has chromatic number >= chi_inv(F_2, S).
       (a) S_0 of Theorem 1: never 3-colourable, always 4-colourable for lifts of a->1, b->0 (Z/4);
       (b) S_{3,4}, S_{4,5}, S_{3,5} of Theorem 2 with the full m = K^3: not (K-1)-colourable.
       (c) CONTROL: the ball of radius 3 in the infinite graph Cay(F_2, S_0) has chromatic number 3.
  LP   for S_0 the existence of a locally invariant law on the 3-colourings of the finite window
       {1,a,a^2,a^3} + {b^v, b^v a^2} is infeasible, by exact enumeration of the two windows:
       min over 3-colourings of #{mono among (1,a^2),(a,a^3)} and max of #{v : f(b^v)=f(b^v a^2)}.
  GAD  Theorem 6: the clause gadget for n = 2, 3, 4 (all inputs, all 3-colourings).
  ENC  Theorem 6: the whole encoding over finite groups (Z/7 and S_3), where two copies cannot be matched.
  AUT  Theorem 5: the decorated graph over a finite quotient Q has exactly |Q| automorphisms.
"""
import itertools
import random

import networkx as nx
from pysat.solvers import Cadical153


def sat_colourable(n, edges, k):
    with Cadical153() as s:
        for v in range(n):
            s.add_clause([v * k + c + 1 for c in range(k)])
        for u, v in edges:
            for c in range(k):
                s.add_clause([-(u * k + c + 1), -(v * k + c + 1)])
        u, v = next(iter(edges))
        s.add_clause([u * k + 1])          # symmetry breaking: two adjacent colours fixed
        s.add_clause([v * k + 2])
        return s.solve()


def compose(p, q):
    return [q[x] for x in p]


def perm_pow(p, n):
    if n < 0:
        q = [0] * len(p)
        for i, x in enumerate(p):
            q[x] = i
        p, n = q, -n
    r = list(range(len(p)))
    while n:
        if n & 1:
            r = compose(r, p)
        p = compose(p, p)
        n >>= 1
    return r


def schreier(words, n, pa, pb):
    """words = lists of (letter, exponent); right action x.(gh) = (x.g).h; None if a loop occurs"""
    E = set()
    for w in words:
        p = list(range(n))
        for x, e in w:
            p = compose(p, perm_pow(pa if x == "a" else pb, e))
        for v in range(n):
            if p[v] == v:
                return None
            E.add((min(v, p[v]), max(v, p[v])))
    return E


def lift(rng, M, xa, xb, copies):
    """random permutations of Z/M x copies that lift a -> xa, b -> xb"""
    n = M * copies
    out = []
    for sh in (xa, xb):
        p = [0] * n
        for t in range(M):
            tgt = list(range(copies))
            rng.shuffle(tgt)
            for i in range(copies):
                p[t * copies + i] = ((t + sh) % M) * copies + tgt[i]
        out.append(p)
    return n, out[0], out[1]


def sat_tests(rng):
    S0 = [[("a", 1)], [("a", 3)]] + [[("b", j), ("a", 2)] for j in (1, 2, 3, -1, -2, -3)]
    good = 0
    for rep in range(40):
        n, pa, pb = lift(rng, 4, 1, 0, rng.randint(3, 40))
        E = schreier(S0, n, pa, pb)
        assert E is not None and not sat_colourable(n, E, 3) and sat_colourable(n, E, 4)
        good += 1
    print(f"(a) Theorem 1: {good} lifts of Z/4 (12..160 points): not 3-colourable, 4-colourable")
    free = 0
    for rep in range(4000):
        n = rng.randint(17, 90)
        pa, pb = list(range(n)), list(range(n))
        rng.shuffle(pa)
        rng.shuffle(pb)
        E = schreier(S0, n, pa, pb)
        if E is None:
            continue
        assert not sat_colourable(n, E, 3)
        free += 1
        if free == 40:
            break
    print(f"(a') Theorem 1: {free} uniformly random loopless actions (17..90 points): none 3-colourable")
    for k, K, sizes in ((3, 4, (10, 25, 40)), (4, 5, (8, 20)), (3, 5, (8, 20))):
        m = K ** 3
        S = [[("a", 1)]] + [[("b", j)] for j in range(1, k)]
        S += [[("a", -d * d), ("b", K * j), ("a", d * d + d)] for d in range(2, K) for j in range(1, m + 1)]
        for c in sizes:
            n, pa, pb = lift(rng, K, 1, 1, c)
            E = schreier(S, n, pa, pb)
            assert E is not None and not sat_colourable(n, E, K - 1) and sat_colourable(n, E, K)
        print(f"(b) Theorem 2, (k,K)=({k},{K}), m={m}, |S|={2*len(S)}: lifts of Z/{K} with {[K*c for c in sizes]} points: "
              f"chromatic number exactly {K}")


def control_test():
    """balls of the infinite graph Cay(F_2, S_0) are 3-colourable: the obstruction above is not local"""
    neg = {"a": "A", "A": "a", "b": "B", "B": "b"}

    def red(w):
        st = []
        for ch in w:
            if st and st[-1] == neg[ch]:
                st.pop()
            else:
                st.append(ch)
        return "".join(st)

    S = ["a", "aaa"] + ["b" * j + "aa" for j in (1, 2, 3)] + ["B" * j + "aa" for j in (1, 2, 3)]
    S += ["".join(neg[c] for c in reversed(w)) for w in S]
    ball, front = {""}, {""}
    for r in (1, 2, 3):
        front = {red(g + s) for g in front for s in S} - ball
        ball |= front
    idx = {g: i for i, g in enumerate(ball)}
    E = {tuple(sorted((idx[g], idx[h]))) for g in ball for h in (red(g + s) for s in S) if h in idx}
    assert sat_colourable(len(ball), E, 3) and not sat_colourable(len(ball), E, 2)
    print(f"(c) control: ball of radius 3 in Cay(F_2,S_0): {len(ball)} vertices, {len(E)} edges, chromatic number 3")


def lp_tests():
    cyc = [c for c in itertools.product(range(3), repeat=4) if all(c[i] != c[j] for i, j in ((0, 1), (1, 2), (2, 3), (0, 3)))]
    lo = min((c[0] == c[2]) + (c[1] == c[3]) for c in cyc)
    hi = -1
    for l in itertools.product(range(3), repeat=4):
        for r in itertools.product(*[[x for x in range(3) if all(x != l[v] for v in range(4) if v != w)] for w in range(4)]):
            hi = max(hi, sum(l[v] == r[v] for v in range(4)))
    assert lo == 1 and hi == 1
    print(f"LP: 4-cycle: at least {lo} of 2 diagonals mono, so q >= 1/2; b-window: at most {hi} of 4, so q <= 1/4")


def gadget_tests():
    T, F, B = 0, 1, 2
    for n in (2, 3, 4):
        for y in itertools.product((T, F), repeat=n):
            ok = False
            reach = {None}
            # transfer over j: possible colours of r_j
            prev = None
            for j in range(1, n):
                new = set()
                for p, q, r in itertools.permutations((T, F, B)):
                    if r == B or q == y[j]:
                        continue
                    left = {y[0]} if j == 1 else prev
                    if any(p != x for x in left):
                        new.add(r)
                prev = new
            ok = T in prev
            assert ok == (T in y), (n, y, prev)
            if T not in y:
                assert prev == {F}
    print("GAD: clause gadget colourable iff some input is T (n = 2, 3, 4, all inputs)")


def encoding_test():
    """the whole graph G of Theorem 6 for finite groups Q: with two copies (i = 1, 2) the conditions (A), (B)
    contradict the pigeonhole principle, so G must not be 3-colourable; with one copy G must be 3-colourable"""
    Z7 = (list(range(7)), lambda x, y: (x + y) % 7, lambda x: -x % 7, [1, 6], [0, 1, 3])
    P = list(itertools.permutations(range(3)))
    mulp = lambda p, q: tuple(q[i] for i in p)
    invp = lambda p: tuple(p.index(i) for i in range(3))
    S3 = (P, mulp, invp, [(1, 0, 2), (0, 2, 1)], [(0, 1, 2), (1, 0, 2), (1, 2, 0)])
    for name, (Q, mul, inv, gens, T) in (("Z/7", Z7), ("S_3", S3)):
        res = []
        for copies in (1, 2):
            E = set()
            J = [(i, t) for i in range(copies) for t in T]

            def clause(tag, g, ys):
                r_prev = None
                for j in range(1, len(ys)):
                    p, q, r = ((tag, j, x) for x in "pqr")
                    E.update([(p, q), (q, r), (p, r), (r, ("b", g))])
                    E.add((p, ys[0]) if j == 1 else (p, r_prev))
                    E.add((q, ys[j]))
                    r_prev = r
                E.add((r_prev, ("f", g)))

            for g in Q:
                for u, v in itertools.combinations("tfb", 2):
                    E.add(((u, g), (v, g)))
                for s in gens:
                    for u in "tfb":
                        for v in "tfb":
                            if u != v:
                                E.add(((u, g), (v, mul(g, s))))
                for i, t in J:
                    x, xb = ("x", i, t, g), ("xbar", i, t, g)
                    E.update([(x, xb), (x, ("b", g)), (xb, ("b", g))])
                for i in range(copies):
                    clause(("A", g, i), g, [("x", i, t, g) for t in T])
                for (i, t), (i2, t2) in itertools.combinations(J, 2):
                    clause(("B", g, i, t, i2, t2), g, [("xbar", i, t, mul(g, inv(t))), ("xbar", i2, t2, mul(g, inv(t2)))])
            V = {}
            for e in E:
                for v in e:
                    V.setdefault(v, len(V))
            res.append((len(V), sat_colourable(len(V), {(V[u], V[v]) for u, v in E}, 3)))
        assert res[0][1] and not res[1][1]
        print(f"ENC: Theorem 6 graph over {name}, |T|=3: one copy {res[0][0]} vertices, 3-colourable; two copies {res[1][0]} vertices, not 3-colourable")


def aut_test():
    """decoration of Cay(Q, S) for finite Q; colour refinement is not used, only degrees and structure"""
    # Q = A_5 (order 60, not abelian) generated by the images x, y; S = {x, y, xy^2} and inverses, no involutions
    from networkx.algorithms.isomorphism import GraphMatcher
    def mul(p, q):
        return tuple(q[i] for i in p)
    def order(p):
        e, q, n = tuple(range(len(p))), p, 1
        while q != e:
            q, n = mul(q, p), n + 1
        return n
    x = (1, 2, 0, 3, 4)
    y = (0, 1, 3, 4, 2)
    s3 = mul(x, y)
    gens = [x, y, s3]
    assert all(order(s) > 2 for s in gens)
    e = tuple(range(5))
    Q, front = {e}, [e]
    while front:
        front = [h for g in front for h in (mul(g, s) for s in gens) if h not in Q]
        front = list(set(front))
        Q |= set(front)
    G = nx.Graph()
    for g in Q:
        for i, s in enumerate(gens, 1):
            h = mul(g, s)
            G.add_edge(g, h)
            path = [g] + [("x", g, i, j) for j in range(1, i + 2)] + [h]
            nx.add_path(G, path)
            G.add_edge(("x", g, i, 1), ("y", g, i))
    d = len(gens)
    assert all(G.degree(g) == 4 * d for g in Q)
    count = sum(1 for _ in GraphMatcher(G, G).isomorphisms_iter())
    print(f"AUT: |Q| = {len(Q)}, decorated graph with {G.number_of_nodes()} vertices has {count} automorphisms; "
          f"the undecorated Cayley graph is {2*d}-regular")
    assert count == len(Q)


if __name__ == "__main__":
    rng = random.Random(987)
    lp_tests()
    gadget_tests()
    encoding_test()
    aut_test()
    control_test()
    sat_tests(rng)

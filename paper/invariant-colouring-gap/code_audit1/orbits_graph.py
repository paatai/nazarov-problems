#!/usr/bin/env python3
"""Auditor 1: finite tests for Section 7 (Lemma 7.1 and Theorem 1.7).  Evidence only.

(1) Lemma 7.1 by brute force for L = 3, 5, 7, and an example that shows why the cycle must have no chords.
(2) The whole graph G of Step 3 over small finite groups, with "copies" = {1, 2} (as in the paper) or {1}:
    - left multiplications are automorphisms, the action on the vertices is free, G is connected;
    - with two copies G is not 3-colourable (Steps 2 and 4 with the counting measure: 2|Gamma| <= |Gamma| is false);
    - with one copy it is 3-colourable exactly if (A), (B) can be solved, and it can.
    - every 3-colouring found by the solver gives (A) and (B) (Step 4).
(3) The free group: explicit injection iota: F_2 x {1,2} -> F_2, iota(g,i) in gT; the colouring of Step 5 is checked on
    all edges that meet a ball.
"""
import itertools
import random
import sys

from pysat.solvers import Cadical153

rnd = random.Random(7)


# ---------------------------------------------------------------- (1) Lemma 7.1
def cycle_extends(outer, chords=()):
    L = len(outer)
    for col in itertools.product(range(3), repeat=L):
        if all(col[i] != outer[i] for i in range(L)) and all(col[i] != col[(i + 1) % L] for i in range(L)) \
                and all(col[i] != col[j] for i, j in chords):
            return True
    return False


def extend_cycle(outer):
    """The algorithm in the proof of Lemma 7.1; returns the colours of w_1, ..., w_L."""
    L = len(outer)
    s = next(i for i in range(L) if outer[i] != outer[(i + 1) % L])
    o = [outer[(s + i) % L] for i in range(L)]
    R = [set(range(3)) - {x} for x in o]
    w = [None] * L
    w[0] = min(R[0] - R[1])
    prev = w[0]
    for j in range(L - 1, 1, -1):
        w[j] = min(R[j] - {prev})
        prev = w[j]
    w[1] = min(R[1] - {w[2]})
    res = [None] * L
    for i in range(L):
        res[(s + i) % L] = w[i]
    assert all(res[i] != outer[i] and res[i] != res[(i + 1) % L] for i in range(L))
    return res


def lemma71():
    for L in (3, 5, 7):
        for outer in itertools.product(range(3), repeat=L):
            ok = cycle_extends(outer)
            assert ok == (len(set(outer)) > 1)
            if ok:
                extend_cycle(outer)
    # a 5-cycle with the chords 13, 14, 24: every w_l still has exactly one neighbour outside the cycle
    chords = [(0, 2), (0, 3), (1, 3)]
    fails = [o for o in itertools.product(range(3), repeat=5) if len(set(o)) > 1 and not cycle_extends(o, chords)]
    print(f"Lemma 7.1: true for L = 3, 5, 7 (cycles without chords); with chords 13, 14, 24 in a 5-cycle it fails for "
          f"{len(fails)} of {3 ** 5 - 3} non-constant outer colourings")


# ---------------------------------------------------------------- (2) the graph over a finite group
class Group:
    def __init__(self, elems, mul, one):
        self.elems, self.mul, self.one = elems, mul, one
        self.inv = {g: next(h for h in elems if mul(g, h) == one) for g in elems}


def cyclic(n):
    return Group(list(range(n)), lambda x, y: (x + y) % n, 0)


def sym3():
    el = list(itertools.permutations(range(3)))
    return Group(el, lambda p, q: tuple(p[q[i]] for i in range(3)), (0, 1, 2))


def build(mul, inv, elems, S, T, copies):
    """edges of G at the vertices with group coordinate in elems (as listed in (1)-(4))"""
    J = [(i, t) for i in copies for t in T]
    d = len(T)
    L = d + 1 if d % 2 == 0 else d + 2
    L = max(L, 3)
    assert L % 2 == 1 and L > d
    for g in elems:
        for u, v in (("t", "f"), ("f", "b"), ("t", "b")):
            yield (g, u), (g, v)
        for s in S:
            for u in "tfb":
                for v in "tfb":
                    if u != v:
                        yield (g, u), (mul(g, s), v)
        for (i, t) in J:
            yield (g, ("x", i, t)), (g, ("y", i, t))
            yield (g, ("x", i, t)), (g, "b")
            yield (g, ("y", i, t)), (g, "b")
        for i in copies:
            for l in range(L):
                yield (g, ("w", i, l)), (g, ("w", i, (l + 1) % L))
                yield (g, ("w", i, l)), ((g, ("x", i, T[l])) if l < d else (g, "f"))
        for P in itertools.combinations(J, 2):
            for l in range(3):
                yield (g, ("z", P, l)), (g, ("z", P, (l + 1) % 3))
            for l in (0, 1):
                i, t = P[l]
                yield (g, ("z", P, l)), (mul(g, inv(t)), ("y", i, t))
            yield (g, ("z", P, 2)), (g, "f")


def three_colour(edges):
    V = sorted({v for e in edges for v in e}, key=repr)
    idx = {v: i for i, v in enumerate(V)}
    var = lambda v, c: 3 * idx[v] + c + 1
    with Cadical153() as sol:
        for v in V:
            sol.add_clause([var(v, c) for c in range(3)])
            for c, e in ((0, 1), (0, 2), (1, 2)):
                sol.add_clause([-var(v, c), -var(v, e)])
        for (u, v) in edges:
            for c in range(3):
                sol.add_clause([-var(u, c), -var(v, c)])
        if not sol.solve():
            return None
        model = set(x for x in sol.get_model() if x > 0)
        return {v: next(c for c in range(3) if var(v, c) in model) for v in V}


def finite_group_tests():
    S3 = sym3()
    r, s = (1, 2, 0), (1, 0, 2)
    tests = [("Z/4", cyclic(4), [1, 3], [0, 1]), ("Z/5", cyclic(5), [1, 4], [0, 1, 4]), ("Z/6", cyclic(6), [1, 5], [0, 2, 3]),
             ("S_3", S3, [r, S3.inv[r], s], [S3.one, r, s]), ("S_3'", S3, [r, S3.inv[r], s], [S3.one, r, S3.inv[r], s])]
    for name, G, S, T in tests:
        for copies in ((1, 2), (1,)):
            E = list(build(G.mul, lambda x: G.inv[x], G.elems, S, T, copies))
            Eset = {frozenset(e) for e in E}
            assert all(len(e) == 2 for e in Eset)
            V = {v for e in E for v in e}
            # left multiplication is a free action by automorphisms
            for h in G.elems:
                assert {frozenset((G.mul(h, g), v) for g, v in e) for e in Eset} == Eset
                if h != G.one:
                    assert all(G.mul(h, g) != g for g in G.elems)
            # connected
            adj = {v: [] for v in V}
            for e in Eset:
                u, v = tuple(e)
                adj[u].append(v)
                adj[v].append(u)
            st, seen = [next(iter(V))], set()
            seen.add(st[0])
            while st:
                u = st.pop()
                for v in adj[u]:
                    if v not in seen:
                        seen.add(v)
                        st.append(v)
            assert len(seen) == len(V)
            # every w and every z has exactly one neighbour outside its cycle
            for (g, v) in V:
                if isinstance(v, tuple) and v[0] in "wz":
                    out = [q for q in adj[(g, v)] if not (q[0] == g and isinstance(q[1], tuple) and q[1][:2] == v[:2])]
                    assert len(out) == 1 and len(adj[(g, v)]) == 3
            col = three_colour([tuple(e) for e in Eset])
            if len(copies) == 2:
                assert col is None
                res = "not 3-colourable (as Steps 2, 4 predict)"
            else:
                assert col is not None
                Tcol, Fcol, Bcol = col[(G.one, "t")], col[(G.one, "f")], col[(G.one, "b")]
                assert all((col[(g, "t")], col[(g, "f")], col[(g, "b")]) == (Tcol, Fcol, Bcol) for g in G.elems)
                X = {(i, t, g): col[(g, ("x", i, t))] == Tcol for i in copies for t in T for g in G.elems}
                assert all(any(X[i, t, g] for t in T) for i in copies for g in G.elems)
                assert all(sum(X[i, t, G.mul(z, G.inv[t])] for i in copies for t in T) <= 1 for z in G.elems)
                res = "3-colourable, and the colouring satisfies (A) and (B)"
            print(f"Theorem 1.7 over {name}, |T| = {len(T)}, copies {copies}: |V| = {len(V)}, |E| = {len(Eset)}, "
                  f"connected, free action; {res}")


# ---------------------------------------------------------------- (3) the free group
def fmul(x, y):
    x = list(x)
    for l in y:
        if x and x[-1] == -l:
            x.pop()
        else:
            x.append(l)
    return tuple(x)


def finv(x):
    return tuple(-l for l in reversed(x))


def iota(g, i):
    """two different children of g in the tree"""
    ch = [l for l in (1, 2, -1, -2) if not (g and g[-1] == -l)]
    return g + (ch[i - 1],)


def free_group_test(R):
    T = [(1,), (2,), (-1,), (-2,)]
    S = T
    copies = (1, 2)
    ballR = [()]
    front = [()]
    for _ in range(R):
        front = [g + (l,) for g in front for l in (1, 2, -1, -2) if not (g and g[-1] == -l)]
        ballR += front
    assert len({iota(g, i) for g in ballR for i in copies}) == 2 * len(ballR)
    Xval = lambda i, t, g: iota(g, i) == fmul(g, t)
    TT, FF, BB = 0, 1, 2
    J = [(i, t) for i in copies for t in T]
    L = 5
    memo = {}

    def col(v):
        if v in memo:
            return memo[v]
        g, w = v
        if w in ("t", "f", "b"):
            c = {"t": TT, "f": FF, "b": BB}[w]
        elif w[0] == "x":
            c = TT if Xval(w[1], w[2], g) else FF
        elif w[0] == "y":
            c = FF if Xval(w[1], w[2], g) else TT
        elif w[0] == "w":
            outer = [col((g, ("x", w[1], T[l]))) if l < len(T) else FF for l in range(L)]
            for l, cc in enumerate(extend_cycle(outer)):
                memo[(g, ("w", w[1], l))] = cc
            return memo[v]
        else:
            P = w[1]
            outer = [col((fmul(g, finv(P[l][1])), ("y",) + P[l])) for l in (0, 1)] + [FF]
            for l, cc in enumerate(extend_cycle(outer)):
                memo[(g, ("z", P, l))] = cc
            return memo[v]
        memo[v] = c
        return c
    n = 0
    for (u, v) in build(fmul, finv, ballR, S, T, copies):
        n += 1
        assert col(u) != col(v), (u, v)
    print(f"Theorem 1.7 over F_2 with an explicit injection, |T| = 4: colouring of Step 5 proper on {n} edges "
          f"(ball of radius {R})")


if __name__ == "__main__":
    lemma71()
    finite_group_tests()
    free_group_test(5)
    sys.exit(0)

#!/usr/bin/env python3
"""Auditor 1: Step 1 and Step 5 of the proof of Theorem 1.7 on C_2 * C_3 = <s, u | s^2 = u^3 = 1> (non-amenable, with
torsion).  Evidence only.  T = ball of radius r; a matching of (ball of radius R) x {1, 2} into the group with
iota(g, i) in gT is computed with Hopcroft-Karp, then (A), (B) are checked and the graph of Step 3 is coloured by Step 5."""
import itertools
import sys

import networkx as nx

from orbits_graph import build, extend_cycle


def mul(x, y):
    x = list(x)
    for l in y:                      # letters: 0 = s, 1 = u, 2 = u^2
        if x and l == 0 and x[-1] == 0:
            x.pop()
        elif x and l and x[-1]:
            t = (x[-1] + l) % 3
            x.pop()
            if t:
                x.append(t)
        else:
            x.append(l)
    return tuple(x)


def inv(x):
    return tuple((3 - l) % 3 if l else 0 for l in reversed(x))


def ball(r):
    seen, front = {()}, [()]
    for _ in range(r):
        new = []
        for g in front:
            for l in (0, 1, 2):
                h = mul(g, (l,))
                if h not in seen:
                    seen.add(h)
                    new.append(h)
        front = new
    return sorted(seen, key=lambda w: (len(w), w))


def run(r, R):
    T = ball(r)
    dom = ball(R)
    G = nx.Graph()
    left = [("L", g, i) for g in dom for i in (1, 2)]
    G.add_nodes_from(left)
    for g in dom:
        for i in (1, 2):
            for t in T:
                G.add_edge(("L", g, i), ("R", mul(g, t)))
    M = nx.bipartite.hopcroft_karp_matching(G, left)
    size = sum(1 for v in left if v in M)
    print(f"C_2 * C_3: |T| = {len(T)} (ball of radius {r}), |ball of radius {R}| = {len(dom)}: matched {size} of {len(left)}")
    if size < len(left):
        return False
    iota = {(g, i): M[("L", g, i)][1] for g in dom for i in (1, 2)}
    J = [(i, t) for i in (1, 2) for t in T]
    X = lambda i, t, g: iota[g, i] == mul(g, t)
    inner = [z for z in dom if all(mul(z, inv(t)) in set(dom) for t in T)]
    assert all(any(X(i, t, g) for t in T) for g in dom for i in (1, 2))
    assert all(sum(X(i, t, mul(z, inv(t))) for i, t in J) <= 1 for z in inner)
    TT, FF, BB = 0, 1, 2
    d = len(T)
    L = d + 1 if d % 2 == 0 else d + 2
    memo = {}

    def col(v):
        if v in memo:
            return memo[v]
        g, w = v
        if w in ("t", "f", "b"):
            return {"t": TT, "f": FF, "b": BB}[w]
        if w[0] == "x":
            return TT if X(w[1], w[2], g) else FF
        if w[0] == "y":
            return FF if X(w[1], w[2], g) else TT
        if w[0] == "w":
            res = extend_cycle([col((g, ("x", w[1], T[l]))) if l < d else FF for l in range(L)])
            for l, c in enumerate(res):
                memo[g, ("w", w[1], l)] = c
        else:
            P = w[1]
            res = extend_cycle([col((mul(g, inv(P[l][1])), ("y",) + P[l])) for l in (0, 1)] + [FF])
            for l, c in enumerate(res):
                memo[g, ("z", P, l)] = c
        return memo[v]
    n = 0
    for u, v in build(mul, inv, inner, [(0,), (1,), (2,)], T, (1, 2)):
        n += 1
        assert col(u) != col(v)
    print(f"   (A) and (B) hold; the colouring of Step 5 is proper on {n} edges at the {len(inner)} inner points")
    return True


if __name__ == "__main__":
    for r in (1, 2, 3, 4):
        if run(r, 9):
            break
    sys.exit(0)

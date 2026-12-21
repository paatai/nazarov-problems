"""Finite-torus check (evidence, not proof) of constructor_B.md, Theorem 6.4 (triangles + lines).

Group Gamma_n = (L / nL) x| C_3 as in kagome_tjoin_check.py; a = (0, 1) (rotation), b = (e1, 1) (rotation), t = a^{-1} b
(a translation). Target graph: Cay(Gamma_n, {a^+-1, t^+-1}) ("triangles + lines").

Pipeline (exactly the construction of Theorem 6.4, with finite-torus substitutes for the FIID steps):
 1. kagome perfect matching M_K of Cay(Gamma_n, {a^+-1, b^+-1}) by Lemmas 2.1 + 1.2 (kagome_tjoin_check.construct);
 2. E_0 = set of site pairs {x<a>, y<a>} over the b-edges {x, y} of M_K, encoded by the unique t-edge joining the two
    sites (sites = left cosets of <a>); every site has E_0-degree 1 or 3;
 3. rounds of "cherry moves": B = degree-3 sites that are not Y-shaped; I = greedy maximal subset of B with pairwise
    site-lattice distance >= 3 (decreasing site label); at each mu in I toggle the triangle (mu, nu, rho) spanned by two
    E-edges of mu in adjacent directions (choice by labels); repeat until B is empty;
 4. perfect matching of Cay(Gamma_n, {a^+-1, t^+-1}): the t-edges of E, plus the a-edge joining the two free corners of
    every degree-1 site.
Checks: degrees stay in {1, 3} and never increase; each move removes a degree-3 site; the final E has only Y-shaped
degree-3 sites; the result is a perfect matching of the triangles + lines torus; equivariance under random gamma.
"""

import random
from collections import deque

from kagome_tjoin_check import build, construct


def setup(G):
    elems, index, mul, inv, N = G["elems"], G["index"], G["mul"], G["inv"], G["N"]
    a = ((0, 0), 1)
    b = ((1, 0), 1)
    t = mul(inv(a), b)
    assert t[1] == 0 and t != ((0, 0), 0), "t must be a nontrivial translation"
    tnext = [index[mul(g, t)] for g in elems]
    tprev = [index[mul(g, inv(t))] for g in elems]
    anext = [index[mul(g, a)] for g in elems]
    A_of = G["A_of"]
    nS = G["nA"]
    corners = [[] for _ in range(nS)]
    for c in range(N):
        corners[A_of[c]].append(c)
    # cyclic order of the six directions at a site, starting from a corner c0 (c1 = c0 a, c2 = c0 a^2):
    # (c0,+), (c2,-), (c1,+), (c0,-), (c2,+), (c1,-); slot (c,+) is the t-edge with tail c, slot (c,-) the one with tail c t^-1
    slots = []
    for s in range(nS):
        c0 = corners[s][0]
        c1 = anext[c0]
        c2 = anext[c1]
        assert sorted((c0, c1, c2)) == sorted(corners[s])
        slots.append([c0, tprev[c2], c1, tprev[c0], c2, tprev[c1]])  # tails of the six t-edges at s, in cyclic order

    def other_site(s, tail):
        x, y = A_of[tail], A_of[tnext[tail]]
        assert s in (x, y)
        return y if x == s else x

    # site-lattice adjacency and distances
    nbr = [[other_site(s, tl) for tl in slots[s]] for s in range(nS)]
    for s in range(nS):
        assert len(set(nbr[s])) == 6 and s not in nbr[s], "site lattice must be simple (n too small?)"
        for p in range(6):
            u, w = nbr[s][p], nbr[s][(p + 1) % 6]
            assert w in nbr[u], "consecutive directions must span a triangle of the site lattice"
    dist = []
    for s in range(nS):
        d = [-1] * nS
        d[s] = 0
        q = deque([s])
        while q:
            u = q.popleft()
            for w in nbr[u]:
                if d[w] < 0:
                    d[w] = d[u] + 1
                    q.append(w)
        dist.append(d)

    def tedge_between(u, w):
        found = [tl for tl in slots[u] if other_site(u, tl) == w]
        assert len(found) == 1
        return found[0]

    return dict(a=a, b=b, t=t, tnext=tnext, tprev=tprev, anext=anext, corners=corners, slots=slots, nbr=nbr,
                sdist=dist, tedge_between=tedge_between, nS=nS, other_site=other_site)


def triangles_lines(G, H, omega, sched):
    elems, index, mul, inv, N = G["elems"], G["index"], G["mul"], G["inv"], G["N"]
    A_of = G["A_of"]
    nS, slots, nbr, sdist = H["nS"], H["slots"], H["nbr"], H["sdist"]
    tnext, anext, tedge_between = H["tnext"], H["anext"], H["tedge_between"]
    MK, _ = construct(G, omega, sched)
    # step 2: E_0
    E = set()
    for p in MK:
        x, y = tuple(p)
        if A_of[x] == A_of[y]:
            continue
        E.add(tedge_between(A_of[x], A_of[y]))
    lam = [max(omega[c] for c in H["corners"][s]) for s in range(nS)]

    def occ(s):
        return [p for p in range(6) if slots[s][p] in E]

    def is_Y(o):
        return o == [0, 2, 4] or o == [1, 3, 5]

    deg0 = [len(occ(s)) for s in range(nS)]
    assert all(d in (1, 3) for d in deg0), "E_0 degrees must be 1 or 3"
    nonY0 = sum(1 for s in range(nS) if deg0[s] == 3 and not is_Y(occ(s)))
    deg3_0 = sum(1 for d in deg0 if d == 3)
    rounds = moves = 0
    while True:
        B = [s for s in range(nS) if len(occ(s)) == 3 and not is_Y(occ(s))]
        if not B:
            break
        rounds += 1
        I = []
        for s in sorted(B, key=lambda s: -lam[s]):
            if all(sdist[s][u] >= 3 for u in I):
                I.append(s)
        degs_before = [len(occ(s)) for s in range(nS)]
        n3_before = sum(1 for d in degs_before if d == 3)
        toggles = []
        for mu in I:
            o = occ(mu)
            pairs = [(p, (p + 1) % 6) for p in o if (p + 1) % 6 in o]
            assert pairs, "a non-Y 3-subset of Z/6 contains two cyclically adjacent elements"
            p, q = max(pairs, key=lambda pq: (max(lam[nbr[mu][pq[0]]], lam[nbr[mu][pq[1]]]),
                                              min(lam[nbr[mu][pq[0]]], lam[nbr[mu][pq[1]]])))
            nu, rho = nbr[mu][p], nbr[mu][q]
            toggles.append((slots[mu][p], slots[mu][q], tedge_between(nu, rho)))
        for tri in toggles:
            for tl in tri:
                E.symmetric_difference_update({tl})
            moves += 1
        degs_after = [len(occ(s)) for s in range(nS)]
        assert all(d in (1, 3) for d in degs_after), "degrees must stay in {1,3}"
        assert all(degs_after[s] <= degs_before[s] for s in range(nS)), "degrees never increase"
        n3_after = sum(1 for d in degs_after if d == 3)
        assert n3_after <= n3_before - len(I), "each move removes at least one degree-3 site"
    for s in range(nS):
        o = occ(s)
        assert len(o) == 1 or is_Y(o)
    # step 4: perfect matching of the triangles + lines graph
    M = set()
    used = [0] * N
    for tl in E:
        M.add(frozenset((tl, tnext[tl])))
        used[tl] += 1
        used[tnext[tl]] += 1
    for s in range(nS):
        free = [c for c in H["corners"][s] if used[c] == 0]
        assert len(free) in (0, 2)
        if len(free) == 2:
            M.add(frozenset(free))
    a, t = H["a"], H["t"]
    cov = [0] * N
    for p in M:
        x, y = tuple(p)
        g, h = elems[x], elems[y]
        assert mul(inv(g), h) in (a, inv(a), t, inv(t)), "matched pair must be an edge of Cay(Gamma,{a,t})"
        cov[x] += 1
        cov[y] += 1
    assert all(c == 1 for c in cov), "not a perfect matching"
    return M, dict(rounds=rounds, moves=moves, deg3_0=deg3_0, nonY0=nonY0, sites=nS)


def main():
    rng = random.Random(1221)
    sched = lambda m: 2 ** m
    for n in (4, 6, 8, 10, 12, 16):
        G = build(n)
        H = setup(G)
        elems, index, mul, inv = G["elems"], G["index"], G["mul"], G["inv"]
        stats = []
        for trial in range(4):
            omega = [rng.random() for _ in range(G["N"])]
            M, st = triangles_lines(G, H, omega, sched)
            stats.append(st)
            gamma = elems[rng.randrange(G["N"])]
            gi = inv(gamma)
            omega2 = [omega[index[mul(gi, h)]] for h in elems]
            M2, _ = triangles_lines(G, H, omega2, sched)
            gM = {frozenset(index[mul(gamma, elems[x])] for x in p) for p in M}
            assert M2 == gM, "equivariance fails"
        print(f"n={n}: {G['N']} vertices, {H['nS']} sites; per trial (deg-3 sites in E_0, non-Y among them, rounds, "
              f"moves): {[(s['deg3_0'], s['nonY0'], s['rounds'], s['moves']) for s in stats]}; PM + equivariance OK")
    print("ALL CHECKS PASSED")


if __name__ == "__main__":
    main()

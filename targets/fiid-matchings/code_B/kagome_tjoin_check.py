"""Finite-torus sanity check (evidence, not proof) of constructor_B.md, Lemmas 1.2 and 2.1, for the kagome lattice.

Group: Gamma_n = (L / nL) x| C_3, a finite quotient of p3 = <a, b | a^3 = b^3 = (ab)^3 = 1>, where L = (1 - zeta) Z[zeta]
with basis e1 = 1 - zeta, e2 = zeta (1 - zeta); an element (mu, k) acts as z -> zeta^k z + mu; a = (0, 1), b = (e1, 1).
Kagome torus = Cay(Gamma_n, {a^+-1, b^+-1}) (3 n^2 vertices); honeycomb torus H = coset graph with V_A = Gamma/<a>,
V_B = Gamma/<b>, edge g joining g<a> and g<b>.

The script runs the hierarchical pairing of Lemma 2.1 with T = V_B (radii r_m = 2^m, greedy maximal 2r_m-separated nets
ordered by lambda(x) = max label in the coset x, nearest-centre assignment with lambda tie-break, lexicographically largest
geodesics), forms F = mod-2 sum of the walks, checks that the odd-degree set of F is exactly T, builds the matching of
Lemma 1.2 and checks that it is a perfect matching of the kagome torus. It also checks equivariance: running the construction on
the translated labels gamma.omega gives gamma.M.
"""

import random
from collections import deque


def make_group(n):
    def zeta(mu):
        i, j = mu
        return ((-j) % n, (i - j) % n)  # zeta*e1 = e2, zeta*e2 = -e1 - e2

    def zpow(mu, k):
        for _ in range(k % 3):
            mu = zeta(mu)
        return mu

    elems = [((i, j), k) for i in range(n) for j in range(n) for k in range(3)]
    index = {g: t for t, g in enumerate(elems)}

    def mul(g, h):
        (mu, k), (nu, l) = g, h
        z = zpow(nu, k)
        return (((mu[0] + z[0]) % n, (mu[1] + z[1]) % n), (k + l) % 3)

    def inv(g):
        mu, k = g
        kk = (-k) % 3
        z = zpow(mu, kk)
        return (((-z[0]) % n, (-z[1]) % n), kk)

    return elems, index, mul, inv


def build(n):
    elems, index, mul, inv = make_group(n)
    a = ((0, 0), 1)
    b = ((1, 0), 1)
    N = len(elems)
    assert mul(mul(a, a), a) == ((0, 0), 0)
    assert mul(mul(b, b), b) == ((0, 0), 0)
    ab = mul(a, b)
    assert mul(mul(ab, ab), ab) == ((0, 0), 0)
    gens = [a, inv(a), b, inv(b)]
    nbrs = [[index[mul(g, s)] for s in gens] for g in elems]
    for t in range(N):
        assert len(set(nbrs[t])) == 4 and t not in nbrs[t]
    # cosets
    def coset(g, s):
        return frozenset({index[g], index[mul(g, s)], index[mul(mul(g, s), s)]})

    Acos, Bcos = {}, {}
    for g in elems:
        Acos.setdefault(coset(g, a), len(Acos))
        Bcos.setdefault(coset(g, b), len(Bcos))
    A_of = [Acos[coset(g, a)] for g in elems]
    B_of = [Bcos[coset(g, b)] for g in elems]
    nA, nB = len(Acos), len(Bcos)
    # honeycomb: vertices 0..nA-1 (class A), nA..nA+nB-1 (class B); edge t joins A_of[t] and nA + B_of[t]
    V = nA + nB
    inc = [[] for _ in range(V)]
    for t in range(N):
        inc[A_of[t]].append(t)
        inc[nA + B_of[t]].append(t)
    ends = [(A_of[t], nA + B_of[t]) for t in range(N)]
    # all-pairs distances in H
    dist = []
    for s in range(V):
        d = [-1] * V
        d[s] = 0
        q = deque([s])
        while q:
            u = q.popleft()
            for e in inc[u]:
                x, y = ends[e]
                w = y if x == u else x
                if d[w] < 0:
                    d[w] = d[u] + 1
                    q.append(w)
        assert min(d) >= 0, "H must be connected"
        dist.append(d)
    return dict(elems=elems, index=index, mul=mul, inv=inv, nbrs=nbrs, A_of=A_of, B_of=B_of, nA=nA, nB=nB, V=V,
                inc=inc, ends=ends, dist=dist, N=N)


def construct(G, omega, radius=lambda m: 2 ** m):
    nA, nB, V, inc, ends, dist = G["nA"], G["nB"], G["V"], G["inc"], G["ends"], G["dist"]
    VB = list(range(nA, nA + nB))
    lam = {x: max(omega[e] for e in inc[x]) for x in VB}
    T = set(VB)
    Delta = set(T)
    mult = [0] * G["N"]
    diam = max(max(row) for row in dist)
    m = 0
    while Delta:
        m += 1
        r = radius(m)
        # greedy maximal set with pairwise distance > 2r, in decreasing order of lambda
        C = []
        for x in sorted(VB, key=lambda x: -lam[x]):
            if all(dist[x][c] > 2 * r for c in C):
                C.append(x)
        newcount = {}
        for v in Delta:
            c = min(C, key=lambda c: (dist[v][c], -lam[c]))
            assert dist[v][c] <= 2 * r + 1
            newcount[c] = newcount.get(c, 0) + 1
            # lexicographically largest geodesic from v to c
            u = v
            while u != c:
                best = None
                for e in inc[u]:
                    x, y = ends[e]
                    w = y if x == u else x
                    if dist[w][c] == dist[u][c] - 1 and (best is None or omega[e] > omega[best[0]]):
                        best = (e, w)
                mult[best[0]] += 1
                u = best[1]
        Delta = {c for c, k in newcount.items() if k % 2 == 1}
        if 2 * r > diam + 2 and len(Delta) > 0:
            raise RuntimeError("odd |T| on a finite torus: no T-join")
    F = {e for e in range(G["N"]) if mult[e] % 2 == 1}
    # check odd-degree set of F is T
    for v in range(V):
        degF = sum(1 for e in inc[v] if e in F)
        assert (degF % 2 == 1) == (v in T), "T-join property fails"
    # matching of Lemma 1.2
    M = set()
    for v in range(V):
        if v < nA:
            lst = [e for e in inc[v] if e in F]
        else:
            lst = [e for e in inc[v] if e not in F]
        assert len(lst) % 2 == 0
        lst.sort(key=lambda e: omega[e])
        for i in range(0, len(lst), 2):
            M.add(frozenset((lst[i], lst[i + 1])))
    covered = [0] * G["N"]
    for p in M:
        x, y = tuple(p)
        assert y in G["nbrs"][x], "matched pair must be a kagome edge"
        covered[x] += 1
        covered[y] += 1
    assert all(c == 1 for c in covered), "not a perfect matching"
    return M, m


def main():
    rng = random.Random(20261221)
    schedules = {"r_m=2^m": lambda m: 2 ** m, "r_m=ceil(m/2)": lambda m: (m + 1) // 2}
    for n in (2, 4, 6, 8, 10, 12, 16):
        G = build(n)
        elems, index, mul, inv = G["elems"], G["index"], G["mul"], G["inv"]
        for name, sched in schedules.items():
            for trial in range(3):
                omega = [rng.random() for _ in range(G["N"])]
                M, levels = construct(G, omega, sched)
                # equivariance: (gamma omega)_h = omega_{gamma^{-1} h}; expect M(gamma omega) = gamma M(omega)
                gamma = elems[rng.randrange(G["N"])]
                gi = inv(gamma)
                omega2 = [omega[index[mul(gi, h)]] for h in elems]
                M2, _ = construct(G, omega2, sched)
                gM = {frozenset(index[mul(gamma, elems[x])] for x in p) for p in M}
                assert M2 == gM, "equivariance fails"
            print(f"n={n}, {name}: kagome torus with {G['N']} vertices: T-join, perfect matching and equivariance OK "
                  f"(levels used in last run: {levels})")
    print("ALL CHECKS PASSED")


if __name__ == "__main__":
    main()

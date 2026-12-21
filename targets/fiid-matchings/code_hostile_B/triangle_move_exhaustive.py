"""Hostile audit B: exhaustive check of Lemma 6.3(a) and 6.3(b) of constructor_B.md.

Triangular lattice Lambda = Z[zeta] (tau = 1 without loss of generality), directions u_j = (1+zeta)^j.
(a) every 3-subset of Z/6 without two cyclically consecutive elements is {0,2,4} or {1,3,5}; a non-Y 3-subset has one or
    two admissible j (j, j+1 both in the subset).
(b) for the triangle (mu, nu, rho) = (0, u_j, u_{j+1}) and EVERY subset E of the 15 Lambda-edges incident to {mu, nu, rho}
    with deg(mu), deg(nu), deg(rho) in {1,3} and {mu,nu}, {mu,rho} in E, toggling the triangle gives: deg(mu) = 1;
    deg(nu), deg(rho) in {1,3}, never larger than before; both drop 3 -> 1 if {nu,rho} was in E, both unchanged otherwise;
    degrees of all other sites unchanged.  Done for all six j.
"""

import itertools

U = [(1, 0), (1, 1), (0, 1), (-1, 0), (-1, -1), (0, -1)]  # u_j = (1+zeta)^j in coordinates x + y zeta


def add(p, q):
    return (p[0] + q[0], p[1] + q[1])


def check_a():
    count = {0: 0, 1: 0, 2: 0}
    for sh in itertools.combinations(range(6), 3):
        s = set(sh)
        adm = [j for j in range(6) if j in s and (j + 1) % 6 in s]
        if not adm:
            assert s in ({0, 2, 4}, {1, 3, 5}), s
        count[len(adm)] += 1
        assert len(adm) <= 2
    assert count[0] == 2
    return count


def check_b():
    total = 0
    for j in range(6):
        mu = (0, 0)
        nu, rho = U[j], U[(j + 1) % 6]
        assert add(nu, U[(j + 2) % 6]) == rho  # D1: nu and rho adjacent
        edges = set()
        for x in (mu, nu, rho):
            for d in U:
                edges.add(frozenset({x, add(x, d)}))
        edges = sorted(edges, key=lambda e: sorted(e))
        assert len(edges) == 15
        tri = {frozenset({mu, nu}), frozenset({mu, rho}), frozenset({nu, rho})}
        assert tri <= set(edges)
        others = sorted({v for e in edges for v in e} - {mu, nu, rho})
        for mask in range(1 << 15):
            E = {edges[i] for i in range(15) if mask >> i & 1}
            if frozenset({mu, nu}) not in E or frozenset({mu, rho}) not in E:
                continue
            deg = {v: sum(1 for e in E if v in e) for v in (mu, nu, rho)}
            if any(deg[v] not in (1, 3) for v in deg):
                continue
            total += 1
            had = frozenset({nu, rho}) in E
            E2 = E ^ tri
            deg2 = {v: sum(1 for e in E2 if v in e) for v in (mu, nu, rho)}
            assert deg[mu] == 3 and deg2[mu] == 1
            for v in (nu, rho):
                assert deg2[v] in (1, 3) and deg2[v] <= deg[v]
                if had:
                    assert deg[v] == 3 and deg2[v] == 1
                else:
                    assert deg2[v] == deg[v]
            for w in others:
                assert sum(1 for e in E if w in e) == sum(1 for e in E2 if w in e)
    return total


def main():
    cnt = check_a()
    print(f"(a) OK: 3-subsets of Z/6 by number of admissible j: {cnt}")
    n = check_b()
    print(f"(b) OK: {n} local configurations checked (all six directions j)")
    print("ALL EXHAUSTIVE CHECKS PASSED")


if __name__ == "__main__":
    main()

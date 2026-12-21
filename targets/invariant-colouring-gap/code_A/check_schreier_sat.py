# Curated by Paata Ivanisvili
"""Independent test of the lower bounds with a SAT solver (evidence only, not part of the proofs).

Proposition 7: if F_2 acts on a finite set and no s in S has a fixed point, then the Schreier graph has
chromatic number >= chi_inv(F_2, S).  So
(1) for S = S_0 (Theorem 1) no loopless finite Schreier graph may be 3-colourable;
(2) for S = S_{3,K} (Theorem 2; here with the smaller m = (K-1)^2 (K-2)/2, for which the counting
    argument of Theorem 2 still works) no loopless finite Schreier graph may be (K-1)-colourable.
Random actions are generated; "planted" ones are lifts of the homomorphism to Z/4 or Z/K, which have
no fixed points and are 4- or K-colourable.
(3) Balls of Cay(F_2, S_0) are 3-colourable.
"""
import random

from pysat.solvers import Cadical153

from check_F2 import A, B, S_kK, inv, mul, prod


def colourable(n, edges, k):
    with Cadical153() as s:
        def var(v, c):
            return v * k + c + 1
        for v in range(n):
            s.add_clause([var(v, c) for c in range(k)])
        for u, v in edges:
            for c in range(k):
                s.add_clause([-var(u, c), -var(v, c)])
        return s.solve()


def act(word, pa, pb, ia, ib):
    """permutation x -> x.g for g = (n0, m1, n1, ...)"""
    cur = list(range(len(pa)))
    for idx, e in enumerate(word):
        p, ip = (pa, ia) if idx % 2 == 0 else (pb, ib)
        q = p if e > 0 else ip
        for _ in range(abs(e)):
            cur = [q[x] for x in cur]
    return cur


def random_schreier(S, n, rng, planted=None):
    """edge set of a random Schreier graph without loops, or None.
    planted = (M, alpha, beta): lift of a -> alpha, b -> beta in Z/M (n divisible by M)"""
    if planted is None:
        pa, pb = list(range(n)), list(range(n))
        rng.shuffle(pa)
        rng.shuffle(pb)
    else:
        M, al, be = planted
        cl = [list(range(t, n, M)) for t in range(M)]
        pa, pb = [0] * n, [0] * n
        for p, sh in ((pa, al), (pb, be)):
            for t in range(M):
                tgt = cl[(t + sh) % M][:]
                rng.shuffle(tgt)
                for x, y in zip(cl[t], tgt):
                    p[x] = y
    ia, ib = [0] * n, [0] * n
    for x in range(n):
        ia[pa[x]] = x
        ib[pb[x]] = x
    edges = set()
    for s in S:
        p = act(s, pa, pb, ia, ib)
        for x in range(n):
            if p[x] == x:
                return None
            edges.add((min(x, p[x]), max(x, p[x])))
    return edges


def main():
    rng = random.Random(7)
    S0 = [A(1), A(3)] + [prod(B(j), A(2)) for j in (1, 2, 3, -1, -2, -3)]
    S0 = S0 + [inv(s) for s in S0]
    assert len(set(S0)) == 16
    found = tried = 0
    for n in list(range(16, 121, 8)) * 3:
        for planted in (None, (4, 1, 0)):
            for _ in range(400 if planted is None else 1):
                tried += 1
                E = random_schreier(S0, n, rng, planted)
                if E is None:
                    continue
                found += 1
                assert not colourable(n, E, 3), "a 3-colourable Schreier graph was found"
                if planted:
                    assert colourable(n, E, 4)
                break
    print(f"Theorem 1: {found} loopless Schreier graphs (out of {tried} samples, 16..120 points): none is 3-colourable")

    for K, sizes in ((4, (40, 80, 120, 160)), (5, (60, 100, 150))):
        m = (K - 1) ** 2 * (K - 2) // 2
        S = S_kK(3, K, m)
        for n in sizes:
            for rep in range(3):
                E = random_schreier(S, n, rng, (K, 1, 1))
                assert E is not None
                assert not colourable(n, E, K - 1), "a (K-1)-colourable Schreier graph was found"
                assert colourable(n, E, K)
        print(f"Theorem 2, k=3, K={K}, m={m}, |S|={len(S)}: {3*len(sizes)} loopless Schreier graphs on {sizes} points: "
              f"chromatic number exactly {K}")

    ball = {(0,)}
    frontier = {(0,)}
    for r in range(1, 4):
        frontier = {mul(g, s) for g in frontier for s in S0} - ball
        ball |= frontier
        idx = {g: i for i, g in enumerate(ball)}
        E = {(min(idx[g], idx[h]), max(idx[g], idx[h])) for g in ball for h in (mul(g, s) for s in S0) if h in idx}
        print(f"Theorem 1: ball of radius {r}: {len(ball)} vertices, {len(E)} edges, 3-colourable: "
              f"{colourable(len(ball), E, 3)}, 2-colourable: {colourable(len(ball), E, 2)}")


if __name__ == "__main__":
    main()

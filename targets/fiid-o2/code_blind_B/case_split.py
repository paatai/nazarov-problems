r"""Evidence for the case splits P3 (tricosm) and P5 (hexacosm), for P0's dispatch, and the P6 test sets.
Evidence only, not a proof.  Run: nice -n 10 python3 case_split.py [n_random]

For every generating set S (random sets in a box, plus the P6 test sets) with <S_odd> of infinite index:
  * if S has a translation: Theorem B; if S has an element a with h(a) = +-1: check that some even b is outside <a>
    (Theorem B''); otherwise (ii)-(iv) of Lemma 6.1 hold and:
  * tricosm: T1 / T2 / T3 as in P3, with every claimed property checked (T1: all odd elements commute with a,
    <S_odd> has trivial translation part (so it is infinite cyclic), an even b not commuting with a; T2: an even c
    with 3 not dividing h(c) that does not commute with the non-central odd a; T3: [Gamma : <a, S_even>] <= |h(a)|/3
    for every odd a);
  * hexacosm: (A) or (B) as in P5; in case (B) the vector U, the image phi(S), the hypotheses of Theorem O for phi(S),
    and the two routes R+ and R- of Section 5 (theorem_O.SystemO.route) are checked.
"""
import sys
import random
from gammagrp import Group, generates, sym, subgroup_info
import theorem_O

GT, GH = Group("tri"), Group("hex")
assert theorem_O.G.name == "hex"


def is_odd(g):
    return g[2] % 2 != 0


def in_cyclic(G, b, a):
    if a[2] == 0:
        return False
    if b[2] % a[2] != 0:
        return False
    return G.pw(a, b[2] // a[2]) == b


def conj_U(G, U, g):
    """phi(g) = (U,0)^{-1} g (U,0)."""
    Ue = (U[0], U[1], 0)
    return G.mul(G.mul(G.inv(Ue), g), Ue)


def mat_pow(G, n):
    return G.pows[n % G.o]


def find_U(G, a):
    """U with (U,0)^{-1} a (U,0) = t^{h(a)}, per Lemma O.2(ii), or None."""
    q = a[2]
    u = (a[0], a[1])
    R = mat_pow(G, q)
    M = ((1 - R[0][0], -R[0][1]), (-R[1][0], 1 - R[1][1]))
    det = M[0][0] * M[1][1] - M[0][1] * M[1][0]
    if q % 3 != 0:
        assert det == 1, det
        inv = ((M[1][1], -M[0][1]), (-M[1][0], M[0][0]))
        U = (inv[0][0] * u[0] + inv[0][1] * u[1], inv[1][0] * u[0] + inv[1][1] * u[1])
    else:
        assert M == ((2, 0), (0, 2))
        if u[0] % 2 or u[1] % 2:
            return None
        U = (u[0] // 2, u[1] // 2)
    assert conj_U(G, U, a) == (0, 0, q)
    return U


def classify(G, S, verbose=False):
    So = [s for s in S if is_odd(s)]
    Se = [s for s in S if not is_odd(s)]
    assert So, "a generating set has odd elements"
    if subgroup_info(G, So)[3] is not None:
        return "finite-index <S_odd> (not in P0)", None
    if any(s[2] == 0 for s in S):
        return "Theorem B", None
    ones = [s for s in S if abs(s[2]) == 1]
    if ones:
        for a in ones:
            assert any(not in_cyclic(G, b, a) for b in Se), "B'' would fail"
        return "Theorem B''", None
    # (ii)-(iv) of Lemma 6.1 hold
    assert all(abs(s[2]) >= 3 for s in So) and Se
    if G.name == "tri":
        t1 = [a for a in So if a[2] % 3 != 0]
        if t1:
            a = t1[0]
            assert all(G.commute(a, x) for x in So), "T1: odd elements commute"
            assert subgroup_info(G, So)[1] == 0, "T1: <S_odd> has no translations (infinite cyclic)"
            bs = [b for b in Se if not G.commute(a, b)]
            assert bs, "T1: an even b not commuting with a"
            return "T1 -> B'''(i)", (a, bs[0])
        noncen = [a for a in So if not G.is_central(a)]
        if noncen:
            a = noncen[0]
            cs = [c for c in Se if (c[2] // 2) % 3 != 0 and not G.commute(a, c)]
            assert cs, "T2: an even c with h(c) = 2m, 3 not dividing m, not commuting with a"
            return "T2 -> Theorem K", (a, cs[0])
        for a in So:
            q = abs(a[2])
            d, r, ix, full = subgroup_info(G, [a] + Se)
            assert full is not None and full <= q // 3, ("T3 index", a, full)
        return "T3 -> B'''(iv)", (So[0], None)
    # hexacosm
    for c in S:
        if c[2] % 6 in (2, 4):
            for a in So:
                if not G.commute(a, c):
                    return "(A) -> Theorem K", (a, c)
    for a in So:
        U = find_U(G, a)
        if U is None:
            continue
        bs = [b for b in S if b[2] % 6 == 0 and b[2] != 0 and not G.is_central(b)]
        if not bs:
            continue
        b = bs[0]
        phiS = sorted(conj_U(G, U, s) for s in S)
        q = abs(a[2])
        assert (0, 0, q) in phiS and (0, 0, -q) in phiS
        pb = conj_U(G, U, b)
        assert pb == b and (pb[0], pb[1]) != (0, 0) and pb[2] % 6 == 0 and pb[2] != 0
        if pb[2] < 0:
            pb = GH.inv(pb)
        k = pb[2] // 6
        sysO = theorem_O.SystemO(q, (pb[0], pb[1]), k, phiS)
        for v0 in [(0, 0), (1, -2), (3, 1)]:
            if not sysO.inV0(v0):
                v0 = (v0[0] - sysO.w[0], v0[1] - sysO.w[1])
            for s in (0, 6, -12):
                sysO.route(v0, s, +1)
            for s in (3, 9, -3):
                sysO.route(v0, s, -1)
        sub = "alpha: 3 does not divide h(a)" if a[2] % 3 else ("beta: 3 | h(a), U = %s" % ("0" if U == (0, 0) else "non-zero"))
        return "(B) -> Theorem O + F0 [%s]" % sub, (a, U, b)
    raise AssertionError(("neither (A) nor (B)", S))


def random_gen(rng, G):
    kind = rng.random()
    x, y = rng.randint(-2, 2), rng.randint(-2, 2)
    if kind < 0.45:
        n = rng.choice([3, 5, 7, 9, 15]) * rng.choice([1, -1])
    elif kind < 0.97:
        n = rng.choice([2, 4, 6, 8, 10, 12]) * rng.choice([1, -1])
    else:
        n = rng.choice([0, 1])
    if rng.random() < 0.35:
        x, y = 0, 0
    if (x, y, n) == (0, 0, 0):
        n = 3
    return (x, y, n)


P6 = [
    ("hex", [(0, 0, 5), (1, 0, 6)], "{t^5, e1 t^6}"),
    ("hex", [(1, 0, 5), (1, 1, 6)], "{e1 t^5, (1,1) t^6}"),
    ("tri", [(1, 0, 5), (0, 1, 6)], "{e1 t^5, e2 t^6}"),
    ("tri", [(0, 0, 3), (0, 0, 8), (1, 0, 8)], "{t^3, t^8, e1 t^8}"),
    ("tri", [(0, 0, 15), (1, 0, 10), (2, 0, 10), (0, 0, 6)], "{t^15, e1 t^10, 2e1 t^10, t^6}"),
    # the two examples of sheet item (5)(d)
    ("tri", [(1, 0, 3), (0, 0, 4)], "(5)(d) {e1 t^3, t^4}"),
    ("hex", [(1, 0, 3), (1, 0, 2)], "(5)(d) {e1 t^3, e1 t^2}"),
    # extra: hexacosm sub-case beta with U != 0 (a = (2 e1, 3), c = phi^{-1}(t^2) with U = e1)
    ("hex", [(2, 0, 3), (1, -1, 2), (0, 1, 6)], "extra {(2e1) t^3, (1,-1) t^2, e2 t^6}"),
    # P7: all odd
    ("tri", [(0, 0, 1), (1, 0, 1)], "P7 {t, e1 t}"),
    ("hex", [(0, 0, 1), (1, 0, 1)], "P7 {t, e1 t}"),
]


def in_5d(G, S):
    So = [s for s in S if is_odd(s)]
    return (not any(s[2] == 0 for s in S)) and (not any(abs(s[2]) == 1 for s in S)) and \
        subgroup_info(G, So)[3] is None


def main():
    n_random = int(sys.argv[1]) if len(sys.argv) > 1 else 4000
    print("P6 test sets (and the (5)(d) and P7 examples):")
    for name, gens, label in P6:
        G = GT if name == "tri" else GH
        S = sym(gens, G)
        cls, data = classify(G, S)
        print(f"  {name} {label}: generates={generates(G, S)}, in (5)(d)={in_5d(G, S)}, route: {cls}, data={data}")
    rng = random.Random(2026)
    for name in ("tri", "hex"):
        G = GT if name == "tri" else GH
        counts = {}
        tried = 0
        while sum(counts.values()) < n_random:
            tried += 1
            gens = [random_gen(rng, G) for _ in range(rng.choice([2, 2, 3, 3, 4]))]
            S = sym(gens, G)
            if (0, 0, 0) in S or not generates(G, S):
                continue
            cls, _ = classify(G, S)
            counts[cls] = counts.get(cls, 0) + 1
        print(f"{name}: {sum(counts.values())} random generating sets (of {tried} candidates):")
        for k_, v_ in sorted(counts.items()):
            print(f"    {k_}: {v_}")
    print("no generating set fell through the case split (an AssertionError would have been raised)")


if __name__ == "__main__":
    main()

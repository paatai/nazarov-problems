# Curated by Paata Ivanisvili
"""Independent check of the kernels in anc/certificates.json of the merged version (Propositions 4.2, 4.4 and the printed example).
Uses the routines of ../code_audit2/check_certificates.py (own formulas, Bernstein subdivision); nothing is imported from anc/verify.py.  At the end: the proof of
Theorem 1.2 as a computation, the closure of the certified pairs under (R1)-(R3) for all d <= 60 and all s in (1/8)Z.
usage: python3 check_merged.py [certificates.json]"""
import json
import os
import sys
from fractions import Fraction as Fr

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "code_audit2"))
import check_certificates as c  # noqa: E402


def fixed(r):
    s, d = r["s"], r["d"]
    terms = [(a, b, e, Fr(x)) for a, b, e, x in r["terms"]]
    K = c.structure(s, terms)
    assert (s + 1) // 2 <= K and 2 * K < d
    q, L, l0 = c.overT(c.pol(s, d, terms, K)), lambda l: Fr(l * (l + d - 2), 4), 0
    while True:
        ok, cnt = c.positive_2(c.shift(q, L(l0)), Fr(d * d, 4)) if l0 in (1, 2, 3, 4, 6, 9, 14, 20, 30, 40, 60) else (False, 0)
        if ok:
            return "(%d,%d): %d terms, K = %d; l < %d one by one, l >= %d with %d triangles: OK" % (s, d, len(terms), K, l0, l0, cnt)
        assert l0 < 70 and c.positive_1(c.by_x(q, L(l0))), (s, d, l0)
        l0 += 1


def mul1(p, q):
    r = [Fr(0)] * (len(p) + len(q) - 1)
    for i, x in enumerate(p):
        for j, y in enumerate(q):
            r[i + j] += x * y
    return r


def order15(r, negative):
    terms = [(a, b, e, Fr(x)) for a, b, e, x in r["terms"]]
    K = c.structure(15, terms)
    q = c.overT(c.polQ(terms, K))
    xi = lambda n: Fr(n + 15, 2)

    def fac(x):
        m = {}
        for i in range(1, K + 1):
            m[(x - i) ** 2] = m.get((x - i) ** 2, 0) + 1
        return m
    for n in range(13):                                    # (i)
        xs = [xi(n)]
        while xs[-1] + 1 <= 20:
            xs.append(xs[-1] + 1)
        need = {}
        for x in xs:
            for a, k in fac(x).items():
                need[a] = max(need.get(a, 0), k)
        tot, w = [Fr(0)] * 40, Fr(1)
        for i, x in enumerate(xs):
            p = [w * v for v in c.by_x(q, x)]
            for a, k in need.items():
                for _ in range(k - fac(x).get(a, 0)):
                    p = mul1(p, [a, Fr(1)])
            tot = [t + (p[j] if j < len(p) else 0) for j, t in enumerate(tot)]
            w *= Fr(2 * i + 1, 2 * i + 2)
        assert c.positive_1(tot), n
    neg = {}                                               # B' itself: negative values of N_1(xi_n,.)
    for n in range(13):
        p = c.by_x(q, xi(n))
        for T in [Fr(k, 4) for k in range(0, 400)]:
            if sum(v * T ** j for j, v in enumerate(p)) < 0:
                neg[n] = str(T)
                break
    assert sorted(neg.items()) == [(n, T) for n, T in negative]
    for n in range(13, 100):                               # (ii)
        assert c.positive_1(c.by_x(q, xi(n))), n
    ok, cnt = c.positive_xi(q, xi(100), 64)
    assert ok
    return ("order 15: %d terms, K = %d; (i) n <= 12: OK; (ii) 13 <= n < 100 one by one, n >= 100 with %d boxes: OK\n"
            "   N_1(xi_n,T) < 0 at (n: T) %s" % (len(terms), K, cnt, neg))


def theorem():
    """(a) and (b)-(d) of Theorem 1.2 from the certified pairs, by (R1), (R3) only; s in (1/8)Z"""
    M = {15, 17, 19, 21, 23, 25, 27, 31}
    M |= {60 - m for m in M}
    base = {(Fr(m), 60) for m in M} | {(Fr(14), d) for d in range(15, 90)} | {(Fr(d - 14), d) for d in range(16, 90)}
    first = {}
    pos = set()
    for d in range(2, 61):
        for k in range(9, 8 * d):
            s = Fr(k, 8)
            pos_direct = (s, d) in base or any(1 <= s1 - s <= d1 - d for s1, d1 in base if d1 > d)
            if pos_direct:
                pos.add((s, d))
        pos |= {(d - s, d) for s, e in pos if e == d and s < d - 1}
        first[d] = [Fr(k, 8) for k in range(9, 8 * d) if (Fr(k, 8), d) not in pos]
    assert all(not first[d] for d in range(2, 59)), "(a), (b)"
    assert all(s.denominator > 1 for s in first[59]), "(c)"
    assert all(s.denominator > 1 or s % 2 == 0 for s in first[60]), "(d)"
    assert all(14 < s < d - 14 for d in first for s in first[d]), "(a)"
    ints = [int(s) for s in first[60] if s.denominator == 1]
    assert ints == list(range(16, 45, 2))
    return "Theorem 1.2 from (R1), (R3): OK for d <= 60; integers that are not covered for d = 60: %s" % ints


if __name__ == "__main__":
    path = sys.argv[1] if len(sys.argv) > 1 else os.path.join(c.PAPER, "anc", "certificates.json")
    data = json.load(open(path))
    print("Curated by Paata Ivanisvili\nOutput of check_merged.py (exact arithmetic)")
    for r in data["positive"] + [data["example"]]:
        print(fixed(r), flush=True)
    neg = [[int(n), str(T)] for n, T in data["order15"]["negative"]]
    out = order15(data["positive"][0], neg)
    print(out, flush=True)
    print(theorem())
    print("ALL CHECKS PASSED")

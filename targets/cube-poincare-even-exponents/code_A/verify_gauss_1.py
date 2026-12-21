# Curated by Paata Ivanisvili
"""Exact verification no. 1 (standard library only) of the certificates certificate_q6.json and certificate_q8.json.

Lemma 3.1 of constructor_A.md:  with  s = (1+x^2)^{-1} sum c_{kl} b^k x^l m^{q-k}  and
    P = g^q - b^q - m^q + s_b (g - m - x b) - s_x + x s
one has, as an identity of polynomials in g, m, b and z (z stands for x b),
    (b^2+z^2)^2 P = sum_{i,j} G_ij v_i v_j ,      G positive definite.
Here everything is a homogeneous polynomial in (g,m,z,b), stored as a dictionary exponent -> Fraction; x is eliminated by z = x b.
"""
import json
import os
from fractions import Fraction as Fr

HERE = os.path.dirname(os.path.abspath(__file__))


def mul(A, B):
    D = {}
    for e, c in A.items():
        for f, d in B.items():
            k = (e[0] + f[0], e[1] + f[1], e[2] + f[2], e[3] + f[3])
            D[k] = D.get(k, 0) + c * d
    return D


def add(A, B, t=1):
    for e, c in B.items():
        A[e] = A.get(e, 0) + t * c


def ldl(A):
    """pivots of the exact LDL^T factorisation"""
    A = [r[:] for r in A]
    n, piv = len(A), []
    for i in range(n):
        p = A[i][i]
        piv.append(p)
        if p <= 0:
            return piv
        for j in range(i + 1, n):
            if A[j][i]:
                f = A[j][i] / p
                for k in range(i, n):
                    A[j][k] -= f * A[i][k]
    return piv


def check(q):
    d = json.load(open(os.path.join(HERE, f"certificate_q{q}.json")))
    assert d["q"] == q
    G = [[Fr(x) for x in r] for r in d["G"]]
    vec = [{tuple(e): Fr(c) for e, c in v} for v in d["vectors"]]
    n = len(G)
    assert len(vec) == n and all(len(r) == n for r in G) and all(G[i][j] == G[j][i] for i in range(n) for j in range(n))
    # left side; monomials are (g, m, z, b)
    R = {(0, 0, 0, 2): Fr(1), (0, 0, 2, 0): Fr(1)}                         # b^2+z^2 = b^2 (1+x^2)
    L = mul(mul(R, R), {(q, 0, 0, 0): Fr(1), (0, 0, 0, q): Fr(-1), (0, q, 0, 0): Fr(-1)})
    seen = set()
    for k, l, c in d["s"]:
        c, mm = Fr(c), q - k
        assert 1 <= k <= q and 0 <= l <= k + 1 and (k, l) not in seen
        seen.add((k, l))
        # the term c b^k x^l m^{q-k}/(1+x^2) of s, multiplied by b^4 (1+x^2)^2 = (b^2+z^2)^2
        T = {}
        add(T, {(1, mm, l, k + 1 - l): k * c, (0, mm + 1, l, k + 1 - l): -k * c, (0, mm, l + 1, k + 1 - l): -k * c})   # s_b (g-m-z)
        if l:
            add(T, {(0, mm, l - 1, k + 3 - l): -l * c})                       # - s_x, derivative of x^l
        add(T, {(0, mm, l + 1, k + 1 - l): c})                                # + x s
        T = mul(R, T)
        add(T, {(0, mm, l + 1, k + 3 - l): 2 * c})                            # - s_x, derivative of 1/(1+x^2)
        add(L, T)
    S = {}
    for i in range(n):
        for j in range(n):
            if G[i][j]:
                add(S, mul(vec[i], vec[j]), G[i][j])
    add(L, S, -1)
    assert all(c == 0 for c in L.values())
    piv = ldl(G)
    assert len(piv) == n and min(piv) > 0
    print(f"q={q}: identity verified ({len(L)} monomials), G is {n} x {n}, all pivots positive, smallest pivot {float(min(piv)):.5f},",
          "largest denominator in G:", max(x.denominator for r in G for x in r))


if __name__ == "__main__":
    check(6)
    check(8)
    print("ALL CHECKS PASSED")

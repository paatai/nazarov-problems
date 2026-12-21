# Curated by Paata Ivanisvili
"""Independent exact verification of Lemma 3.1 (q = 6 and q = 8).  Nothing is imported from code_A; only the JSON data are read.

A. The identity  b^4 (1+x^2)^2 P = <v, G v>  (z = x b) by two methods:
   A1. evaluation from the literal definition of P (derivatives of s by dual numbers over Q) at a unisolvent set of points, with b = 1.
       Both sides are then polynomials of total degree <= q+4 in (g,m,x) (checked below on the data), and a polynomial of total degree <= d
       in 3 variables that vanishes at all integer points i,j,k >= 0, i+j+k <= d, is zero.  The case b != 0 follows by homogeneity
       (both sides are homogeneous of degree q+4 under (g,m,b) -> (tg,tm,tb), x fixed), the case b = 0 by continuity.
   A2. expansion in Q[g,m,b,x] with a polynomial library (python-flint), derivatives taken by the library.
B. Positive definiteness of G by three exact methods: signs of the coefficients of the characteristic polynomial (all roots of a symmetric
   matrix are real, so strictly alternating signs mean that all are positive), leading minors of the reversed matrix (determinants of
   integer matrices), and pivots of the symmetric elimination with diagonal pivoting.
C. Structure used in the text: s is a polynomial in (x,b,m) divided by 1+x^2 > 0, degrees, s(x,0,m) = 0, s_b(x,0,m) = -q m^(q-1).
D. Size of the smallest eigenvalue (rational lower bound by a shift: G - t I is still positive definite).
"""
import json, os, sys
from fractions import Fraction as Fr
from itertools import product
import flint

HERE = os.path.dirname(os.path.abspath(__file__))
DATA = os.path.join(HERE, "..", "code_A")


class D2:
    """dual numbers u + ux*eps_x + ub*eps_b, first order, over Q"""
    __slots__ = ("u", "x", "b")

    def __init__(s, u, x=0, b=0):
        s.u, s.x, s.b = Fr(u), Fr(x), Fr(b)

    def __add__(s, o):
        o = o if isinstance(o, D2) else D2(o)
        return D2(s.u + o.u, s.x + o.x, s.b + o.b)
    __radd__ = __add__

    def __mul__(s, o):
        o = o if isinstance(o, D2) else D2(o)
        return D2(s.u * o.u, s.x * o.u + s.u * o.x, s.b * o.u + s.u * o.b)
    __rmul__ = __mul__

    def inv(s):
        w = 1 / s.u
        return D2(w, -s.x * w * w, -s.b * w * w)

    def pw(s, k):
        r = D2(1)
        for _ in range(k):
            r = r * s
        return r


def P_literal(q, terms, g, m, b, x):
    X, B = D2(x, 1, 0), D2(b, 0, 1)
    num = D2(0)
    for k, l, c in terms:
        num = num + (c * Fr(m) ** (q - k)) * (B.pw(k) * X.pw(l))
    s = num * (D2(1) + X * X).inv()
    return Fr(g) ** q - Fr(b) ** q - Fr(m) ** q + s.b * (g - m - x * b) - s.x + x * s.u


def pivots_with_pivoting(A):
    A = [r[:] for r in A]
    n, piv, act = len(A), [], list(range(len(A)))
    while act:
        i = max(act, key=lambda t: A[t][t])
        p = A[i][i]
        piv.append(p)
        if p <= 0:
            return piv
        act.remove(i)
        for a in act:
            f = A[a][i] / p
            if f:
                for c in act:
                    A[a][c] -= f * A[i][c]
    return piv


def is_pd_int(M):
    """positive definiteness of a symmetric integer matrix: strictly alternating signs of the characteristic polynomial"""
    cp = flint.fmpz_mat(M).charpoly()
    c = [int(t) for t in cp.coeffs()]
    n = len(M)
    assert len(c) == n + 1 and c[n] == 1
    return all((c[n - i] > 0) == (i % 2 == 0) and c[n - i] != 0 for i in range(n + 1))


def run(q):
    d = json.load(open(os.path.join(DATA, f"certificate_q{q}.json")))
    terms = [(k, l, Fr(c)) for k, l, c in d["s"]]
    G = [[Fr(t) for t in r] for r in d["G"]]
    V = [[(tuple(e), Fr(c)) for e, c in v] for v in d["vectors"]]
    n = len(G)
    assert d["q"] == q and len(V) == n and all(len(r) == n for r in G)
    assert all(G[i][j] == G[j][i] for i in range(n) for j in range(n))
    # C. structure
    assert len({(k, l) for k, l, _ in terms}) == len(terms)
    assert all(1 <= k <= q and 0 <= l <= k + 1 and (k + l) % 2 == 1 for k, l, _ in terms)
    assert sorted((l, c) for k, l, c in terms if k == 1) == [(0, Fr(-q)), (2, Fr(-q))]      # s_b(x,0,m) = -q m^(q-1)
    assert all(sum(e) == q // 2 + 2 for v in V for e, _ in v)
    full = {(k, l) for k in range(1, q + 1) for l in range(k + 2) if (k + l) % 2}
    print(f"q={q}: {len(terms)} coefficients c_kl (all {len(full)} admissible (k,l): {full == {(k, l) for k, l, _ in terms}}), G of size {n}")
    # total degree in (g,m,x) at b=1: left side <= q+4 because l + (q-k) <= q+1; right side <= 2(q/2+2)
    assert max(l + q - k for k, l, _ in terms) <= q + 1
    # A1
    deg, cnt = q + 4, 0
    GI = [[(j, G[i][j]) for j in range(n) if G[i][j]] for i in range(n)]
    for i in range(deg + 1):
        for j in range(deg + 1 - i):
            for k in range(deg + 1 - i - j):
                g, m, x, b = Fr(i), Fr(j), Fr(k), Fr(1)
                left = b ** 4 * (1 + x * x) ** 2 * P_literal(q, terms, g, m, b, x)
                z = x * b
                v = [sum(c * g ** e[0] * m ** e[1] * z ** e[2] * b ** e[3] for e, c in w) for w in V]
                right = sum(v[a] * sum(t * v[c] for c, t in GI[a]) for a in range(n) if v[a])
                assert left == right, (g, m, b, x, left, right)
                cnt += 1
    # a few points with b != 1, negative and fractional entries (redundant)
    pts = [(-3, 2, Fr(-1, 2), Fr(5, 3)), (Fr(7, 2), Fr(-9, 5), 2, Fr(-11, 7)), (1, 1, Fr(1, 100), -40), (0, Fr(3, 7), -5, Fr(1, 9)), (-2, -2, 3, 0)]
    for g, m, b, x in pts:
        g, m, b, x = map(Fr, (g, m, b, x))
        v = [sum(c * g ** e[0] * m ** e[1] * (x * b) ** e[2] * b ** e[3] for e, c in w) for w in V]
        assert b ** 4 * (1 + x * x) ** 2 * P_literal(q, terms, g, m, b, x) == sum(v[a] * t * v[c] for a in range(n) for c, t in GI[a])
    print(f"   A1: identity holds at all {cnt} points of the unisolvent set (total degree {deg}, b = 1) and at {len(pts)} further points")
    # A2
    ctx = flint.fmpq_mpoly_ctx.get(["g", "m", "b", "x"], "lex")
    g, m, b, x = ctx.gens()
    q_ = lambda f: flint.fmpq(f.numerator, f.denominator)
    N = ctx.constant(0)
    for k, l, c in terms:
        N += q_(c) * b ** k * x ** l * m ** (q - k)
    w = 1 + x * x
    # (1+x^2)^2 P with s = N/w: s_b = N_b/w, s_x = N_x/w - 2x N/w^2
    L = w * w * (g ** q - b ** q - m ** q) + w * N.derivative(2) * (g - m - x * b) - w * N.derivative(3) + 2 * x * N + x * w * N
    L = b ** 4 * L
    vp = [sum((q_(c) * g ** e[0] * m ** e[1] * (x * b) ** e[2] * b ** e[3] for e, c in v), ctx.constant(0)) for v in V]
    R = ctx.constant(0)
    for a in range(n):
        t = ctx.constant(0)
        for c, h in GI[a]:
            t += q_(h) * vp[c]
        R += vp[a] * t
    assert L == R and len((L - R).coeffs()) == 0
    print(f"   A2: identity holds in Q[g,m,b,x] ({len(L.coeffs())} monomials)")
    # B
    den = 1
    for r in G:
        for t in r:
            den = max(den, t.denominator)
    assert all((t * den).denominator == 1 for r in G for t in r) and den & (den - 1) == 0
    M = [[int(t * den) for t in r] for r in G]
    assert is_pd_int(M)
    rev = [[M[n - 1 - i][n - 1 - j] for j in range(n)] for i in range(n)]
    mins = [int(flint.fmpz_mat([r[:k] for r in rev[:k]]).det()) for k in range(1, n + 1)]
    assert all(t > 0 for t in mins)
    piv = pivots_with_pivoting(G)
    assert len(piv) == n and min(piv) > 0
    dt = flint.fmpq(int(flint.fmpz_mat(M).det()), 1)
    pr = Fr(1)
    for p in piv:
        pr *= p
    assert pr * Fr(den) ** n == int(flint.fmpz_mat(M).det())
    print(f"   B: G positive definite by 3 exact methods; denominators divide {den}; smallest pivot (diagonal pivoting) {float(min(piv)):.6f}")
    # D. largest dyadic t = 2^-k with G - tI positive definite
    k = 0
    while True:
        S = max(den, 2 ** k)
        M2 = [[int(G[i][j] * S) - (S // 2 ** k if i == j else 0) for j in range(n)] for i in range(n)]
        if is_pd_int(M2):
            break
        k += 1
    print(f"   D: G - 2^-{k} I is positive definite (exact), so the smallest eigenvalue of G is at least 2^-{k} = {2.0 ** -k}")
    return k


if __name__ == "__main__":
    print("Curated by Paata Ivanisvili\nOutput of certificate_check.py")
    for q in (6, 8):
        run(q)
    print("ALL ASSERTIONS PASSED")

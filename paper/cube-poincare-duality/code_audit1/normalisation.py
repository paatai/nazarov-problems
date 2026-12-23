# Curated by Paata Ivanisvili
"""Audit 1.  The normalisations (3.1)-(3.4), (3.9)-(3.11) for GENERIC g, straight from the definitions.

For n = 1..4 the variables are v_S (S subset of [n]).  F(g) = E g^4 - (E g)^4 - E|Tg|^4 is computed from the
point values of g and of the field h_j(x) = D_j Delta^{-1}(g - E g)(x) where Delta^{-1} is obtained by solving the
linear system Delta u = g - E g on the cube (not from formula (2.1)).  Then
   -phi'(0)/4 + 4 phi(0) = (1/4) sum_S |S| v_S dF/dv_S + 4 F
is compared, as a polynomial with rational coefficients, with S(g) of Section 3.5 (vectors z from Table 1).
"""
import os, itertools, time
from fractions import Fraction as Fr
from sympy import ring, QQ, Matrix, Rational, eye, zeros

import importlib.util, io, contextlib
spec = importlib.util.spec_from_file_location("cp", os.path.join(os.path.dirname(os.path.abspath(__file__)), "cert_poly.py"))
cp = importlib.util.module_from_spec(spec)
with contextlib.redirect_stdout(io.StringIO()):
    spec.loader.exec_module(cp)
G = cp.G


def yvec(A, B):
    """All vectors y_{beta,I}(A,B) as printed: Table 1, (V2), (V3).  Indices are tuples of integers."""
    a, b = len(A), len(B)
    inter, U = sorted(A & B), sorted(A ^ B)
    out = {}
    if a == 0 and b == 0:
        return out
    if a == 0 or b == 0:
        S = A | B
        s = len(S)
        out["0", ()] = (0, s)
        for i in S:
            out["1o", (i,)] = (s, 0, 0, 1)
        for i in S:
            for j in S:
                if i != j:
                    out["2oo", (i, j)] = (0, 0, 1)
        return out
    r, u = len(inter), len(U)
    ell = lambda i: b if i in A else a
    together = lambda *t: all(i in A for i in t) or all(i in B for i in t)   # used for elements of U only
    out["0", ()] = (a * b - r, 0)
    for i in inter:
        out["1e", (i,)] = (a * b - 1, r - 1, u)
        for j in inter:
            if i != j:
                out["2ee", (i, j)] = (1, a + b)
    for i in U:
        out["1o", (i,)] = (a * b, r, ell(i) - r, 0)
        for j in U:
            if i != j:
                out["2oo", (i, j)] = (ell(i), 0, 0) if together(i, j) else (0, 1, 0)
        for j in inter:
            out["2oe", (i, j)] = (1, ell(i))
            for k in inter:
                if j < k:
                    out["3oee", (i, j, k)] = (1,)
    for i in U:
        for j in U:
            if i < j:
                for k in inter:
                    out["3ooe", (i, j, k)] = (1, 0) if together(i, j) else (0, 1)
                for k in U:
                    if j < k and not together(i, j, k):
                        if together(j, k):
                            e = (1, 0, 0)
                        elif together(i, k):
                            e = (0, 1, 0)
                        else:
                            assert together(i, j)
                            e = (0, 0, 1)
                        out["3ooo", (i, j, k)] = e
    for i, j, k in itertools.combinations(inter, 3):
        out["3eee", (i, j, k)] = (1,)
    return out


def run(n):
    t0 = time.time()
    subsets = [frozenset(c) for k in range(n + 1) for c in itertools.combinations(range(1, n + 1), k)]
    ringobj = ring(["v" + "".join(map(str, sorted(S))) if S else "m" for S in subsets], QQ)
    R, v = ringobj[0], dict(zip(subsets, ringobj[1:]))
    pts = list(itertools.product((1, -1), repeat=n))
    idx = {x: i for i, x in enumerate(pts)}
    chi = lambda S, x: 1 if sum(1 for j in S if x[j - 1] == -1) % 2 == 0 else -1
    N = len(pts)
    flip = lambda x, j: tuple(-c if i == j else c for i, c in enumerate(x))
    # Delta as a matrix on point values; Delta + E is invertible, and (Delta+E)^{-1} = Delta^{-1} on mean zero
    M = zeros(N, N)
    for x in pts:
        for j in range(n):
            M[idx[x], idx[x]] += Rational(1, 2)
            M[idx[x], idx[flip(x, j)]] -= Rational(1, 2)
    Minv = (M + Matrix(N, N, lambda i, j: Rational(1, N))).inv()
    w = lambda S: max(1, len(S))
    g = [sum((v[S] * (w(S) * chi(S, x)) for S in subsets), R(0)) for x in pts]
    mean = sum(g, R(0)) * QQ(1, N)
    assert mean == v[frozenset()]
    toQ = lambda r: QQ(int(r.p), int(r.q))
    u = [sum(((g[k] - mean) * toQ(Minv[i, k]) for k in range(N)), R(0)) for i in range(N)]
    h = [[(u[idx[x]] - u[idx[flip(x, j)]]) * QQ(1, 2) for j in range(n)] for x in pts]
    # formula (2.1)
    for x in pts:
        for j in range(n):
            assert h[idx[x]][j] == sum((v[S] * chi(S, x) for S in subsets if j + 1 in S), R(0))
    Eg4 = sum((gx ** 4 for gx in g), R(0)) * QQ(1, N)
    Eh4 = sum((sum((c * c for c in hx), R(0)) ** 2 for hx in h), R(0)) * QQ(1, N)
    F = Eg4 - mean ** 4 - Eh4
    # (3.3): F = (1/3) sum' X vvvv   and   (3.4)
    def X(A, B, C, D):
        return 3 * w(A) * w(B) * w(C) * w(D) - len(A & B) * len(C & D) - len(A & C) * len(B & D) - len(A & D) * len(B & C)
    F2, P2 = R(0), R(0)
    if n <= 3:
        for A in subsets:
            for B in subsets:
                for C in subsets:
                    D = A ^ B ^ C
                    if A or B or C or D:
                        mon = v[A] * v[B] * v[C] * v[D]
                        s = len(A) + len(B) + len(C) + len(D)
                        F2 += mon * QQ(X(A, B, C, D), 3)
                        P2 += mon * (QQ(s, 4) + 4) * QQ(X(A, B, C, D), 3)
        assert F2 == F
    lhs = sum((v[S] * F.diff(v[S]) * len(S) for S in subsets), R(0)) * QQ(1, 4) + F * 4
    if n <= 3:
        assert P2 == lhs
    # S(g)
    z = {}
    for A in subsets:
        for B in subsets:
            U = A ^ B
            for (beta, I), y in yvec(A, B).items():
                key = (U, beta, I)
                cur = z.setdefault(key, [R(0)] * len(y))
                vv = v[A] * v[B]
                for k, c in enumerate(y):
                    if c:
                        cur[k] = cur[k] + vv * c
    S_ = R(0)
    for (U, beta, I), vec in z.items():
        for i, row in enumerate(G[beta]):
            for j, c in enumerate(row):
                if c:
                    S_ += vec[i] * vec[j] * QQ(c.numerator, c.denominator)
    assert S_ == lhs
    print("n=%d: F has %d monomials, identity (3.10) holds as a polynomial identity in %d variables (%.1fs), vectors z: %d"
          % (n, len(F), len(subsets), time.time() - t0, len(z)), flush=True)
    return R, v, F, S_


if __name__ == "__main__":
    for n in (1, 2, 3, 4):
        R, v, F, S_ = run(n)
        if n <= 2:
            print("   F =", F)

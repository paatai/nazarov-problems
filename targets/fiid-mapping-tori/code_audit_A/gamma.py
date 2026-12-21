"""Independent arithmetic for Gamma_rho = Z^n x|_rho Z (audit A).

Elements are pairs (v, m) with v a tuple of ints, m an int; (v, m)(w, m') = (v + rho^m w, m + m').
Written from the definitions in constructor_A.md section 1, without reusing code_A.
"""
from fractions import Fraction
from itertools import product
import random

import sympy


def cyclotomic_companion(m):
    """Companion matrix (rows) of the m-th cyclotomic polynomial: e_i -> e_{i+1}, e_last -> -sum c_i e_i."""
    x = sympy.symbols('x')
    coeffs = sympy.Poly(sympy.cyclotomic_poly(m, x), x).all_coeffs()[::-1]  # c_0 .. c_d (monic)
    d = len(coeffs) - 1
    C = [[0] * d for _ in range(d)]
    for i in range(d - 1):
        C[i + 1][i] = 1
    for i in range(d):
        C[i][d - 1] = -int(coeffs[i])
    return C


def block_diag(*blocks):
    n = sum(len(b) for b in blocks)
    M = [[0] * n for _ in range(n)]
    o = 0
    for b in blocks:
        d = len(b)
        for i in range(d):
            for j in range(d):
                M[o + i][o + j] = b[i][j]
        o += d
    return M


def matmul(A, B):
    n, k, p = len(A), len(B), len(B[0])
    return [[sum(A[i][t] * B[t][j] for t in range(k)) for j in range(p)] for i in range(n)]


def matvec(A, v):
    return tuple(sum(a * b for a, b in zip(row, v)) for row in A)


def identity(n):
    return [[int(i == j) for j in range(n)] for i in range(n)]


def det(A):
    return int(sympy.Matrix(A).det())


def order(A, cap=10000):
    n = len(A)
    I = identity(n)
    P = [row[:] for row in A]
    for k in range(1, cap + 1):
        if P == I:
            return k
        P = matmul(P, A)
    return None


def rank_Q(vectors):
    if not vectors:
        return 0
    return sympy.Matrix(vectors).rank()


def rank_F2(rows):
    rows = [[x % 2 for x in r] for r in rows]
    r = 0
    ncol = len(rows[0]) if rows else 0
    for c in range(ncol):
        piv = None
        for i in range(r, len(rows)):
            if rows[i][c]:
                piv = i
                break
        if piv is None:
            continue
        rows[r], rows[piv] = rows[piv], rows[r]
        for i in range(len(rows)):
            if i != r and rows[i][c]:
                rows[i] = [(x + y) % 2 for x, y in zip(rows[i], rows[r])]
        r += 1
    return r


class Gamma:
    def __init__(self, rho):
        self.rho = [list(r) for r in rho]
        self.n = len(rho)
        self.k = order(self.rho)
        assert self.k is not None, "rho must have finite order"
        self.pows = [identity(self.n)]
        for _ in range(self.k - 1):
            self.pows.append(matmul(self.rho, self.pows[-1]))

    def P(self, m):
        return self.pows[m % self.k]

    def act(self, m, v):
        return matvec(self.P(m), v)

    def mul(self, g, h):
        (v, m), (w, mm) = g, h
        rw = self.act(m, w)
        return (tuple(a + b for a, b in zip(v, rw)), m + mm)

    def inv(self, g):
        v, m = g
        rv = self.act(-m, v)
        return (tuple(-a for a in rv), -m)

    def e(self):
        return (tuple([0] * self.n), 0)

    def power(self, g, j):
        if j < 0:
            g, j = self.inv(g), -j
        r = self.e()
        for _ in range(j):
            r = self.mul(r, g)
        return r

    def word(self, letters):
        r = self.e()
        for g in letters:
            r = self.mul(r, g)
        return r

    def trans(self, v):
        return (tuple(v), 0)

    def t(self, m=1):
        return (tuple([0] * self.n), m)

    def unit(self, i):
        v = [0] * self.n
        v[i] = 1
        return tuple(v)


def word_length_ball(G, S, targets, max_radius):
    """Exact S-word lengths of the given elements by BFS in Gamma (returns dict target -> length or None)."""
    targets = set(targets)
    found = {}
    e = G.e()
    if e in targets:
        found[e] = 0
    seen = {e}
    frontier = [e]
    r = 0
    while frontier and r < max_radius and len(found) < len(targets):
        r += 1
        nxt = []
        for g in frontier:
            for s in S:
                h = G.mul(g, s)
                if h not in seen:
                    seen.add(h)
                    nxt.append(h)
                    if h in targets:
                        found[h] = r
        frontier = nxt
    return {x: found.get(x) for x in targets}, len(seen)


def random_unimodular(n, rng, steps=6):
    M = identity(n)
    for _ in range(steps):
        i, j = rng.sample(range(n), 2)
        c = rng.choice([-1, 1])
        E = identity(n)
        E[i][j] = c
        M = matmul(M, E)
    return M


def inverse_int(M):
    Mi = sympy.Matrix(M).inv()
    return [[int(x) for x in Mi.row(i)] for i in range(Mi.rows)]

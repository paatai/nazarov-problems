"""Exact integer helpers for Gamma_rho = Z^n x|_rho Z, (v,m)(w,m') = (v + rho^m w, m + m').

Elements are pairs (v, m) with v a tuple of Python ints. Everything is exact (no floating point).
"""
import random

CYCLO = {
    # coefficients of Phi_m, lowest degree first (x^0, x^1, ...)
    3: [1, 1, 1],
    5: [1, 1, 1, 1, 1],
    6: [1, -1, 1],
    7: [1, 1, 1, 1, 1, 1, 1],
    9: [1, 0, 0, 1, 0, 0, 1],
    10: [1, -1, 1, -1, 1],
    12: [1, 0, -1, 0, 1],
    14: [1, -1, 1, -1, 1, -1, 1],
    15: [1, -1, 0, 1, -1, 1, 0, -1, 1],
    18: [1, 0, 0, -1, 0, 0, 1],
    20: [1, 0, -1, 0, 1, 0, -1, 0, 1],
    24: [1, 0, 0, 0, -1, 0, 0, 0, 1],
}


def companion(coeffs):
    """Companion matrix of the monic polynomial with coefficients coeffs (lowest first, leading 1 last).
    C e_i = e_{i+1} (i < d) and C e_d = -sum c_i e_{i+1}; so e_1 is a cyclic vector."""
    d = len(coeffs) - 1
    assert coeffs[-1] == 1
    C = [[0] * d for _ in range(d)]
    for i in range(1, d):
        C[i][i - 1] = 1
    for i in range(d):
        C[i][d - 1] = -coeffs[i]
    return C


def polymul(p, q):
    r = [0] * (len(p) + len(q) - 1)
    for i, a in enumerate(p):
        for j, b in enumerate(q):
            r[i + j] += a * b
    return r


def block(*mats):
    n = sum(len(M) for M in mats)
    B = [[0] * n for _ in range(n)]
    o = 0
    for M in mats:
        d = len(M)
        for i in range(d):
            for j in range(d):
                B[o + i][o + j] = M[i][j]
        o += d
    return B


def examples():
    ex = {}
    ex['tricosm'] = [[0, -1], [1, -1]]
    ex['hexacosm'] = [[1, -1], [1, 0]]
    for m in (5, 10, 12, 7, 9, 14, 18):
        ex['Phi%d' % m] = companion(CYCLO[m])
    ex['Phi3+Phi6'] = block(companion(CYCLO[3]), companion(CYCLO[6]))
    ex['comp(Phi3*Phi6)'] = companion(polymul(CYCLO[3], CYCLO[6]))
    ex['Phi3+Phi12'] = block(companion(CYCLO[3]), companion(CYCLO[12]))
    ex['Phi3+Phi3'] = block(companion(CYCLO[3]), companion(CYCLO[3]))
    ex['Phi5+Phi3'] = block(companion(CYCLO[5]), companion(CYCLO[3]))
    ex['Phi20'] = companion(CYCLO[20])
    ex['Phi24'] = companion(CYCLO[24])
    ex['Phi15'] = companion(CYCLO[15])
    return ex


def mat_mul(A, B):
    n, m, p = len(A), len(B), len(B[0])
    return [[sum(A[i][l] * B[l][j] for l in range(m)) for j in range(p)] for i in range(n)]


def mat_vec(A, v):
    return tuple(sum(A[i][j] * v[j] for j in range(len(v))) for i in range(len(A)))


def ident(n):
    return [[int(i == j) for j in range(n)] for i in range(n)]


def mat_eq(A, B):
    return all(A[i][j] == B[i][j] for i in range(len(A)) for j in range(len(A[0])))


def mat_neg(A):
    return [[-x for x in row] for row in A]


def mat_add(A, B):
    return [[A[i][j] + B[i][j] for j in range(len(A[0]))] for i in range(len(A))]


def det(A):
    """Exact determinant (fraction-free Bareiss)."""
    n = len(A)
    M = [row[:] for row in A]
    sign = 1
    prev = 1
    for k in range(n - 1):
        if M[k][k] == 0:
            sw = next((i for i in range(k + 1, n) if M[i][k] != 0), None)
            if sw is None:
                return 0
            M[k], M[sw] = M[sw], M[k]
            sign = -sign
        for i in range(k + 1, n):
            for j in range(k + 1, n):
                M[i][j] = (M[i][j] * M[k][k] - M[i][k] * M[k][j]) // prev
        prev = M[k][k]
    return sign * M[n - 1][n - 1]


class Group:
    """Gamma_rho with rho of finite order k; stores rho^j for j mod k."""

    def __init__(self, rho):
        self.rho = rho
        self.n = len(rho)
        n = self.n
        P = [ident(n)]
        while True:
            Q = mat_mul(rho, P[-1])
            if mat_eq(Q, ident(n)):
                break
            P.append(Q)
            assert len(P) < 1000, 'rho does not have finite order'
        self.k = len(P)
        self.pows = P

    def rpow(self, j):
        return self.pows[j % self.k]

    def act(self, j, v):
        return mat_vec(self.rpow(j), v)

    def mul(self, g, h):
        (v, m), (w, mm) = g, h
        rw = self.act(m, w)
        return (tuple(a + b for a, b in zip(v, rw)), m + mm)

    def inv(self, g):
        v, m = g
        rv = self.act(-m, v)
        return (tuple(-x for x in rv), -m)

    def power(self, g, e):
        res = (tuple([0] * self.n), 0)
        base = g if e >= 0 else self.inv(g)
        for _ in range(abs(e)):
            res = self.mul(res, base)
        return res

    def one(self):
        return (tuple([0] * self.n), 0)

    def trans(self, v):
        return (tuple(v), 0)

    def t(self, m=1):
        return (tuple([0] * self.n), m)


def rand_vec(rng, n, lo=-3, hi=3, nonzero=True):
    while True:
        v = tuple(rng.randint(lo, hi) for _ in range(n))
        if not nonzero or any(v):
            return v


def indep2(u, v):
    """Q-linear independence of two integer vectors (some 2x2 minor non-zero)."""
    n = len(u)
    return any(u[i] * v[j] - u[j] * v[i] != 0 for i in range(n) for j in range(i + 1, n))

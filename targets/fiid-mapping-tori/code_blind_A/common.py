"""Exact arithmetic in Gamma_rho = Z^n x|_rho Z, with (v,m)(w,m') = (v + rho^m w, m + m').

Evidence code for blind reconstruction A (target fiid-mapping-tori). Pure integer arithmetic.
"""
import itertools
import sympy as sp


def cyclotomic_coeffs(d):
    """Coefficients c_0..c_{deg-1}, leading 1, of the d-th cyclotomic polynomial."""
    x = sp.Symbol('x')
    p = sp.Poly(sp.cyclotomic_poly(d, x), x)
    co = [int(c) for c in reversed(p.all_coeffs())]  # c_0, ..., c_deg
    assert co[-1] == 1
    return co[:-1]


def companion(coeffs):
    """Companion matrix with rho e_i = e_{i+1} (i < n), rho e_n = -sum c_i e_{i+1}; e_1 is a cyclic vector."""
    n = len(coeffs)
    M = [[0] * n for _ in range(n)]
    for i in range(n - 1):
        M[i + 1][i] = 1
    for i in range(n):
        M[i][n - 1] = -coeffs[i]
    return M


def comp_phi(d):
    return companion(cyclotomic_coeffs(d))


def block_sum(*mats):
    n = sum(len(m) for m in mats)
    M = [[0] * n for _ in range(n)]
    o = 0
    for m in mats:
        k = len(m)
        for i in range(k):
            for j in range(k):
                M[o + i][o + j] = m[i][j]
        o += k
    return M


def matmul(A, B):
    n, m, p = len(A), len(B), len(B[0])
    return [[sum(A[i][k] * B[k][j] for k in range(m)) for j in range(p)] for i in range(n)]


def matvec(A, v):
    return tuple(sum(A[i][k] * v[k] for k in range(len(v))) for i in range(len(A)))


def identity(n):
    return [[int(i == j) for j in range(n)] for i in range(n)]


def order(M, cap=1000):
    n = len(M)
    P = identity(n)
    for k in range(1, cap + 1):
        P = matmul(P, M)
        if P == identity(n):
            return k
    return None


class Group:
    """Gamma_rho for rho of finite order k."""

    def __init__(self, rho):
        self.rho = rho
        self.n = len(rho)
        self.k = order(rho)
        assert self.k is not None, "rho must have finite order"
        self.pw = [identity(self.n)]
        for _ in range(self.k - 1):
            self.pw.append(matmul(self.pw[-1], rho))

    def P(self, m):
        return self.pw[m % self.k]

    def mul(self, g, h):
        (v, m), (w, mm) = g, h
        rw = matvec(self.P(m), w)
        return (tuple(a + b for a, b in zip(v, rw)), m + mm)

    def inv(self, g):
        v, m = g
        rv = matvec(self.P(-m), v)
        return (tuple(-a for a in rv), -m)

    def one(self):
        return (tuple([0] * self.n), 0)

    def power(self, g, e):
        r = self.one()
        base = g if e >= 0 else self.inv(g)
        for _ in range(abs(e)):
            r = self.mul(r, base)
        return r

    def t(self, e=1):
        return (tuple([0] * self.n), e)

    def vec(self, v, m=0):
        return (tuple(v), m)


def unit(n, i):
    return tuple(int(j == i) for j in range(n))


def det(M):
    return int(sp.Matrix(M).det())


def rank_mod2(M):
    A = [[x % 2 for x in row] for row in M]
    n, m = len(A), len(A[0])
    r = 0
    for c in range(m):
        piv = None
        for i in range(r, n):
            if A[i][c]:
                piv = i
                break
        if piv is None:
            continue
        A[r], A[piv] = A[piv], A[r]
        for i in range(n):
            if i != r and A[i][c]:
                A[i] = [(a + b) % 2 for a, b in zip(A[i], A[r])]
        r += 1
    return r


def bfs_word_lengths(G, S, radius):
    """Exact word lengths |g|_S for all g with |g|_S <= radius (BFS in the Cayley graph)."""
    dist = {G.one(): 0}
    frontier = [G.one()]
    for r in range(1, radius + 1):
        nxt = []
        for g in frontier:
            for s in S:
                h = G.mul(g, s)
                if h not in dist:
                    dist[h] = r
                    nxt.append(h)
        frontier = nxt
    return dist


def word_length(G, S, target, cap=60):
    """Bidirectional BFS for |target|_S (exact, or None if > cap)."""
    if target == G.one():
        return 0
    fa = {G.one(): 0}
    fb = {target: 0}
    qa = [G.one()]
    qb = [target]
    Sinv = [G.inv(s) for s in S]
    da = db = 0
    while da + db < cap:
        if len(qa) <= len(qb):
            da += 1
            nq = []
            for g in qa:
                for s in S:
                    h = G.mul(g, s)
                    if h in fb:
                        return da + fb[h]
                    if h not in fa:
                        fa[h] = da
                        nq.append(h)
            qa = nq
        else:
            db += 1
            nq = []
            for g in qb:
                for s in Sinv:
                    h = G.mul(g, s)
                    if h in fa:
                        return db + fa[h]
                    if h not in fb:
                        fb[h] = db
                        nq.append(h)
            qb = nq
    return None

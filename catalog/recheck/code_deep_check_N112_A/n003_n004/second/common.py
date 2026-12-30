# Curated by Paata Ivanisvili
"""Second checker for N112, n = 3 and n = 4: common tools. Written from the text PROOF_n3_n4.md; only the meaning of the
arrays in the certificate files (basis, order, scaling) was looked up in the first program.
Exact rationals (python-flint fmpq); balls (arb, 160 bits) only for the ranges of polynomials with exact rational coefficients."""
from fractions import Fraction
from math import comb
from flint import fmpq, fmpq_mat, arb, arb_mat, ctx
ctx.prec = 160
O, I1 = fmpq(0), fmpq(1)


def rat(v, dig=12):
    """a rational number close to the float v (own choice: 12 significant digits)"""
    f = Fraction('%.*e' % (dig - 1, float(v)))
    return fmpq(f.numerator, f.denominator)


def dec(v):
    f = Fraction(repr(v))
    return fmpq(f.numerator, f.denominator)


# ------------------------------------------------------------------ exact linear algebra
def pivots(A):
    """pivots of A = L D L^T (no pivoting); A is a symmetric list of lists of fmpq"""
    n = len(A)
    A = [row[:] for row in A]
    for i in range(n):
        for j in range(n):
            assert A[i][j] == A[j][i]
    piv = []
    for k in range(n):
        p = A[k][k]
        piv.append(p)
        if p <= 0:
            return piv
        for i in range(k + 1, n):
            f = A[i][k] / p
            for j in range(k + 1, n):
                A[i][j] -= f * A[k][j]
    return piv


def is_pd(A):
    p = pivots(A)
    return len(p) == len(A) and p[-1] > 0


def inv_corner(A, i=0):
    """(A^{-1})_{ii} for a positive definite A"""
    n = len(A)
    B = fmpq_mat(n, n, [A[r][c] for r in range(n) for c in range(n)])
    e = fmpq_mat(n, 1, [I1 if r == i else O for r in range(n)])
    return B.solve(e)[i, 0]


def congr(E, M):
    """E^T M E"""
    m, k = len(E), len(E[0])
    ME = [[sum((M[i][l] * E[l][c] for l in range(m) if E[l][c] != 0), O) for c in range(k)] for i in range(m)]
    return [[sum((E[l][a] * ME[l][b] for l in range(m) if E[l][a] != 0), O) for b in range(k)] for a in range(k)]


def sqrt_up(q, k=2, d=10 ** 9):
    """a rational number r >= q^{1/k}, q > 0, checked exactly"""
    x = int(float(q) ** (1.0 / k) * d) + 1
    while fmpq(x, d) ** k < q:
        x += 1
    return fmpq(x, d)


def legendre(J, v):
    """P_0(v), ..., P_J(v) for rational v"""
    P = [I1, v]
    for j in range(1, J):
        P.append(((2 * j + 1) * v * P[j] - j * P[j - 1]) / (j + 1))
    return P


# ------------------------------------------------------------------ Laurent polynomials in two variables
class L2:
    """sum of c x^i y^j, i, j integers"""
    __slots__ = ('c',)

    def __init__(s, c=None):
        s.c = {k: v for k, v in (c or {}).items() if v != 0}

    def __add__(s, o):
        o = o if isinstance(o, L2) else L2({(0, 0): fmpq(o)})
        r = dict(s.c)
        for k, v in o.c.items():
            r[k] = r.get(k, O) + v
        return L2(r)
    __radd__ = __add__

    def __neg__(s):
        return L2({k: -v for k, v in s.c.items()})

    def __sub__(s, o):
        return s + (-o if isinstance(o, L2) else -fmpq(o))

    def __rsub__(s, o):
        return (-s) + o

    def __mul__(s, o):
        if not isinstance(o, L2):
            o = fmpq(o)
            return L2({k: v * o for k, v in s.c.items()})
        r = {}
        for (a, b), v in s.c.items():
            for (c, d), w in o.c.items():
                r[a + c, b + d] = r.get((a + c, b + d), O) + v * w
        return L2(r)
    __rmul__ = __mul__

    def d(s, var):
        r = {}
        for k, v in s.c.items():
            if k[var] != 0:
                q = list(k)
                q[var] -= 1
                r[tuple(q)] = r.get(tuple(q), O) + v * k[var]
        return L2(r)


def mono(i, j, c=1):
    return L2({(i, j): fmpq(c)})


def cheb_basis(D, var, a, b):
    """T_k(2(z-a)/b - 1), k <= D, z = first (var = 0) or second (var = 1) variable"""
    z = (mono(1, 0) if var == 0 else mono(0, 1)) * (2 / b) - (2 * a / b + 1)
    T = [mono(0, 0), z]
    while len(T) <= D:
        T.append(2 * (z * T[-1]) - T[-2])
    return T[:D + 1]


def cheb_sum(cs, T):
    r = L2()
    for c, t in zip(cs, T):
        r = r + t * c
    return r


# ------------------------------------------------------------------ the square: big = a + b t, small = a + b t s
class Sq:
    """polynomial f(big, small) (nonnegative exponents) as a polynomial in (t, s) in [0,1]^2, exact coefficients"""

    def __init__(s, f, a, b, big=0):
        ks = [(k if big == 0 else (k[1], k[0]), v) for k, v in f.c.items()]
        assert all(i >= 0 and j >= 0 for (i, j), v in ks), 'negative exponent'
        N = max([i + j for (i, j), v in ks] + [0])
        J = max([j for (i, j), v in ks] + [0])
        pa = [I1]
        pb = [I1]
        for _ in range(N + 1):
            pa.append(pa[-1] * a)
            pb.append(pb[-1] * b)
        P = [[O] * (J + 1) for _ in range(N + 1)]
        for (i, j), v in ks:
            for q in range(j + 1):
                w = v * comb(j, q) * pa[j - q]
                for p in range(i + 1):
                    P[p + q][q] += w * comb(i, p) * pa[i - p] * pb[p + q]
        s.nt, s.ns = N + 1, J + 1
        s.ex = P
        s.A = arb_mat(N + 1, J + 1, [arb(P[r][c]) for r in range(N + 1) for c in range(J + 1)])


def shift_matrix(n, c, h):
    """row p, column i: coefficient of u^p in (c + h u)^i"""
    pc = [arb(1)]
    ph = [arb(1)]
    for _ in range(n):
        pc.append(pc[-1] * c)
        ph.append(ph[-1] * h)
    return arb_mat(n, n, [comb(i, p) * pc[i - p] * ph[p] if i >= p else arb(0) for p in range(n) for i in range(n)])


class Cell:
    """cell [t0,t1] x [s0,s1] with dyadic ends (floats, exact)"""

    def __init__(s, t0, t1, s0, s1):
        s.q = (t0, t1, s0, s1)
        s.tc, s.th, s.sc, s.sh = (t0 + t1) / 2, (t1 - t0) / 2, (s0 + s1) / 2, (s1 - s0) / 2
        s.VT, s.VS = {}, {}

    def rng(s, P):
        """(lower bound, upper bound) of P on the cell as exact floats in arb, from the Taylor polynomial at the centre"""
        nt, ns = P.nt, P.ns
        if nt not in s.VT:
            s.VT[nt] = shift_matrix(nt, arb(s.tc), arb(s.th))
        if ns not in s.VS:
            s.VS[ns] = shift_matrix(ns, arb(s.sc), arb(s.sh)).transpose()
        C = s.VT[nt] * P.A * s.VS[ns]
        lo = hi = C[0, 0]
        for i in range(nt):
            for j in range(ns):
                if i or j:
                    c = C[i, j]
                    if i % 2 == 0 and j % 2 == 0:       # u^i v^j lies in [0,1]
                        lo += min_ball(c)
                        hi += max_ball(c)
                    else:
                        m = abs(c).upper()
                        lo -= m
                        hi += m
        return lo.lower(), hi.upper()

    def split(s):
        t0, t1, s0, s1 = s.q
        if (t1 - t0) >= (s1 - s0) * max(t1, 0.125):
            return [Cell(t0, s.tc, s0, s1), Cell(s.tc, t1, s0, s1)]
        return [Cell(t0, t1, s0, s.sc), Cell(t0, t1, s.sc, s1)]


def min_ball(c):
    l = c.lower()
    return l if l < 0 else arb(0)


def max_ball(c):
    u = c.upper()
    return u if u > 0 else arb(0)


def cover(test, maxcells=60000):
    """adaptive subdivision of the unit square; test(cell) -> bool. Returns the number of cells or None"""
    st, n = [Cell(0.0, 1.0, 0.0, 1.0)], 0
    k = 0
    while st:
        c = st.pop()
        k += 1
        if k > maxcells or c.th < 2.0 ** -14 or c.sh < 2.0 ** -14:
            return None
        if test(c):
            n += 1
        else:
            st += c.split()
    return n

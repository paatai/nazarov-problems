# Curated by Paata Ivanisvili
"""Exact check of part (c) over the Gaussian rationals (no rounding).

U = (I - H)(I + H)^{-1}, H skew-Hermitian with entries in Q(i), is unitary with entries in Q(i).
A complex matrix R + iJ is stored as the real matrix [[R, -J], [J, R]]; for a complex matrix with a
real characteristic polynomial p the real one has the characteristic polynomial p^2.
Claim tested:  x^{2nr} charpoly(S_n* S_n) = x^{2 N_1} charpoly(T_n(M_A) T_n(M_B)),
that is, the two matrices have the same nonzero eigenvalues with multiplicities.
"""
import random
from flint import fmpq, fmpq_mat

random.seed(13)


class C:
    """matrix over Q(i)"""

    def __init__(self, R, J):
        self.R, self.J = R, J

    def __mul__(s, o):
        return C(s.R * o.R - s.J * o.J, s.R * o.J + s.J * o.R)

    def __add__(s, o):
        return C(s.R + o.R, s.J + o.J)

    def __sub__(s, o):
        return C(s.R - o.R, s.J - o.J)

    def H(s):
        return C(s.R.transpose(), -1 * s.J.transpose())

    def real(s):
        a, b = s.R.nrows(), s.R.ncols()
        return fmpq_mat(2 * a, 2 * b, [
            (s.R[i, j] if j < b else -s.J[i, j - b]) if i < a else
            (s.J[i - a, j] if j < b else s.R[i - a, j - b])
            for i in range(2 * a) for j in range(2 * b)])


def from_real(M):
    a, b = M.nrows() // 2, M.ncols() // 2
    return C(fmpq_mat(a, b, [M[i, j] for i in range(a) for j in range(b)]),
             fmpq_mat(a, b, [M[i + a, j] for i in range(a) for j in range(b)]))


def eye(n):
    return C(fmpq_mat(n, n, [int(i == j) for i in range(n) for j in range(n)]), fmpq_mat(n, n))


def rnd(a, b):
    q = lambda: fmpq(random.randint(-4, 4), random.randint(1, 3))
    return C(fmpq_mat(a, b, [q() for _ in range(a * b)]), fmpq_mat(a, b, [q() for _ in range(a * b)]))


def unitary(n):
    G = rnd(n, n)
    S = G - G.H()
    U = (eye(n) - S) * from_real((eye(n) + S).real().inv())
    assert (U.H() * U).real() == eye(n).real()
    return U


def power(U, k):
    P = eye(U.R.nrows())
    V = U if k >= 0 else U.H()
    for _ in range(abs(k)):
        P = P * V
    return P


def blocks(f, n, r):
    R, J = fmpq_mat(n * r, n * r), fmpq_mat(n * r, n * r)
    for l in range(n):
        for k in range(n):
            c = f(l, k)
            for i in range(r):
                for j in range(r):
                    R[l * r + i, k * r + j] = c.R[i, j]
                    J[l * r + i, k * r + j] = c.J[i, j]
    return C(R, J)


def shifted(p, m):
    return [0] * m + [p[i] for i in range(p.degree() + 1)]


cases = 0
for r in (1, 2, 3):
    for (N1, N2) in ((2, 3), (3, 2), (3, 3)):
        for n in (1, 2, 3):
            U1, U2, A, B = unitary(N1), unitary(N2), rnd(N1, r), rnd(N2, r)
            K = B * A.H()
            Sn = C(fmpq_mat(N2, N1), fmpq_mat(N2, N1))
            for k in range(n):
                Sn = Sn + power(U2, -k - 1) * K * power(U1, k)
            TA = blocks(lambda l, k: A.H() * power(U1, l - k) * A, n, r)
            TB = blocks(lambda l, k: B.H() * power(U2, l - k) * B, n, r)
            left = shifted((Sn.H() * Sn).real().charpoly(), 2 * n * r)
            right = shifted((TA * TB).real().charpoly(), 2 * N1)
            assert left == right, (r, N1, N2, n)
            if n > 1:  # the conjugate (= transpose) of T_n(M_A) must fail
                bad = shifted((C(TA.R, -1 * TA.J) * TB).real().charpoly(), 2 * N1)
                assert bad != left
            cases += 1
print(f'exact identity of the characteristic polynomials: {cases} cases (r = 1, 2, 3; n = 1, 2, 3) OK;')
print('with the conjugate of T_n(M_A) it fails in every case with n > 1')

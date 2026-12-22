"""Own check of the second blind file (blind_reconstruction_B.md), written from the formulas in its text, not from its code.
(1) Lemma 1 for complex m, exact arithmetic;  (2) Lemma 4, (2.2), (3.3), (3.4), the formula for Y_n, exact;
(3) the entries of E + E^*, (4.2) and the expansion of log w^[N] for complex coefficients (floating point);
(4) Lemma 5: the difference between -8 int W log w^[N] and Q for long complex sequences;
(5) Lemma 6;  (6) Theorem B in nine complex examples (rates of growth of Q)."""
import random
from fractions import Fraction as Fr
import numpy as np

random.seed(5)
rng = np.random.default_rng(5)


class C:
    """complex numbers with rational parts"""
    def __init__(s, a, b=0):
        s.a, s.b = Fr(a), Fr(b)

    def __add__(s, o):
        o = o if isinstance(o, C) else C(o)
        return C(s.a + o.a, s.b + o.b)
    __radd__ = __add__

    def __neg__(s):
        return C(-s.a, -s.b)

    def __sub__(s, o):
        return s + (-(o if isinstance(o, C) else C(o)))

    def __rsub__(s, o):
        return C(o) - s

    def __mul__(s, o):
        o = o if isinstance(o, C) else C(o)
        return C(s.a * o.a - s.b * o.b, s.a * o.b + s.b * o.a)
    __rmul__ = __mul__

    def conj(s):
        return C(s.a, -s.b)

    def abs2(s):
        return s.a ** 2 + s.b ** 2


def R(d=9):
    return Fr(random.randint(-20, 20), random.randint(21, 20 + d) if d else 1)


def trace_poly(K, c1, c2, c3):
    """c1 tr K + c2 tr K^2 + c3 tr K^3 for a hermitian matrix with entries of class C"""
    n = len(K)
    w = 2
    t1 = sum((K[i][i].a for i in range(n)), Fr(0))
    t2 = sum((K[i][j].abs2() for i in range(n) for j in range(max(0, i - w), min(n, i + w + 1))), Fr(0))
    t3 = Fr(0)
    for i in range(n):
        for j in range(max(0, i - w), min(n, i + w + 1)):
            for h in range(max(0, i - w, j - w), min(n, i + w + 1, j + w + 1)):
                t3 += (K[i][j] * K[j][h] * K[h][i]).a
    return c1 * t1 + c2 * t2 + c3 * t3


def Q_without_logs(k, l, m, N):
    """(1.1) with 2 g(l) replaced by 2 g(l) + 4 log(1+l) = 4 l - 2 l^2 + (4/3) l^3; sum over all n (sequences vanish outside)"""
    s = Fr(0)
    for n in range(2, N - 2):
        X, Y, Z = k[n] - l[n] - l[n - 2], l[n] - l[n - 2], m[n + 1] - m[n]
        cc = -k[n] ** 3 / 3 - k[n] * (l[n] ** 2 + l[n - 2] ** 2) - Fr(4, 3) * l[n] ** 3 \
            - k[n] * (m[n].abs2() + m[n - 1].abs2()) - 2 * (m[n].conj() * m[n + 1]).a * l[n]
        s += X ** 2 + Y ** 2 + Z.abs2() + cc + 4 * l[n] - 2 * l[n] ** 2 + Fr(4, 3) * l[n] ** 3
    return s


bad = 0
for _ in range(12):
    N, lo, hi = 16, 5, 11
    k = [R() if lo <= i < hi else Fr(0) for i in range(N)]
    l = [R() if lo <= i < hi else Fr(0) for i in range(N)]
    conj_even = random.random() < 0.6          # mu_n = conj(m_n) for even n, m_n for odd n; or m real and mu = -m
    m = [C(R(), R() if conj_even else 0) if lo <= i < hi else C(0) for i in range(N)]
    K = [[C(0) for _ in range(N)] for _ in range(N)]
    K0 = [[C(0) for _ in range(N)] for _ in range(N)]
    for i in range(N):
        K[i][i] = C(k[i])
        if i + 1 < N:
            mu = (m[i].conj() if i % 2 == 0 else m[i]) if conj_even else -m[i]
            K[i][i + 1], K[i + 1][i] = mu, mu.conj()
        if i + 2 < N:
            K[i][i + 2] = K[i + 2][i] = C(1 + l[i])
            K0[i][i + 2] = K0[i + 2][i] = C(1)
    t = trace_poly(K, 2, 1, Fr(-1, 3)) - trace_poly(K0, 2, 1, Fr(-1, 3))
    bad += t != Q_without_logs(k, l, m, N)
print('(1) Lemma 1, 12 random matrices (complex m as on the circle, real m as on the line), exact, failures:', bad)

bad = [0] * 6
for _ in range(6):
    N, lo, hi = 22, 7, 13
    P = [R() / 2 if lo <= i < hi else Fr(0) for i in range(N)]
    q = [R() if lo <= i < hi else Fr(0) for i in range(N)]
    p = [1 + a for a in P]
    pp = lambda i: p[i] if 0 <= i < N else Fr(1)
    qq = lambda i: q[i] if 0 <= i < N else Fr(0)
    l = [pp(n + 1) * pp(n + 2) - 1 for n in range(N)]
    k = [2 - pp(n) ** 2 - pp(n + 1) ** 2 - qq(n) ** 2 for n in range(N)]
    m = [C((-1) ** n * pp(n + 1) * (qq(n) + qq(n + 1))) for n in range(N)]
    # traces of J^2, J^4, J^6 by exact powers of the finite section; the perturbation is far from the ends
    J = [[Fr(0)] * N for _ in range(N)]
    J0 = [[Fr(0)] * N for _ in range(N)]
    for i in range(N):
        J[i][i] = q[i]
        if i + 1 < N:
            J[i][i + 1] = J[i + 1][i] = p[i + 1]
            J0[i][i + 1] = J0[i + 1][i] = Fr(1)
    mul = lambda A, B: [[sum((A[i][h] * B[h][j] for h in range(max(0, i - 6), min(N, i + 7))), Fr(0)) for j in range(N)] for i in range(N)]
    tr = lambda A: sum((A[i][i] for i in range(N)), Fr(0))
    def phi_tr(A):
        A2 = mul(A, A)
        A4 = mul(A2, A2)
        return tr(mul(A4, A2)) / 6 - tr(A4) / 2 - tr(A2)
    lhs = phi_tr(J) - phi_tr(J0)
    bad[0] += lhs != Q_without_logs(k, l, m, N) / 2
    U = lambda n: (pp(n - 1) + 2 * pp(n) + pp(n + 1) - 4)
    PP = lambda n: pp(n) - 1
    for n in range(4, N - 4):
        d = ((p[n] - p[n + 1]) ** 2 + q[n] ** 2) / 4
        X, Y = k[n] - l[n] - l[n - 2], l[n] - l[n - 2]
        bad[1] += (l[n - 1] + l[n]) / 2 != -d + (Y - X) / 4
        Z = m[n + 1].a - m[n].a
        bad[2] += -(-1) ** n * Z != (q[n] + 2 * q[n + 1] + q[n + 2]) + PP(n + 1) * (q[n] + q[n + 1]) + PP(n + 2) * (q[n + 1] + q[n + 2])
        Rn = 2 * PP(n) * U(n) - 4 * PP(n) * (PP(n) + PP(n + 1)) + (PP(n) + PP(n + 1)) ** 2
        bad[3] += -(X + Y) != 2 * U(n) + q[n] ** 2 + Rn
        bad[4] += Y != (U(n + 1) - U(n)) - 2 * (PP(n + 1) - PP(n)) * (PP(n + 1) + PP(n)) + PP(n + 1) * U(n + 1) - PP(n) * U(n)
        b = (l[n] - l[n + 1]) / 2
        bad[5] += b != p[n + 2] * (p[n + 1] - p[n + 3]) / 2
print('(2) Lemma 4, (2.2), (3.3), (3.4), formula for Y_n, formula for b_n, exact, failures:', bad)


def cmv(alpha, one_sided):
    """L M with Theta_j on (e_j, e_{j+1}); one_sided: M starts with the 1 x 1 block 1 (alpha_{-1} = -1)"""
    n = len(alpha)
    r = np.sqrt(1 - np.abs(alpha) ** 2)
    L, M = np.zeros((n + 1, n + 1), complex), np.zeros((n + 1, n + 1), complex)
    for j in range(n):
        T = np.array([[np.conj(alpha[j]), r[j]], [r[j], -alpha[j]]])
        (L if j % 2 == 0 else M)[j:j + 2, j:j + 2] += T
    if one_sided:
        M[0, 0] = 1
    return L @ M


def Q_circle(a):
    """Q(alpha) of 4.1 for the two-sided sequence a, 0 outside"""
    z = np.zeros(4)
    a = np.concatenate([z, a, z])
    r = np.sqrt(1 - np.abs(a) ** 2)
    n = len(a)
    j = np.arange(1, n - 1)
    k = np.zeros(n)
    l = np.zeros(n)
    m = np.zeros(n, complex)
    k[1:] = -2 * (np.conj(a[1:]) * a[:-1]).real
    l[:-1] = r[:-1] * r[1:] - 1
    m[j] = r[j] * (a[j + 1] - a[j - 1])
    X, Y, Z = k[2:] - l[2:] - l[:-2], l[2:] - l[:-2], m[1:] - m[:-1]
    g = 2 * (l - l ** 2 / 2 + l ** 3 / 3 - np.log1p(l))
    c = -k[2:] ** 3 / 3 - k[2:] * (l[2:] ** 2 + l[:-2] ** 2) - k[2:] * (np.abs(m[2:]) ** 2 + np.abs(m[1:-1]) ** 2)
    c2 = -4 / 3 * l ** 3
    c3 = -2 * (np.conj(m[:-1]) * m[1:]).real * l[:-1]
    M_ = (X ** 2).sum() + (Y ** 2).sum() + (np.abs(Z) ** 2).sum()
    return M_ + c.sum() + c2.sum() + c3.sum() + 2 * g.sum(), M_


def rand_alpha(n, amp):
    return amp * np.sqrt(rng.uniform(size=n)) * np.exp(2j * np.pi * rng.uniform(size=n))


worst = [0, 0]
for _ in range(20):
    n = int(rng.integers(3, 12))
    a = rand_alpha(n, 0.95)
    pad = np.concatenate([np.zeros(8), a, np.zeros(9)])
    E = cmv(pad, False)
    r = np.sqrt(1 - np.abs(pad) ** 2)
    K = E + E.conj().T
    q = range(3, len(pad) - 3)
    for j in q:
        d = pad[j + 1] - pad[j - 1]
        worst[0] = max(worst[0], abs(K[j, j] + 2 * (np.conj(pad[j]) * pad[j - 1]).real), abs(K[j, j + 2] - r[j] * r[j + 1]),
                       abs(K[j, j + 1] - r[j] * (np.conj(d) if j % 2 == 0 else d)))
    E2 = E @ E
    t = np.trace(E + E2 - E2 @ E / 3)
    worst[1] = max(worst[1], abs(2 * t.real - 4 * np.log(r ** 2).sum() - Q_circle(a)[0]))
print('(3) entries of E + E^*, largest error %.1e;  (4.2) against (1.1), largest error %.1e' % tuple(worst))


def szego(a, z):
    """log w^[N] on the circle and Phi_N^*, by the Szego recursion"""
    P, S = np.ones_like(z), np.ones_like(z)
    lr = 0.0
    for al in a:
        P, S = z * P - np.conj(al) * S, S - al * z * P
        lr += np.log1p(-abs(al) ** 2)
    return lr - 2 * np.log(np.abs(S))


def W(th):
    return (1 - np.cos(th)) ** 2 * (1 + np.cos(th))


worst = 0
for _ in range(20):
    n = int(rng.integers(3, 14))
    a = rand_alpha(n, 0.6)
    G = 2 ** 15
    th = 2 * np.pi * (np.arange(G) + 0.5) / G
    I = -8 * (W(th) * szego(a, np.exp(1j * th))).mean()
    c_ = cmv(a, True)[:n, :n]
    c2 = c_ @ c_
    v = -4 * np.log(1 - np.abs(a) ** 2).sum() + 2 * np.trace(c_ + c2 - c2 @ c_ / 3).real
    worst = max(worst, abs(I - v))
print('    -8 int W log w^[N] against the traces of the truncated CMV matrix, complex coefficients, largest error %.1e' % worst)

print('(4) complex random coefficients of size n^-0.3 (first 4 fixed): -8 int W log w^[N] - Q(alpha^{N})')
base = rand_alpha(400, 0.8) * (np.arange(400) + 1.0) ** (-0.3)
for n in (25, 50, 100, 200, 400):
    G = 2 ** 15
    th = 2 * np.pi * (np.arange(G) + 0.5) / G
    I = -8 * (W(th) * szego(base[:n], np.exp(1j * th))).mean()
    b = base[:n].copy()
    b[:4] = 0
    print('    N = %3d: %9.5f   (Q = %9.5f)' % (n, I - Q_circle(b)[0], Q_circle(b)[0]))

worst, wu = 9, 0
for _ in range(60):
    n = int(rng.integers(4, 15))               # longer sequences have zeros too close to the circle for this quadrature
    a = rand_alpha(n, 0.5)
    G = 2 ** 16
    th = 2 * np.pi * (np.arange(G) + 0.5) / G
    z = np.exp(1j * th)
    full = szego(a, z)
    for N in range(n):
        lw = szego(a[:N], z)
        worst = min(worst, (W(th) * (lw - full)).mean() + 32 / 27)
        wu = max(wu, np.exp(full - lw).mean())
print('(5) Lemma 6: min of int W log w^[N] - int W log w + max W = %.3f (>= 0), max of int u_N = %.6f (<= 1)' % (worst, wu))

print('(6) Theorem B for complex sequences: Q(alpha^{N}) for N = 2^12, 2^14, 2^16, 2^18; predicted')
L = 2 ** 18
n = np.arange(L) + 3.0
lg = np.log(n)
s = (-1.0) ** np.arange(L)
ex = [('0.5 n^-0.20 e^{i log^2 n}', 0.5 * n ** -0.20 * np.exp(1j * lg ** 2), 'finite'),
      ('0.5 n^-0.15 e^{i log^2 n}', 0.5 * n ** -0.15 * np.exp(1j * lg ** 2), 'infinite (not in l^6)'),
      ('0.3 (-1)^n n^-0.30 e^{i log^2 n}', 0.3 * s * n ** -0.30 * np.exp(1j * lg ** 2), 'finite'),
      ('0.3 (-1)^n n^-0.20 e^{i log^2 n}', 0.3 * s * n ** -0.20 * np.exp(1j * lg ** 2), 'infinite ((S-1)alpha not in l^4)'),
      ('0.4 n^-0.2 e^{i log n} + 0.3i (-1)^n n^-0.3', 0.4 * n ** -0.2 * np.exp(1j * lg) + 0.3j * s * n ** -0.3, 'finite'),
      ('0.4 n^-0.25 e^{i n^0.7}', 0.4 * n ** -0.25 * np.exp(1j * n ** 0.7), 'finite'),
      ('0.4 n^-0.20 e^{i n^0.9}', 0.4 * n ** -0.20 * np.exp(1j * n ** 0.9), 'infinite (third condition only)'),
      ('0.3 (-1)^n n^-0.30 e^{i n^0.7}', 0.3 * s * n ** -0.30 * np.exp(1j * n ** 0.7), 'finite'),
      ('0.3 (-1)^n n^-0.30 e^{i n^0.9}', 0.3 * s * n ** -0.30 * np.exp(1j * n ** 0.9), 'infinite (third condition only)')]
for name, a, pred in ex:
    v = [Q_circle(a[:N])[0] for N in (2 ** 12, 2 ** 14, 2 ** 16, 2 ** 18)]
    print('    %-46s' % name, ' '.join('%9.5f' % x for x in v), '  ' + pred)

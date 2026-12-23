"""Own check of the two additions in blind_reconstruction_A.md (Theorem 3', Theorem 8.2), A = x^4.
(1) the trace densities against the full functional; (2) identity (7.1), exact; (3) identity (8.1), exact:
all coefficients of weight <= 6 of D_n - G_n + G_{n+1} - P_n vanish; (4) P_n >= c M_n; (5) three regimes."""
import random
from fractions import Fraction as Fr
import numpy as np
from jacobi_lib import *

T = 7                                       # truncation: polynomials in t modulo t^7


class Ser:
    """truncated power series in t with rational coefficients"""
    def __init__(s, c):
        s.c = (list(c) + [Fr(0)] * T)[:T]

    def __add__(s, o):
        o = o if isinstance(o, Ser) else Ser([Fr(o)])
        return Ser([a + b for a, b in zip(s.c, o.c)])
    __radd__ = __add__

    def __neg__(s):
        return Ser([-a for a in s.c])

    def __sub__(s, o):
        return s + (-o if isinstance(o, Ser) else -Fr(o))

    def __rsub__(s, o):
        return (-s) + o

    def __mul__(s, o):
        if not isinstance(o, Ser):
            return Ser([a * Fr(o) for a in s.c])
        r = [Fr(0)] * T
        for i, a in enumerate(s.c):
            if a:
                for j in range(T - i):
                    r[i + j] += a * o.c[j]
        return Ser(r)
    __rmul__ = __mul__

    def __pow__(s, n):
        r = Ser([Fr(1)])
        for _ in range(n):
            r = r * s
        return r


def log1(x):
    """log(1+x), x without constant term"""
    r, q = Ser([]), Ser([Fr(1)])
    for k in range(1, T):
        q = q * x
        r = r + q * Fr((-1) ** (k + 1), k)
    return r


def h(k, *z):
    """complete homogeneous symmetric polynomial"""
    if len(z) == 1:
        return z[0] ** k
    return sum((z[0] ** i * h(k - i, *z[1:]) for i in range(k + 1)), 0 * z[0])


def D(p, q, logp):
    """p = (p_n,p_{n+1},p_{n+2}), q = (q_{n-1},q_n,q_{n+1})"""
    u, v, w = (x * x for x in p)
    a, b, c = q
    J2 = 2 * u + a ** 2
    J4 = 2 * u ** 2 + 4 * u * v + 4 * u * h(2, a, b) + a ** 4
    J6 = 2 * u ** 3 + 6 * u ** 2 * v + 6 * u * v ** 2 + 6 * u * v * w + 3 * u ** 2 * h(2, a, a, b, b) + 6 * u * v * h(2, a, b, b, c) + 6 * u * h(4, a, b) + a ** 6
    return J6 * Fr(1, 6) - J4 * Fr(1, 2) - J2 - 4 * logp + Fr(5, 3)


def G(Y, W, Q, S):
    F = Fr
    return (4 * Y - 12 * W - F(1, 2) * Q ** 2 + F(4, 3) * Y ** 3 + F(1, 2) * Y * Q ** 2 - 4 * Y * W + Q * S
            + 3 * Y ** 4 + F(3, 2) * Y ** 2 * Q ** 2 - F(1, 8) * Q ** 4 + F(3, 2) * Q ** 2 * W - Y * Q * S + 12 * W ** 2 - S ** 2
            - F(8, 5) * Y ** 5 - F(3, 2) * Y ** 3 * Q ** 2 - F(11, 16) * Y * Q ** 4 - 16 * Y ** 3 * W - 4 * Y * Q ** 2 * W - 4 * Y ** 2 * Q * S
            + F(11, 8) * Q ** 3 * S - 16 * Y * W ** 2 - 3 * Y * S ** 2 - 2 * Q * W * S
            + 12 * Y ** 4 * W + 6 * Y ** 2 * Q ** 2 * W + Q ** 4 * W + 4 * Y ** 3 * Q * S + 5 * Y * Q ** 3 * S + 32 * W ** 3 + 14 * W * S ** 2)


def Pn(Y, W, V, Q, S, Z):
    F = Fr
    return (F(1, 16) * (4 * Y ** 2 + Q ** 2) ** 3 + 32 * (V + F(1, 4) * Q * S) ** 2 + 8 * (Z - Y * S) ** 2 + 80 * Y ** 2 * W ** 2
            + 16 * Y * Q * W * S + 12 * Q ** 2 * W ** 2 + 12 * Y ** 2 * S ** 2 + 5 * Q ** 2 * S ** 2)


if __name__ == '__main__':
    rng = np.random.default_rng(1)
    A = weight([(0, 4)])
    worst = 0
    for _ in range(20):
        n = 7
        p, q = 1 + 0.4 * rng.uniform(-1, 1, n), 0.8 * rng.uniform(-1, 1, n)
        pp, qq = np.concatenate([np.ones(5), p, np.ones(5)]), np.concatenate([np.zeros(5), q, np.zeros(5)])
        s = sum(float(D(pp[i:i + 3], qq[i - 1:i + 2], np.log(pp[i]))) for i in range(1, len(pp) - 2))
        worst = max(worst, abs(s - H_two_sided(A, p, q)))
    print('(1) sum of D_n against H_A, 20 random perturbations: largest difference', worst)

    random.seed(3)
    R = lambda: Fr(random.randint(-40, 40), random.randint(1, 15))
    bad = 0
    for _ in range(200):                    # (7.1) is an identity between polynomials after removing the logarithms
        u, v, w = R(), R(), R()
        dn = u ** 3 / 3 + u * u * v + u * v * v + u * v * w - u * u - 2 * u * v - 2 * u + Fr(5, 3)
        E2 = Fr(1, 2) * ((u ** 3 + v ** 3) / 3 + 3 * u * v * (u + v) - (u + v) ** 2 - 2 * u * v - 2 * (u + v) + Fr(10, 3))
        g = lambda a, b: a ** 3 / 6 - a * a / 2 - a - a * b * b / 2
        bad += dn != E2 - v * (w - u) ** 2 / 2 + g(u, v) - g(v, w)
    print('(2) identity (7.1), 200 random rational points, failures:', bad, '(logarithms: -2 log u = -log u - log v - log u + log v)')

    bad = 0
    lowest = []
    for _ in range(400):                    # degree <= 6 in 6 variables; random points, exact arithmetic
        y, qv, wv, s, vv, z = (R() for _ in range(6))
        Y, Q = Ser([0, y]), Ser([0, qv])
        W, S = Ser([0, 0, wv]), Ser([0, 0, s])
        V, Z = Ser([0, 0, 0, vv]), Ser([0, 0, 0, z])
        q0, q1, q2 = 2 * S - Q, Q, 4 * Z - 2 * S - Q
        y0, y1, y2 = 2 * W - Y, Y, 4 * V - 2 * W - Y
        x = [yy - Fr(1, 8) * qq ** 2 for yy, qq in ((y0, q0), (y1, q1), (y2, q2))]     # p - 1
        d = D([1 + a for a in x], (q0, q1, q2), log1(x[0]))
        r = d - G(Y, W, Q, S) + G(4 * V - 2 * W - Y, 2 * V - W, 4 * Z - 2 * S - Q, 2 * Z - S) - Pn(Y, W, V, Q, S, Z)
        bad += any(r.c)
    print('(3) identity (8.1): coefficients of weight 0,...,6 at 400 random rational points, failures:', bad)

    m = 10 ** 6
    x = rng.normal(size=(6, m)) * 10 ** rng.uniform(-3, 1, size=(6, m))
    Y, W, V, Q, S, Z = x
    M = V ** 2 + Z ** 2 + (Y ** 2 + Q ** 2) ** 3 + (Y ** 2 + Q ** 2) * (W ** 2 + S ** 2)
    P_ = ((4 * Y ** 2 + Q ** 2) ** 3 / 16 + 32 * (V + Q * S / 4) ** 2 + 8 * (Z - Y * S) ** 2 + 80 * Y ** 2 * W ** 2 + 16 * Y * Q * W * S
          + 12 * Q ** 2 * W ** 2 + 12 * Y ** 2 * S ** 2 + 5 * Q ** 2 * S ** 2)
    print('(4) min and max of P/M over 10^6 random points:', (P_ / M).min(), (P_ / M).max())

    print('(5) A = x^4, q_n = 0.4 (-1)^n n^-g, p_n = 1 - c q_n^2 (criterion: c = 1/8 and g > 1/6; c = 0 needs g > 1/4)')
    L = 160000
    n = np.arange(1, L + 1).astype(float)
    cut = (2500, 10000, 40000, 160000)
    for g in (0.2, 0.25, 0.3, 0.15):
        for c in (0.0, 0.125, 0.25):
            q = 0.4 * (-1.0) ** n * n ** (-g)
            p = 1 - c * q * q
            H = [H_two_sided(A, p[:k], q[:k]) for k in cut]
            print(f'    g={g:.2f} c={c:.3f}: ' + ' '.join(f'{v:.5f}' for v in H))

    print('(6) q_n = 0.9 (-1)^n n^-g, p_n = 1 - q_n^2/8: increments of H_A against the leading term, the sum of q_n^6/16')
    for g in (0.10, 0.13, 0.20):
        q = 0.9 * (-1.0) ** n * n ** (-g)
        H = [H_two_sided(A, (1 - q * q / 8)[:k], q[:k]) for k in cut]
        print(f'    g={g:.2f}: ' + ' '.join(f'{b - a:.5f}' for a, b in zip(H[:-1], H[1:])) + ' | '
              + ' '.join(f'{np.sum(q[a:b] ** 6) / 16:.5f}' for a, b in zip(cut[:-1], cut[1:])))

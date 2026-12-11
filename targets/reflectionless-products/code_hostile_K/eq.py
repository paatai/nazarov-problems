"""Hostile audit K, scratch numerics (evidence only). Independent of code_J/code_K.

Phi_1 via an own Euler-Maclaurin Hurwitz zeta; equilibria of periodic weighted configurations
by damped Newton on F_r = c_r E(q_r) (q_0 = 0 fixed).
"""
import numpy as np
from math import factorial

B2 = [1 / 6, -1 / 30, 1 / 42, -1 / 30, 5 / 66, -691 / 2730]


def hurwitz(s, a, N=24):
    a = np.asarray(a, dtype=float)
    out = np.zeros_like(a)
    for k in range(N):
        out += (a + k) ** (-s)
    x = a + N
    out += x ** (1 - s) / (s - 1) + 0.5 * x ** (-s)
    poch = s
    for j, b in enumerate(B2, start=1):
        out += b / factorial(2 * j) * poch * x ** (-s - 2 * j + 1)
        poch *= (s + 2 * j - 1) * (s + 2 * j)
    return out


def phi1(y, beta):
    y0 = np.mod(np.asarray(y, dtype=float), 1.0)
    z = (y0 == 0)
    y0s = np.where(z, 0.5, y0)
    v = hurwitz(beta, y0s) - hurwitz(beta, 1 - y0s)
    return np.where(z, 0.0, v)


def psi(y, beta):
    y0 = np.mod(np.asarray(y, dtype=float), 1.0)
    y0 = np.where(y0 == 0, 0.5, y0)
    return beta * (hurwitz(1 + beta, y0) + hurwitz(1 + beta, 1 - y0))


def field(q, c, beta):
    D = q[:, None] - q[None, :]
    F = phi1(D, beta)
    np.fill_diagonal(F, 0.0)
    return F @ c


def solve(c, beta, q0=None, tol=1e-13, maxit=200):
    c = np.asarray(c, float)
    n = len(c)
    if q0 is None:
        cum = np.cumsum(c) - c / 2
        q = (cum - cum[0]) / c.sum()
    else:
        q = q0.copy()
    for it in range(maxit):
        E = field(q, c, beta)
        F = c * E
        res = np.max(np.abs(E - np.dot(c, E) / c.sum()))
        if res < tol:
            break
        D = q[:, None] - q[None, :]
        P = psi(D, beta)
        np.fill_diagonal(P, 0.0)
        J = np.outer(c, c) * P
        J[np.diag_indices(n)] = -(c * (P @ c))
        dq = np.zeros(n)
        dq[1:] = np.linalg.solve(J[1:, 1:], -F[1:])
        t = 1.0
        while True:
            qn = q + t * dq
            gaps = np.diff(np.concatenate([qn, [qn[0] + 1]]))
            if np.all(gaps > 0):
                En = field(qn, c, beta)
                rn = np.max(np.abs(En - np.dot(c, En) / c.sum()))
                if rn < res or t < 1e-6:
                    break
            t /= 2
        q = qn
    E = field(q, c, beta)
    res = np.max(np.abs(E - np.dot(c, E) / c.sum()))
    return q, res


def ratios(q, c):
    c = np.asarray(c, float) / np.sum(c)
    gaps = np.diff(np.concatenate([q, [q[0] + 1]]))
    mu = (c + np.roll(c, -1)) / 2
    return gaps / mu

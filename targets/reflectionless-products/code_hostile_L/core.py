"""Hostile audit L: independent numerics (evidence only).

Own implementation (does not import code_J/qmin.py or code_L):
  Hurwitz zeta by Euler-Maclaurin (any real s != 1), Phi_1(y) = zeta(b,y) - zeta(b,1-y),
  psi(y) = b*(zeta(1+b,y) + zeta(1+b,1-y)), V' = -Phi_1 with V(y) = -(zeta(b-1,y)+zeta(b-1,1-y))/(1-b).
Configurations are stored by their GAPS (sum = 1) so that y and 1-y are both computed without cancellation.
Equilibria: damped Newton on the convex energy E_n (Hessian = weighted Laplacian), q_0 = 0 pinned.
"""
import numpy as np
from math import factorial

_B2 = [1 / 6, -1 / 30, 1 / 42, -1 / 30, 5 / 66, -691 / 2730, 7 / 6, -3617 / 510]


def hurwitz(s, a, N=24, J=7):
    a = np.asarray(a, float)
    out = np.zeros_like(a)
    for k in range(N):
        out = out + (a + k) ** (-s)
    x = a + N
    out = out + x ** (1 - s) / (s - 1) + 0.5 * x ** (-s)
    poch = s  # s(s+1)...(s+2j-2)
    for j in range(1, J + 1):
        out = out + _B2[j - 1] / factorial(2 * j) * poch * x ** (-s - 2 * j + 1)
        poch = poch * (s + 2 * j - 1) * (s + 2 * j)
    return out


def Phi1_pair(y, ybar, b):
    """Phi_1(y) for y in (0,1) given y and ybar = 1-y (both accurate)."""
    return hurwitz(b, y) - hurwitz(b, ybar)


def psi_pair(y, ybar, b):
    return b * (hurwitz(1 + b, y) + hurwitz(1 + b, ybar))


def V_pair(y, ybar, b):
    return -(hurwitz(b - 1, y) + hurwitz(b - 1, ybar)) / (1 - b)


def diff_matrices(gaps):
    """For gaps g_0..g_{n-1} (sum 1), positions q_s = sum_{k<s} g_k. Returns Y[s,t] = (q_s - q_t) mod 1 in (0,1)
    and Ybar = 1 - Y, both computed as sums of gaps (no cancellation); diagonal set to 0.5 (unused)."""
    n = len(gaps)
    cs = np.concatenate([[0.0], np.cumsum(gaps)])
    Y = np.full((n, n), 0.5)
    Yb = np.full((n, n), 0.5)
    for s in range(n):
        for t in range(n):
            if s == t:
                continue
            if s > t:
                d = cs[s] - cs[t]          # sum of gaps t..s-1
                db = cs[n] - cs[s] + cs[t]  # the rest
            else:
                db = cs[t] - cs[s]
                d = cs[n] - cs[t] + cs[s]
            Y[s, t], Yb[s, t] = d, db
    return Y, Yb


def diff_matrices_fast(gaps):
    n = len(gaps)
    cs = np.concatenate([[0.0], np.cumsum(gaps)])
    tot = cs[n]
    S = cs[:n][:, None]
    T = cs[:n][None, :]
    D = S - T
    Y = np.where(D > 0, D, tot + D)
    Yb = np.where(D > 0, tot - D, -D)
    np.fill_diagonal(Y, 0.5)
    np.fill_diagonal(Yb, 0.5)
    return Y, Yb


def fields(gaps, c, b):
    """E_q(q_s) = sum_t c_t Phi_1(q_s - q_t)."""
    Y, Yb = diff_matrices_fast(gaps)
    P = Phi1_pair(Y, Yb, b)
    np.fill_diagonal(P, 0.0)
    return P @ c


def energy(gaps, c, b):
    Y, Yb = diff_matrices_fast(gaps)
    Vm = V_pair(Y, Yb, b)
    np.fill_diagonal(Vm, 0.0)
    return 0.5 * c @ Vm @ c


def laplacian(gaps, c, b):
    Y, Yb = diff_matrices_fast(gaps)
    Ps = psi_pair(Y, Yb, b)
    np.fill_diagonal(Ps, 0.0)
    Wt = c[:, None] * c[None, :] * Ps
    return np.diag(Wt.sum(1)) - Wt, Ps


def equilibrium(c, b, gaps0=None, tol=1e-13, maxit=500):
    """Minimise E_n over gaps (sum 1). Variables: q_1..q_{n-1} with q_0 = 0."""
    c = np.asarray(c, float)
    n = len(c)
    if gaps0 is None:
        w = c / c.sum()
        gaps0 = 0.5 * (w + np.roll(w, -1))
    gaps = np.array(gaps0, float)
    gaps = gaps / gaps.sum()
    E0 = energy(gaps, c, b)
    for it in range(maxit):
        F = fields(gaps, c, b)
        g = -c * F  # dE/dq
        res = np.max(np.abs(F))
        if res < tol:
            break
        L, _ = laplacian(gaps, c, b)
        H = L[1:, 1:]
        dq = np.zeros(n)
        dq[1:] = np.linalg.solve(H, -g[1:])
        dgap = np.roll(dq, -1) - dq
        dgap[-1] = -dq[-1]  # q_n = q_0 + 1 fixed
        lam = 1.0
        gn0 = np.linalg.norm(g[1:])
        while True:
            new = gaps + lam * dgap
            if np.all(new > 0):
                En = energy(new, c, b)
                gn = np.linalg.norm((-c * fields(new / new.sum(), c, b))[1:])
                if En <= E0 + 1e-4 * lam * (g[1:] @ dq[1:]) or gn < (1 - 1e-4 * lam) * gn0 or lam < 1e-12:
                    break
            lam *= 0.5
        gaps = new / new.sum()
        E0 = energy(gaps, c, b)
    F = fields(gaps, c, b)
    return gaps, np.max(np.abs(F)), it


def eta(gaps, c, b, r=0):
    """Harmonic function of Section 6 for the pair (r, r+1), returned in cyclic order starting at r+1:
    [eta_{r+1}=1, eta_{r+2}, ..., eta_{r+n-1}, eta_{r+n}=0]."""
    n = len(c)
    g = np.roll(gaps, -r)
    cc = np.roll(c, -r)
    L, _ = laplacian(g, cc, b)
    idx = np.arange(2, n)
    A = L[np.ix_(idx, idx)]
    rhs = -L[idx, 1]
    e = np.zeros(n)
    e[1] = 1.0
    e[idx] = np.linalg.solve(A, rhs)
    return np.concatenate([e[1:], [0.0]])


kappa = lambda b: (1 - b) ** (1 / b)

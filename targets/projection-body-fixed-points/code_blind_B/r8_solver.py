"""Discretisation of (E): psi(1-s) = U(s) W(s) on [0,1], without sign condition.

psi is represented by its values at the N+1 Chebyshev-Lobatto points t_j = (1 - cos(j pi/N))/2 (a polynomial of degree N).
W(t_i) = sum_q wW_q psi(t_i xW_q), U(t_i) = sum_q wU_q psi(t_i xU_q) with Gauss-Jacobi rules for the weights
x^{-1/2}(1-x)^{1/2} and x^{1/2}(1-x)^{-1/2} (normalised to mass 1), and psi(t_i x_q) by barycentric interpolation.
For a polynomial of degree <= N and nq >= N/2 + 1 nodes the quadrature is exact, so the discrete equations are exactly the
collocation equations p(1 - t_i) = W[p](t_i) U[p](t_i), i = 0..N, for p of degree N.
Since t_{N-i} = 1 - t_i, the left side is a permutation of the unknowns.
"""
import numpy as np
from numpy.polynomial import chebyshev as C
from revzon import gj01


def lobatto01(N):
    j = np.arange(N + 1)
    t = (1 - np.cos(j * np.pi / N)) / 2
    t = (t + (1 - t[::-1])) / 2  # exact symmetry t_{N-j} = 1 - t_j in floating point
    w = (-1.0) ** j
    w[0] *= 0.5
    w[-1] *= 0.5
    return t, w


def bary_matrix(t, w, y):
    """Matrix L with (L @ values)(y_k) = interpolant at y_k."""
    y = np.asarray(y, float).ravel()
    D = y[:, None] - t[None, :]
    exact = np.abs(D) < 1e-15
    D[exact] = 1.0
    A = w[None, :] / D
    A = A / A.sum(axis=1, keepdims=True)
    rows = np.where(exact.any(axis=1))[0]
    for r in rows:
        A[r, :] = 0.0
        A[r, np.where(exact[r])[0][0]] = 1.0
    return A


class Ops:
    def __init__(self, N, nq=None):
        self.N = N
        nq = nq or (N // 2 + 8)
        self.t, self.w = lobatto01(N)
        xW, wW = gj01(nq, -0.5, 0.5)
        xU, wU = gj01(nq, 0.5, -0.5)
        t = self.t
        LW = bary_matrix(self.t, self.w, np.outer(t, xW)).reshape(N + 1, nq, N + 1)
        LU = bary_matrix(self.t, self.w, np.outer(t, xU)).reshape(N + 1, nq, N + 1)
        self.Wm = np.einsum('q,iqj->ij', wW, LW)
        self.Um = np.einsum('q,iqj->ij', wU, LU)
        # Clenshaw-Curtis-like weights for a discrete L2 norm (trapezoid in angle)
        th = np.arange(N + 1) * np.pi / N
        self.l2w = np.sin(th) * (np.pi / N) / 2
        self.l2w[[0, -1]] = 1e-3 / N

    def F(self, p):
        return p[::-1] - (self.Wm @ p) * (self.Um @ p)

    def J(self, p):
        Wp = self.Wm @ p
        Up = self.Um @ p
        Jm = -(Up[:, None] * self.Wm + Wp[:, None] * self.Um)
        Jm[np.arange(self.N + 1), self.N - np.arange(self.N + 1)] += 1.0
        return Jm

    def norm(self, v):
        return np.sqrt(np.sum(self.l2w * v * v))

    def interp(self, p, y):
        return bary_matrix(self.t, self.w, y) @ p

    def cheb(self, p):
        return C.chebfit(2 * self.t - 1, p, self.N)


def newton(ops, p0, known=(), maxit=200, tol=1e-12, shift=1.0, power=2.0, verbose=False):
    """Damped Newton with deflation of the solutions in `known` (Farrell-Birkisson-Funke)."""
    p = p0.copy()
    for it in range(maxit):
        Fp = ops.F(p)
        res = np.max(np.abs(Fp))
        scale = max(1.0, np.max(np.abs(p)) ** 2)
        if not np.all(np.isfinite(p)) or np.max(np.abs(p)) > 1e8:
            return p, False, it
        if res < tol * scale:
            return p, True, it
        Jp = ops.J(p)
        try:
            dF = np.linalg.solve(Jp, -Fp)
        except np.linalg.LinAlgError:
            dF = np.linalg.lstsq(Jp, -Fp, rcond=None)[0]
        # deflation factor
        gradlogM_dot = 0.0
        for q in known:
            d = p - q
            nd2 = np.sum(ops.l2w * d * d)
            m = nd2 ** (-power / 2) + shift
            dm = -power * nd2 ** (-power / 2 - 1) * (ops.l2w * d)  # gradient of nd2^{-p/2}
            gradlogM_dot += (dm @ dF) / m
        denom = 1.0 - gradlogM_dot
        step = dF / denom if abs(denom) > 1e-12 else dF
        # backtracking on the undeflated residual (accept if it decreases or after a few halvings)
        lam = 1.0
        for _ in range(30):
            pn = p + lam * step
            if np.all(np.isfinite(pn)) and np.max(np.abs(ops.F(pn))) < (1 - 1e-4 * lam) * res:
                break
            lam *= 0.5
        else:
            pn = p + lam * step
        p = pn
        if verbose:
            print(it, res, lam)
    return p, False, maxit


def diagnostics(ops, p, nfine=4001, nq=400):
    """Residual of (E) and (E') on a fine grid, sign structure, endpoint values, Chebyshev tail."""
    s = np.linspace(0, 1, nfine)
    xW, wW = gj01(nq, -0.5, 0.5)
    xU, wU = gj01(nq, 0.5, -0.5)
    c = ops.cheb(p)
    f = lambda y: C.chebval(2 * np.asarray(y) - 1, c)
    W = (f(np.outer(s, xW)) * wW).sum(1)
    U = (f(np.outer(s, xU)) * wU).sum(1)
    resE = np.max(np.abs(f(1 - s) - U * W))
    ci = C.chebint(c) / 2  # antiderivative in t (d xi = 2 dt)
    Ffun = lambda y: C.chebval(2 * np.asarray(y) - 1, ci)
    resEp = np.max(np.abs(s * W ** 2 - (Ffun(1.0) - Ffun(1 - s))))
    vals = f(s)
    sc = np.where(np.diff(np.sign(vals)) != 0)[0]
    roots = []
    for k in sc:
        a, b = s[k], s[k + 1]
        for _ in range(60):
            m = (a + b) / 2
            if np.sign(f(m)) == np.sign(f(a)):
                a = m
            else:
                b = m
        roots.append((a + b) / 2)
    tail = np.max(np.abs(c[-max(3, len(c) // 10):]))
    return dict(resE=resE, resEp=resEp, psi0=f(0.0), psi1=f(1.0), min=vals.min(), max=vals.max(),
                roots=roots, tail=tail, cheb=c, f=f)

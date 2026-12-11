"""Finite window equilibria (Section 5 of constructor_N.md).

Particles with weights c_1..c_N in [0,1], pair potential V(z) = -|z|^{1-b}/(1-b), exterior field W of an exterior
measure (Lebesgue densities dL on (-inf,0), dR on (1,inf), plus exterior atoms), uniform force c.
Equilibrium: F_i = sum_{l != i} c_l k(q_i - q_l) + W(q_i) = c, k(t) = sign(t)|t|^{-b}.
The energy is strictly convex on the ordered cone, so Newton with an ordered line search converges.
"""
import numpy as np


class Exterior:
    def __init__(self, b, dL=1.0, dR=1.0, atoms=()):
        self.b, self.dL, self.dR, self.atoms = b, dL, dR, list(atoms)

    def W(self, t):
        b = self.b
        w = self.dL * (1 - t ** (1 - b)) / (1 - b) + self.dR * ((1 - t) ** (1 - b) - 1) / (1 - b)
        for (e, tau) in self.atoms:
            d = t - tau
            w = w + e * np.sign(d) * np.abs(d) ** (-b)
        return w

    def dW(self, t):
        b = self.b
        w = -self.dL * t ** (-b) - self.dR * (1 - t) ** (-b)
        for (e, tau) in self.atoms:
            w = w - e * b * np.abs(t - tau) ** (-1 - b)
        return w

    def intW(self, s):
        b = self.b
        v = self.dL * (s - s ** (2 - b) / (2 - b)) / (1 - b)
        v = v + self.dR * ((1 - (1 - s) ** (2 - b)) / (2 - b) - s) / (1 - b)
        for (e, tau) in self.atoms:
            V = lambda z: -np.abs(z) ** (1 - b) / (1 - b)
            v = v - e * (V(s - tau) - V(-tau))
        return v


def energy(q, c, ext, cf):
    b = ext.b
    D = np.abs(q[:, None] - q[None, :])
    np.fill_diagonal(D, 1.0)
    P = -(D ** (1 - b)) / (1 - b)
    np.fill_diagonal(P, 0.0)
    return 0.5 * c @ P @ c + np.sum(c * (cf * q - ext.intW(q)))


def forces(q, c, ext):
    b = ext.b
    d = q[:, None] - q[None, :]
    A = np.abs(d)
    np.fill_diagonal(A, 1.0)
    K = np.sign(d) * A ** (-b)
    np.fill_diagonal(K, 0.0)
    return K @ c + ext.W(q)


def solve(c, ext, cf=0.0, q0=None, tol=1e-11, maxit=200):
    c = np.asarray(c, float)
    N = len(c)
    b = ext.b
    if q0 is None:
        C = np.cumsum(c)
        q = (C - c / 2) / C[-1]
        q = 0.02 + 0.96 * q
    else:
        q = q0.copy()
    E = energy(q, c, ext, cf)
    for it in range(maxit):
        F = forces(q, c, ext)
        G = -c * (F - cf)
        if np.max(np.abs(F - cf)) < tol:
            break
        d = q[:, None] - q[None, :]
        A = np.abs(d)
        np.fill_diagonal(A, 1.0)
        S = b * A ** (-1 - b)
        np.fill_diagonal(S, 0.0)
        H = -(c[:, None] * c[None, :]) * S
        np.fill_diagonal(H, c * (S @ c - ext.dW(q)))
        step = -np.linalg.solve(H, G)
        t = 1.0
        while True:
            qn = q + t * step
            if np.all(np.diff(qn) > 0) and qn[0] > 0 and qn[-1] < 1:
                En = energy(qn, c, ext, cf)
                if En <= E + 1e-4 * t * (G @ step):
                    break
            t *= 0.5
            if t < 1e-14:
                raise RuntimeError("line search failed")
        q, E = qn, En
    F = forces(q, c, ext)
    return q, np.max(np.abs(F - cf)), it


def local_density(q, c, i, ell):
    lo, hi = q[i] - ell, q[i + 1] + ell
    lo, hi = max(lo, 0.0), min(hi, 1.0)
    m = c[(q >= lo) & (q <= hi)].sum()
    return m / (hi - lo)

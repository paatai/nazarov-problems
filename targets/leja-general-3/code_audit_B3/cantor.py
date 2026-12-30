# Curated by Paata Ivanisvili
# Finite models of Cantor sets: L = Dirichlet-to-Neumann operator w.r.t. equilibrium measure, the kernels j of -L and J of -L^{1+s}.
# Independent of the constructor's programs.  Each piece of the generation m is replaced by one conductor of logarithmic capacity cap.
import numpy as np


def points_line(a, m):
    """centres of the 2^m intervals of the Cantor set in [0,1] with the ratio a; addresses (digits)"""
    x = np.array([0.5]); L = 1.0; ad = np.zeros((1, 0), dtype=int)
    for k in range(m):
        # interval of length L around x -> two of length aL at the ends
        x = np.concatenate([x - L * (1 - a) / 2, x + L * (1 - a) / 2])
        ad = np.vstack([np.hstack([ad, np.zeros((len(ad), 1), int)]), np.hstack([ad, np.ones((len(ad), 1), int)])])
        L *= a
    return x.astype(complex), ad, L / 4           # capacity of an interval of length L


def points_four(a, m, cap=None):
    """four-corner set in [0,1]^2, ratio a"""
    x = np.array([0.5 + 0.5j]); L = 1.0; ad = np.zeros((1, 0), dtype=int)
    for k in range(m):
        d = L * (1 - a) / 2
        x = np.concatenate([x + d * c for c in (-1 - 1j, 1 - 1j, -1 + 1j, 1 + 1j)])
        ad = np.vstack([np.hstack([ad, np.full((len(ad), 1), q)]) for q in range(4)])
        L *= a
    return x, ad, (0.59 * L if cap is None else cap)   # capacity of a square of side L: 0.59 L


class Model:
    def __init__(self, x, ad, cap):
        n = len(x)
        self.x, self.ad, self.n, self.cap = x, ad, n, cap
        D = np.abs(x[:, None] - x[None, :])
        np.fill_diagonal(D, cap)
        self.F = np.log(D)                                    # F[z, X] = f_X(z)
        B = np.linalg.inv(self.F)
        b = B.sum(axis=1)
        self.mu = b / b.sum()
        assert np.all(self.mu > 0)
        Q = B - np.outer(b, b) / b.sum()                      # f -> charges q, sum q = 0
        Q = (Q + Q.T) / 2
        sq = np.sqrt(self.mu)
        self.sq = sq
        self.S = -2 * np.pi * Q / np.outer(sq, sq)            # symmetric form of L
        w, V = np.linalg.eigh(self.S)
        w[np.argmin(np.abs(w))] = 0.0
        self.w, self.V = np.maximum(w, 0), V
        self.j = 2 * np.pi * Q / np.outer(self.mu, self.mu)
        # rho = mu of the smallest cluster that contains both points
        m = ad.shape[1]
        self.rho = np.ones((n, n))
        lab = np.zeros(n, dtype=int)
        for k in range(1, m + 1):
            lab = lab * 4 + ad[:, k - 1]
            u, inv = np.unique(lab, return_inverse=True)
            mass = np.bincount(inv, weights=self.mu)
            same = inv[:, None] == inv[None, :]
            self.rho = np.where(same, mass[inv][:, None] * np.ones((1, n)), self.rho)

    def power(self, p):
        """symmetric matrix of L^p"""
        lam = np.where(self.w > 0, self.w, 1.0) ** p * (self.w > 0)
        return (self.V * lam) @ self.V.T

    def J(self, s):
        """jump kernel of -L^{1+s} with respect to mu"""
        return -self.power(1 + s) / np.outer(self.sq, self.sq)

    def generator(self, s):
        """matrix of -L^{1+s} acting on functions"""
        return -self.power(1 + s) * self.sq[None, :] / self.sq[:, None]


def offdiag(n):
    return ~np.eye(n, dtype=bool)

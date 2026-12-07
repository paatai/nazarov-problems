"""Gap-level mixture LP (constructor B).

Boundary gap J = (alpha, b) of a probability mu on K = (alpha, beta).  A derivation in class (Mix) writes
mu = sum_j w_j rho_j + leftover, rho_j log-concave probabilities, and uses (LC) for each rho_j:
rho_j(B') <= 1 - rho_j([b,beta))^delta for every B' in the suffix class at b.  Best bound on mu(B'):
1 - Phi, Phi = G(b) + max sum_j w_j (R_j^delta - R_j), subject to sum_j w_j rho_j <= mu (cellwise here).
Target (K_kappa) at the gap: Phi >= phi_kappa(G(b)).

Discretization: cells; the constraint is imposed cellwise (a relaxation of pointwise domination),
dictionary = exponential pieces exp(a x) on cell-aligned intervals, optionally with one kink.
Numerics are evidence only.
"""
import numpy as np
from scipy.optimize import linprog
from scipy import integrate


def phi_kappa(u, kappa, delta):
    if kappa == 0:
        return u ** delta
    return (delta * u ** kappa + 1 - delta) ** (1.0 / kappa)


def cell_masses_density(p, edges, n_sub=64):
    """masses of an (unnormalized) density p on cells, Gauss-Legendre per cell"""
    xg, wg = np.polynomial.legendre.leggauss(n_sub)
    a = edges[:-1][:, None]
    b = edges[1:][:, None]
    x = (a + b) / 2 + (b - a) / 2 * xg[None, :]
    return ((b - a)[:, 0] / 2) * (p(x) * wg[None, :]).sum(axis=1)


def _seg(edges, i, j, a, x0, c=0.0):
    """cell masses of exp(a (x - x0) - c) on cells i..j-1"""
    lo = edges[i:j]
    hi = edges[i + 1:j + 1]
    if abs(a) < 1e-12:
        return np.exp(-c) * (hi - lo)
    return (np.exp(a * (hi - x0) - c) - np.exp(a * (lo - x0) - c)) / a


def exp_piece_masses(edges, i, j, a, x0=None):
    """full vector of cell masses of exp(a (x - x0)) on [edges[i], edges[j]] (cells i..j-1)"""
    m = np.zeros(len(edges) - 1)
    if x0 is None:
        x0 = edges[j] if a > 0 else edges[i]
    m[i:j] = _seg(edges, i, j, a, x0)
    return m


def kink_piece_masses(edges, i, k, j, a1, a2):
    """log-density with slope a1 on [e_i, e_k], slope a2 <= a1 on [e_k, e_j], continuous at e_k.
    Normalized so that the maximum of the log-density on the support is 0 (avoids overflow)."""
    xk = edges[k]
    # log-density psi(x) = a1 (x - xk) on left, a2 (x - xk) on right; its max on [e_i, e_j]
    cands = [0.0, a1 * (edges[i] - xk), a2 * (edges[j] - xk)]
    c = max(cands)
    m = np.zeros(len(edges) - 1)
    if k > i:
        m[i:k] = _seg(edges, i, k, a1, xk, c)
    if j > k:
        m[k:j] = _seg(edges, k, j, a2, xk, c)
    return m


class GapLP:
    def __init__(self, edges, mu_cells, kb, delta):
        self.edges = np.asarray(edges, float)
        self.mu = np.asarray(mu_cells, float)
        self.mu = self.mu / self.mu.sum()
        self.kb = kb  # cells kb.. lie in [b, beta)
        self.delta = delta
        self.G = self.mu[kb:].sum()
        self.cols = []
        self.vals = []

    def add(self, masses, params=None):
        M = masses.sum()
        if M <= 0 or not np.all(np.isfinite(masses)):
            return
        r = masses / M
        R = r[self.kb:].sum()
        val = R ** self.delta - R
        if val <= 1e-15:
            return
        self.cols.append(r)
        self.vals.append(val)
        if not hasattr(self, 'params'):
            self.params = []
        self.params.append(params)

    def solve(self):
        A = np.array(self.cols).T  # cells x pieces
        c = -np.array(self.vals)
        res = linprog(c, A_ub=A, b_ub=self.mu, bounds=(0, None), method="highs")
        assert res.status == 0, res.message
        self.w = res.x
        self.y = -res.ineqlin.marginals  # dual prices >= 0
        return self.G - res.fun

    def reduced_cost(self, masses):
        M = masses.sum()
        r = masses / M
        R = r[self.kb:].sum()
        return R ** self.delta - R - r @ self.y

"""Shared helpers for the hostile audit B of constructor_B.md (factory-moments, N186).

A factory is encoded by its stopping pieces q[m][b] = list of coefficients c_{m,k}, so that
P_p(N = m, Y = b) = sum_k c_{m,k} p^k (1-p)^(m-k).  The target f is given separately in closed form,
and the identity f = sum_m q_m^1 is checked numerically.
"""
import numpy as np
from scipy.special import expit, gammaln


def logistic_point(x0, v):
    """x_v = e^{theta0+v}/(1+e^{theta0+v}), theta0 = log(x0/(1-x0))."""
    th0 = np.log(x0) - np.log1p(-x0)
    return expit(th0 + np.asarray(v, dtype=float))


def piece_value(coeffs, m, x):
    """sum_k c_k x^k (1-x)^(m-k); exact at x = 0 and x = 1 (0**0 = 1), underflow to 0 is harmless."""
    x = np.asarray(x, dtype=float)
    out = np.zeros_like(x)
    y = 1.0 - x
    for k, c in enumerate(coeffs):
        if c == 0.0:
            continue
        out = out + c * np.power(x, k) * np.power(y, m - k)
    return out


class Factory:
    def __init__(self, name, f, pieces, tail=None, mean_N=None):
        """pieces: dict m -> (coeffs0, coeffs1) for the m that occur (m >= 0), possibly truncated at m_max.
        tail(x, n): exact P_x(N > n) if available, else computed from the pieces (requires termination).
        mean_N(x): exact E_x N if available."""
        self.name = name
        self.f = f
        self.pieces = pieces
        self._tail = tail
        self._mean = mean_N

    def q(self, m, b, x):
        if m not in self.pieces:
            return np.zeros_like(np.asarray(x, dtype=float))
        return piece_value(self.pieces[m][b], m, x)

    def Psi(self, n, b, x):
        """P_x(N <= n, Y = b)."""
        x = np.asarray(x, dtype=float)
        s = np.zeros_like(x)
        for m in self.pieces:
            if m <= n:
                s = s + self.q(m, b, x)
        return s

    def weighted(self, n, b, x):
        """sum_{m <= n} m q_m^b(x) = E_x[N 1{N <= n, Y = b}]."""
        x = np.asarray(x, dtype=float)
        s = np.zeros_like(x)
        for m in self.pieces:
            if m <= n:
                s = s + m * self.q(m, b, x)
        return s

    def T(self, n, x):
        if self._tail is not None:
            return self._tail(x, n)
        return 1.0 - self.Psi(n, 0, x) - self.Psi(n, 1, x)

    def M(self, n, x):
        return self.weighted(n, 0, x) + self.weighted(n, 1, x)


def binom_coeffs(m):
    return np.exp(gammaln(m + 1) - gammaln(np.arange(m + 1) + 1) - gammaln(m - np.arange(m + 1) + 1))


# ---------------------------------------------------------------------------------------------
# Explicit factories
# ---------------------------------------------------------------------------------------------

def factory_p2_two_tosses():
    # always two tosses; Y = 1 iff both heads
    pieces = {2: ([1.0, 2.0, 0.0], [0.0, 0.0, 1.0])}
    return Factory("p^2, always 2 tosses", lambda x: x ** 2, pieces)


def factory_p2_early_stop():
    # stop after a tail; Y = 1 iff two heads
    pieces = {1: ([1.0, 0.0], [0.0, 0.0]), 2: ([0.0, 1.0, 0.0], [0.0, 0.0, 1.0])}
    return Factory("p^2, stop at first tail", lambda x: x ** 2, pieces)


def factory_one_minus_1mp_sq():
    # 1-(1-p)^2: stop at first head with Y = 1; Y = 0 after two tails
    pieces = {1: ([0.0, 0.0], [0.0, 1.0]), 2: ([1.0, 0.0, 0.0], [0.0, 1.0, 0.0])}
    return Factory("1-(1-p)^2, stop at first head", lambda x: 1 - (1 - x) ** 2, pieces)


def factory_half_plus_half_p_N0():
    # general model: a fair coin decides; with prob 1/2 output 1 with N = 0, else output one p-toss
    pieces = {0: ([0.0], [0.5]), 1: ([0.5, 0.0], [0.0, 0.5])}
    return Factory("(1+p)/2, fair coin, N=0 allowed", lambda x: (1 + x) / 2, pieces)


def factory_half_plus_half_p_HNP():
    # HNP rounds: round 1 tosses the p-coin and the fair coin; output 1 if fair = H, else the p-toss
    pieces = {1: ([0.5, 0.0], [0.5, 1.0])}
    return Factory("(1+p)/2, HNP round model (N=1)", lambda x: (1 + x) / 2, pieces)


def factory_p_over_1pp(m_max=4000):
    # toss until first tail; K = number of heads; Y = 1 iff K odd.  N = K+1, P(N=m) = p^{m-1}(1-p).
    pieces = {}
    for m in range(1, m_max + 1):
        c = np.zeros(m + 1)
        c[m - 1] = 1.0  # p^{m-1}(1-p)^1
        if (m - 1) % 2 == 1:
            pieces[m] = (np.zeros(m + 1), c)
        else:
            pieces[m] = (c, np.zeros(m + 1))
    tail = lambda x, n: np.asarray(x, dtype=float) ** n  # P(N > n) = p^n
    mean = lambda x: 1.0 / (1.0 - np.asarray(x, dtype=float))
    return Factory("p/(1+p), von Neumann type (unbounded N)", lambda x: x / (1 + x), pieces, tail, mean)


def factory_geometric_fair(m_max=4000):
    # K ~ Geom: P(K=k) = 2^{-k-1} (fair coins, free); toss p-coin up to K times, stop at the first tail;
    # Y = 1 iff K heads.  f = sum_k 2^{-k-1} p^k = 1/(2-p).  N = 0 has probability 1/2 (K = 0).
    pieces = {}
    for m in range(0, m_max + 1):
        c1 = np.zeros(m + 1)
        c1[m] = 2.0 ** (-m - 1)
        c0 = np.zeros(m + 1)
        if m >= 1:
            c0[m - 1] = 2.0 ** (-m)  # P(K >= m) p^{m-1}(1-p) = 2^{-m} p^{m-1}(1-p)
        pieces[m] = (c0, c1)
    def tail_exact(x, n):
        # N > n iff K >= n+1 and the first n tosses are heads; P(K >= j) = 2^{-j}
        x = np.asarray(x, dtype=float)
        return 2.0 ** (-(n + 1)) * x ** n
    return Factory("1/(2-p), fair-coin geometric budget", lambda x: 1.0 / (2.0 - x), pieces, tail_exact, None)


def random_tree_factory(D, rng):
    """Random adaptive stopping rule on histories of length < D (stop prob s, output prob o depend on the
    whole history); forced stop at depth D.  Returns a Factory whose f is its own output probability."""
    from itertools import product
    pieces = {m: (np.zeros(m + 1), np.zeros(m + 1)) for m in range(D + 1)}
    # reach probability of each history (over the auxiliary randomness only)
    reach = {(): 1.0}
    for m in range(D + 1):
        new_reach = {}
        for h, r in reach.items():
            if m == D:
                s = 1.0
            elif m == 0:
                s = 0.0 if rng.random() < 0.5 else 0.5 * rng.random()
            else:
                u = rng.random()
                s = 0.0 if u < 0.3 else (1.0 if u > 0.9 else rng.random())
            o = rng.random()
            if rng.random() < 0.2:
                o = float(rng.random() < 0.5)
            k = sum(h)
            pieces[m][0][k] += r * s * (1 - o)
            pieces[m][1][k] += r * s * o
            if m < D and s < 1.0:
                for bit in (0, 1):
                    new_reach[h + (bit,)] = r * (1 - s)
        reach = new_reach
    def f(x):
        x = np.asarray(x, dtype=float)
        tot = np.zeros_like(x)
        for m in range(D + 1):
            tot = tot + piece_value(pieces[m][1], m, x)
        return tot
    return Factory(f"random stopping tree, depth {D}", f, pieces)


# ---------------------------------------------------------------------------------------------
# Mean-zero probability measures (atoms, weights)
# ---------------------------------------------------------------------------------------------

def mu_symmetric(v):
    return np.array([v, -v]), np.array([0.5, 0.5])


def mu_two_point(v, w):
    return np.array([v, -w]), np.array([w, v]) / (v + w)


def mu_random_atoms(rng, K, scale):
    a = rng.standard_normal(K) * scale * np.exp(rng.standard_normal(K))
    wts = rng.random(K) + 1e-3
    wts = wts / wts.sum()
    a = a - np.dot(wts, a)
    return a, wts


def mu_gauss(sigma, nodes=80):
    x, w = np.polynomial.hermite_e.hermegauss(nodes)
    return sigma * x, w / w.sum()


def mu_heavy(scale, K=30, tail_exp=2.5):
    # symmetric atoms at +-scale*2^k with weights ~ 2^{-tail_exp*k}; finite variance iff tail_exp > 2
    k = np.arange(K)
    wts = 2.0 ** (-tail_exp * k)
    atoms = scale * 2.0 ** k
    a = np.concatenate([atoms, -atoms])
    w = np.concatenate([wts, wts])
    return a, w / w.sum()


def variance(atoms, w):
    return float(np.dot(w, atoms ** 2) - np.dot(w, atoms) ** 2)


def R_of(x0, v):
    th0 = np.log(x0) - np.log1p(-x0)
    psi = lambda t: np.logaddexp(0.0, t)
    return psi(th0 + v) - psi(th0) - x0 * v

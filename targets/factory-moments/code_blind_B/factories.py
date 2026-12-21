"""Exactly computable Bernoulli factories (blind reconstruction B, evidence only).

Two families, both in HNP's model (each round = one p-toss X and one fair toss xi):

* FixedN(k, g): toss k times, output 1 with probability g[S_k] (g dyadic in [0,1]).
* MarkovFactory: finite-state machine; in state s after tossing (X, xi) it either
  outputs 0, outputs 1, or moves to state s'.  Every state has at least one
  stopping move, so N is a.s. finite for every p in (0,1).  With fair_stop=True
  every move with xi = 1 stops, so N <= Geometric(1/2) for every p.

For each factory we compute exactly (up to a truncation tail that is reported):
f(p), f'(p), E_p N, and the joint law of (N, S_N, Y) under P_p.
"""
import numpy as np
from scipy.special import expit, logit, gammaln, xlogy, xlog1py


def x_shift(x0, v):
    """Logistic shift x_v = x0 e^v / (x0 e^v + 1 - x0)."""
    return expit(logit(x0) + np.asarray(v, dtype=float))


def Lam(x0, v):
    """Lambda(v) = log(1 - x0 + x0 e^v) (Bernoulli(x0) log-mgf)."""
    v = np.asarray(v, dtype=float)
    return np.logaddexp(np.log1p(-x0), np.log(x0) + v)


class FixedN:
    def __init__(self, k, g):
        self.k = int(k)
        self.g = np.asarray(g, dtype=float)
        j = np.arange(self.k + 1)
        self.logC = gammaln(self.k + 1) - gammaln(j + 1) - gammaln(self.k - j + 1)

    def binom_pmf(self, p):
        p = np.atleast_1d(np.asarray(p, dtype=float))[:, None]
        j = np.arange(self.k + 1)[None, :]
        lp = self.logC[None, :] + xlogy(j, p) + xlog1py(self.k - j, -p)
        return np.exp(lp)

    def f(self, p):
        return (self.binom_pmf(p) * self.g[None, :]).sum(axis=1)

    def fprime(self, p):
        if self.k == 0:
            return np.zeros(np.atleast_1d(p).shape)
        lower = FixedN(self.k - 1, self.k * np.diff(self.g))
        return lower.f(p)

    def EN(self, p):
        return np.full(np.atleast_1d(p).shape, float(self.k))

    def joint_law(self, p, Kmax=None):
        """Return P[k, s, y] = P_p(N=k, S_N=s, Y=y) for k <= k, and the tail mass (0)."""
        K = self.k
        P = np.zeros((K + 1, K + 1, 2))
        b = self.binom_pmf(p)[0]
        P[K, :, 1] = b * self.g
        P[K, :, 0] = b * (1 - self.g)
        return P, 0.0


class MarkovFactory:
    """table[s, X, xi] in {-1: output 0, -2: output 1, s' >= 0: go to s'}; start state 0."""

    def __init__(self, S, rng, fair_stop=False, p_stop=0.35):
        self.S = S
        T = np.empty((S, 2, 2), dtype=int)
        for s in range(S):
            while True:
                for X in range(2):
                    for xi in range(2):
                        if (fair_stop and xi == 1) or rng.random() < p_stop:
                            T[s, X, xi] = -1 - rng.integers(0, 2)
                        else:
                            T[s, X, xi] = rng.integers(0, S)
                if (T[s] < 0).any():
                    break
        self.T = T
        # Q(p) = (1-p) Q0 + p Q1 ; r(p) = (1-p) r0 + p r1  (r = prob of "output 1" in one round)
        self.Q = np.zeros((2, S, S))
        self.r = np.zeros((2, S))
        self.stop = np.zeros((2, S))
        for s in range(S):
            for X in range(2):
                for xi in range(2):
                    a = T[s, X, xi]
                    if a >= 0:
                        self.Q[X, s, a] += 0.5
                    else:
                        self.stop[X, s] += 0.5
                        if a == -2:
                            self.r[X, s] += 0.5

    def _QR(self, p):
        # the machine need not stop at p in {0,1}; f is only defined on (0,1)
        p = np.clip(np.atleast_1d(np.asarray(p, dtype=float)), 1e-9, 1 - 1e-9)[:, None, None]
        Q = (1 - p) * self.Q[0][None] + p * self.Q[1][None]
        r = (1 - p[:, :, 0]) * self.r[0][None] + p[:, :, 0] * self.r[1][None]
        return Q, r

    def f(self, p):
        Q, r = self._QR(p)
        A = np.eye(self.S)[None] - Q
        u = np.linalg.solve(A, r[..., None])[..., 0]
        return u[:, 0]

    def fprime(self, p):
        Q, r = self._QR(p)
        A = np.eye(self.S)[None] - Q
        u = np.linalg.solve(A, r[..., None])[..., 0]
        dQ = (self.Q[1] - self.Q[0])[None]
        dr = (self.r[1] - self.r[0])[None]
        rhs = np.einsum("bij,bj->bi", np.broadcast_to(dQ, A.shape), u) + dr
        du = np.linalg.solve(A, rhs[..., None])[..., 0]
        return du[:, 0]

    def EN(self, p):
        Q, _ = self._QR(p)
        A = np.eye(self.S)[None] - Q
        t = np.linalg.solve(A, np.ones((A.shape[0], self.S, 1)))[..., 0]
        return t[:, 0]

    def joint_law(self, p, Kmax=1500, tol=1e-15):
        """P[k, s, y] = P_p(N=k, S_N=s, Y=y), k=0..K (K <= Kmax), and the untracked tail P_p(N>K)."""
        S = self.S
        mass = np.zeros((S, Kmax + 2))
        mass[0, 0] = 1.0
        rows = [np.zeros((Kmax + 2, 2))]  # k = 0: never stops at 0 here
        for k in range(1, Kmax + 1):
            new = np.zeros_like(mass)
            Pk = np.zeros((Kmax + 2, 2))
            for X in range(2):
                wX = p if X == 1 else 1 - p
                sh = np.roll(mass, X, axis=1) if X == 1 else mass
                for xi in range(2):
                    w = 0.5 * wX
                    for s in range(S):
                        a = self.T[s, X, xi]
                        if a >= 0:
                            new[a] += w * sh[s]
                        else:
                            Pk[:, 1 if a == -2 else 0] += w * sh[s]
            rows.append(Pk)
            mass = new
            if mass.sum() < tol:
                break
        K = len(rows) - 1
        P = np.array(rows)[:, : K + 1, :]
        return P, float(mass.sum())


def law_summaries(P):
    """From P[k, s, y]: pN[k] = P(N=k)."""
    return P.sum(axis=(1, 2))


def random_factory(rng, kind=None):
    kind = kind or rng.choice(["fixed", "markov", "markov_fair"])
    if kind == "fixed":
        k = int(rng.integers(1, 13))
        g = rng.integers(0, 9, size=k + 1) / 8.0
        return FixedN(k, g), f"FixedN(k={k})"
    S = int(rng.integers(1, 7))
    fs = kind == "markov_fair"
    return MarkovFactory(S, rng, fair_stop=fs), f"Markov(S={S},fair_stop={fs})"

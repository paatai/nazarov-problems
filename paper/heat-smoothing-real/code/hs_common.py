"""Common numerics for the heat smoothing conjecture on {-1,1}^n.

Two settings:
  * symmetric functions F(j), j = #{i : x_i = -1}, expanded in orthonormal Krawtchouk polynomials k_m
    (forward three-term recurrence for m <= n/2, reflection k_{n-m}(j) = (-1)^j k_m(j));
  * general functions f = sum_S a_S w_S for small n (Walsh matrix).

All quantities are ratios of L^p norms on the tail space T_d = span{w_S : |S| >= d}:
  W(f)   = ||Delta f||_p / ||f||_p                       (weak form: is W >= c d ?)
  P(f)   = E[(Delta f) |f|^{p-2} f] / ||f||_p^p           (C=1 form: is P >= c d ?)
  H_t(f) = ||e^{-t Delta} f||_p / ||f||_p                 (semigroup form)
Norms are computed in log-domain (weights 2^{-n} C(n,j) underflow for large n).
Numerics are evidence only (local optimisation, no certificate of global optimality).
"""
import numpy as np
from scipy.optimize import minimize
from scipy.special import gammaln


def krawtchouk_values(n):
    """V[j, m] = k_m(j) (orthonormal Krawtchouk w.r.t. Binomial(n,1/2)), j, m = 0..n."""
    j = np.arange(n + 1)
    s = (n - 2 * j).astype(float)
    V = np.zeros((n + 1, n + 1))
    V[:, 0] = 1.0
    if n >= 1:
        V[:, 1] = s / np.sqrt(n)
    half = n // 2
    for m in range(1, half):
        a_m = np.sqrt((m + 1.0) * (n - m))
        a_mm = np.sqrt(m * (n - m + 1.0))
        V[:, m + 1] = (s * V[:, m] - a_mm * V[:, m - 1]) / a_m
    sign = (-1.0) ** j
    for m in range(half + 1, n + 1):
        V[:, m] = sign * V[:, n - m]
    return V


def log_binom_weights(n):
    m = np.arange(n + 1)
    return gammaln(n + 1) - gammaln(m + 1) - gammaln(n - m + 1) - n * np.log(2.0)


def krawtchouk_basis(n):
    """(U, w, m): U[j, m] = sqrt(w_j) k_m(j) (orthogonal matrix), w_j = C(n,j)/2^n."""
    m = np.arange(n + 1)
    w = np.exp(log_binom_weights(n))
    return krawtchouk_values(n) * np.sqrt(w)[:, None], w, m


class SymTail:
    """Symmetric tail functions of level d on {-1,1}^n: F = sum_{m>=d} c_m k_m."""

    def __init__(self, n, d, V=None):
        self.n, self.d = n, d
        if V is None:
            V = krawtchouk_values(n)
        self.V = V[:, d:]
        self.logw = log_binom_weights(n)
        self.lev = np.arange(d, n + 1).astype(float)
        self.dim = n + 1 - d


class GenTail:
    """General tail functions of level d on {-1,1}^n (small n): f = sum_{|S|>=d} a_S w_S."""

    def __init__(self, n, d):
        self.n, self.d = n, d
        N = 2 ** n
        idx = np.arange(N)
        x = 1 - 2 * ((idx[:, None] >> np.arange(n)[None, :]) & 1)
        sizes = np.array([bin(s).count("1") for s in range(N)])
        keep = np.where(sizes >= d)[0]
        bits = ((keep[None, :] >> np.arange(n)[:, None]) & 1).astype(bool)  # (n, K)
        W = np.ones((N, len(keep)))
        for k in range(n):
            W[:, bits[k]] *= x[:, k:k + 1]
        self.V = W
        self.lev = sizes[keep].astype(float)
        self.logw = np.full(N, -n * np.log(2.0))
        self.dim = len(keep)
        self.sets = keep
        self.x = x


def lognorm_p(T, A, p):
    """(1/p) log sum_j w_j |A_j|^p and normalised weights pi_j = w_j |A_j|^p / sum."""
    with np.errstate(divide="ignore"):
        L = T.logw + p * np.log(np.abs(A))
    M = L.max()
    e = np.exp(L - M)
    S = e.sum()
    return (M + np.log(S)) / p, e / S


def values(T, c, mult=None):
    return T.V @ (c if mult is None else c * mult)


def normp(T, A, p):
    return np.exp(lognorm_p(T, A, p)[0])


def _safe_div(pi, A):
    out = np.zeros_like(A)
    nz = A != 0
    out[nz] = pi[nz] / A[nz]
    return out


def logratio_and_grad(T, c, p, multA, multB):
    """log ||V(multA c)||_p - log ||V(multB c)||_p and its gradient in c."""
    A = T.V @ (multA * c)
    B = T.V @ (multB * c)
    la, pa = lognorm_p(T, A, p)
    lb, pb = lognorm_p(T, B, p)
    ga = multA * (T.V.T @ _safe_div(pa, A))
    gb = multB * (T.V.T @ _safe_div(pb, B))
    return la - lb, ga - gb


def _guarded(fg, mu=1.0):
    """Scale-invariant objective -> add mu (|c|^2-1)^2 to stop drift; non-finite values -> large constant."""
    def fun(c):
        v, g = fg(c)
        if not (np.isfinite(v) and np.all(np.isfinite(g))):
            return 1e6, np.zeros_like(c)
        r = c @ c - 1.0
        return v + mu * r * r, g + 4.0 * mu * r * c
    return fun


def _run_starts(fg, starts, maxiter):
    """Minimise fg from each start; returns (best scale-invariant value, argmin), counting the start points too."""
    best_v, best_c = np.inf, None
    fun = _guarded(fg)
    for c0 in starts:
        c0 = c0 / np.linalg.norm(c0)
        v0, _ = fg(c0)
        if np.isfinite(v0) and v0 < best_v:
            best_v, best_c = v0, c0
        res = minimize(fun, c0, jac=True, method="L-BFGS-B", options={"maxiter": maxiter, "gtol": 1e-12})
        c1 = res.x / np.linalg.norm(res.x)
        v1, _ = fg(c1)
        if np.isfinite(v1) and v1 < best_v:
            best_v, best_c = v1, c1
    return best_v, best_c


def optimise_ratio(T, p, multA, multB, sense, starts, maxiter=4000):
    """sense=+1: minimise ||A c||/||B c||; sense=-1: maximise. Returns (best value, best c)."""
    fg = lambda c: tuple(sense * v for v in logratio_and_grad(T, c, p, multA, multB))
    v, c = _run_starts(fg, starts, maxiter)
    return np.exp(sense * v), c


def pq_and_grad(T, c, p):
    """Poincare quotient P = E[DF |F|^{p-2} F]/E|F|^p = sum_j pi_j DF_j/F_j and gradient."""
    F = T.V @ c
    DF = T.V @ (T.lev * c)
    _, pi = lognorm_p(T, F, p)
    r1 = _safe_div(pi, F)            # pi/F
    r2 = _safe_div(pi * DF, F * F)   # pi DF / F^2
    Q = float(np.dot(r1, DF))
    grad = T.lev * (T.V.T @ r1) + (p - 1) * (T.V.T @ r2) - Q * p * (T.V.T @ r1)
    return Q, grad


def optimise_poincare(T, p, starts, maxiter=4000):
    return _run_starts(lambda c: pq_and_grad(T, c, p), starts, maxiter)


def standard_starts(T, rng, nrand=6):
    k = T.dim
    starts = []
    e0 = np.zeros(k)
    e0[0] = 1.0
    starts.append(e0)                      # lowest level only
    starts.append(np.ones(k))
    for _ in range(nrand):
        starts.append(rng.standard_normal(k) * np.exp(-rng.uniform(0, 0.5) * (T.lev - T.lev[0])))
    return starts

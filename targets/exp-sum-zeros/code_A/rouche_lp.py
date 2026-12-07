"""Convex Rouche certificates for many zeros of exponential sums in a disc.

For a spectrum L (n points, |lambda|<=1), radius r and target N, solve
    min  sum_{m != N} |mom_m| r^m / m!   s.t.  mom_N = 1,
where mom_m = sum_k c_k lambda_k^m are the moments of mu = sum_k c_k delta_{lambda_k}
(p(z) = sum_m i^m mom_m z^m / m!). If the optimal value is < r^N/N!, then by Rouche
(against the monomial i^N mom_N z^N/N!) p has exactly N zeros in |z| < r.
Moments are parametrised in the Newton basis: mom_m = sum_j h_{m-j}(lambda_1..lambda_{j+1}) M_j.
Tail m > Mmax is bounded by |mom_m| <= sum_j binom(m,j)|M_j| (valid since |lambda|<=1).
Numerical evidence only (double precision, interior-point solver).
"""
import numpy as np
import cvxpy as cp
from math import lgamma, log, exp, comb


def leja_order(L):
    L = list(L)
    idx = [int(np.argmax(np.abs(L)))]
    rest = [i for i in range(len(L)) if i != idx[0]]
    while rest:
        best = max(rest, key=lambda i: sum(np.log(abs(L[i] - L[j]) + 1e-300) for j in idx))
        idx.append(best)
        rest.remove(best)
    return np.array([L[i] for i in idx])


def newton_H(L, Smax):
    n = len(L)
    H = np.zeros((n, Smax + 1), dtype=complex)
    H[0, :] = L[0] ** np.arange(Smax + 1)
    for j in range(1, n):
        H[j, 0] = 1.0
        for s in range(1, Smax + 1):
            H[j, s] = H[j - 1, s] + L[j] * H[j, s - 1]
    return H


def moment_matrix(L, Mmax):
    """A[m, j] with mom_m = sum_j A[m,j] M_j, m = 0..Mmax."""
    n = len(L)
    H = newton_H(L, Mmax)
    A = np.zeros((Mmax + 1, n), dtype=complex)
    for m in range(Mmax + 1):
        for j in range(min(m, n - 1) + 1):
            A[m, j] = H[j, m - j]
    return A


def log_w(m, r):
    return m * log(r) - lgamma(m + 1)


def rouche_value(L, r, N, Mmax=None, solver="CLARABEL"):
    """Return log of (optimal value / (r^N/N!)). Negative => certificate of N zeros in D(0,r)."""
    L = leja_order(L)
    n = len(L)
    if Mmax is None:
        Mmax = int(N + 40 + 4 * r)
    A = moment_matrix(L, Mmax)
    # scale rows by weights relative to the N-th weight
    lw = np.array([log_w(m, r) for m in range(Mmax + 1)]) - log_w(N, r)
    w = np.exp(lw)
    # tail bound weights for each j: sum_{m>Mmax} binom(m,j) r^m/m! / (r^N/N!)
    tail = np.zeros(n)
    for j in range(n):
        s = 0.0
        for m in range(Mmax + 1, Mmax + 400):
            s += exp(log(comb(m, j)) + log_w(m, r) - log_w(N, r))
        tail[j] = s
    Mr = cp.Variable(n)
    Mi = cp.Variable(n)
    Ar, Ai = A.real, A.imag
    mre = Ar @ Mr - Ai @ Mi
    mim = Ar @ Mi + Ai @ Mr
    rows = [m for m in range(Mmax + 1) if m != N]
    obj = 0
    terms = cp.hstack([w[m] * cp.norm(cp.hstack([mre[m], mim[m]])) for m in rows])
    absM = cp.hstack([cp.norm(cp.hstack([Mr[j], Mi[j]])) for j in range(n)])
    obj = cp.sum(terms) + tail @ absM
    cons = [mre[N] == 1, mim[N] == 0]
    prob = cp.Problem(cp.Minimize(obj), cons)
    prob.solve(solver=solver)
    val = prob.value
    return (np.log(val) if val is not None and val > 0 else np.nan), prob.status


def grid_spectrum(n_side):
    xs = np.linspace(-1, 1, n_side)
    L = np.array([x + 1j * y for x in xs for y in xs])
    L = L[np.abs(L) <= 1 + 1e-12]
    return L


def disc_grid(n_target):
    # square grid points inside the unit disc, about n_target points
    h = np.sqrt(np.pi / n_target)
    k = int(np.ceil(1 / h))
    pts = [h * (a + 1j * b) for a in range(-k, k + 1) for b in range(-k, k + 1)]
    pts = [p for p in pts if abs(p) <= 1]
    return np.array(pts)


def max_certified_N(L, r, Nmax=None):
    n = len(L)
    best = None
    N = n - 1
    while True:
        v, st = rouche_value(L, r, N)
        if not (v < 0):
            break
        best = N
        N += 1
        if Nmax is not None and N > Nmax:
            break
    return best


if __name__ == "__main__":
    import sys
    rng = np.random.default_rng(0)
    for name, L in [("roots16", np.exp(2j * np.pi * np.arange(16) / 16)),
                    ("real16", np.linspace(-1, 1, 16) + 0j),
                    ("grid", disc_grid(16)),
                    ("rand16", (lambda z: z / np.maximum(1, np.abs(z)))(rng.uniform(-1, 1, 16) + 1j * rng.uniform(-1, 1, 16)))]:
        n = len(L)
        for r in [0.5, 1.0, 2.0, 4.0]:
            N = max_certified_N(L, r, Nmax=n + 30)
            print(name, n, r, "max certified N =", N, " excess K =", (None if N is None else N - (n - 1)))
            sys.stdout.flush()

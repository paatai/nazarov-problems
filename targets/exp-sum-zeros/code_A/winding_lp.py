"""Convex certificates of N zeros in D(0,r) via Re(p(z)/z^N) > 0 on |z| = r.

If Re(p(z) z^{-N}) > 0 on the whole circle |z| = r, then p and z^N have the same winding number there,
so p has exactly N zeros in |z| < r. For p in the span of e^{i lambda_k z} this is a linear condition.
LP:  maximize t  s.t.  Re( sum_m b_m e^{i(m-N)theta_s} ) >= t  (samples theta_s),  sum_m |b_m| <= 1,
where b_m = a_m r^m are the scaled Taylor coefficients of p (linear in the Newton coefficients).
A posteriori check of positivity on a 16x finer grid, with the derivative bound for the gaps.
Numerical evidence only.
"""
import numpy as np
import cvxpy as cp
from math import lgamma, log, exp
from rouche_lp import leja_order, moment_matrix, disc_grid


def taylor_matrix(L, r, Mmax):
    """B[m, j]: scaled Taylor coefficient b_m = a_m r^m = sum_j B[m,j] M_j."""
    A = moment_matrix(L, Mmax)  # mom_m = sum_j A[m,j] M_j
    sc = np.array([(1j) ** m * exp(m * log(r) - lgamma(m + 1)) for m in range(Mmax + 1)])
    return sc[:, None] * A


def winding_lp(L, r, N, S=1024, Mmax=None, verbose=False):
    L = leja_order(np.asarray(L, dtype=complex))
    n = len(L)
    if Mmax is None:
        Mmax = int(max(N + 40, 3 * np.e * r + 40))
    B = taylor_matrix(L, r, Mmax)
    th = 2 * np.pi * np.arange(S) / S
    E = np.exp(1j * np.outer(th, np.arange(Mmax + 1) - N))  # S x (Mmax+1)
    G = E @ B  # S x n : value of p(re^{ith}) e^{-iN th} = G @ M
    Mr, Mi = cp.Variable(n), cp.Variable(n)
    t = cp.Variable()
    re = G.real @ Mr - G.imag @ Mi
    br = B.real @ Mr - B.imag @ Mi
    bi = B.real @ Mi + B.imag @ Mr
    cons = [re >= t, cp.sum(cp.norm(cp.vstack([br, bi]), axis=0)) <= 1]
    prob = cp.Problem(cp.Maximize(t), cons)
    prob.solve(solver="CLARABEL")
    if prob.value is None:
        return None, None
    M = Mr.value + 1j * Mi.value
    b = B @ M
    # a posteriori check on a fine grid
    S2 = 16 * S
    th2 = 2 * np.pi * np.arange(S2) / S2
    vals = np.real(np.exp(1j * np.outer(th2, np.arange(Mmax + 1) - N)) @ b)
    deriv = np.sum(np.abs(np.arange(Mmax + 1) - N) * np.abs(b))
    margin = vals.min() - deriv * np.pi / S2
    return prob.value, margin


def max_N(L, r, Nmax_extra=40, S=1024):
    n = len(L)
    best = None
    for N in range(n - 1, n + Nmax_extra):
        t, margin = winding_lp(L, r, N, S=S)
        ok = (t is not None) and (margin is not None) and margin > 0
        if not ok:
            break
        best = (N, t, margin)
    return best


if __name__ == "__main__":
    import sys
    rng = np.random.default_rng(1)
    specs = []
    for nt in [9, 16, 25, 36, 49]:
        specs.append(("disc-grid", disc_grid(nt)))
    for n in [9, 16, 25, 36, 49]:
        specs.append(("real", np.linspace(-1, 1, n) + 0j))
    for n in [9, 16, 25, 36]:
        specs.append(("circle", np.exp(2j * np.pi * np.arange(n) / n)))
    for name, L in specs:
        n = len(L)
        out = []
        for r in [0.5, 1.0, 2.0, 3.0]:
            res = max_N(L, r)
            out.append((r, None if res is None else res[0] - (n - 1)))
        print(name, n, "excess K over n-1 certified at r:", out)
        sys.stdout.flush()

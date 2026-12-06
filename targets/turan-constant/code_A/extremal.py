"""Exact extremal problem for Turan's lemma, small n (evidence only).

V(lam; x0) = max{ |p(x0)| : p in span{exp(i lam_k t)}, sup_{[-1,1]} |p| <= 1 },  x0 > 1.
J = [-1,1], I = [-1,x0], so r = |I|/|J| = (x0+1)/2 and the polynomial value is T_{n-1}(x0) = T_{n-1}(2r-1).

Basis: divided differences of exp(i t .) at the nodes lam (Opitz: first column of expm(i t Z), Z lower bidiagonal with
diag lam and unit subdiagonal); stable when nodes coalesce, and tends to (it)^{j-1}/(j-1)! in the polynomial limit.
The SOCP (grid constraints) gives an upper bound V_grid >= V; the optimiser p is then re-normalised by its sup on a
much finer grid, which gives a certified-in-floating-point LOWER bound V_low = |p(x0)| / sup_fine |p| <= V.
"""
import os
os.environ.setdefault("OMP_NUM_THREADS", "2")
os.environ.setdefault("OPENBLAS_NUM_THREADS", "2")
import numpy as np
import scipy.linalg as sla
import cvxpy as cp


def basis(lam, t):
    lam = np.asarray(lam, dtype=float)
    n = len(lam)
    Z = np.diag(lam.astype(complex)) + np.diag(np.ones(n - 1), -1)
    t = np.atleast_1d(np.asarray(t, dtype=float))
    mats = sla.expm(1j * t[:, None, None] * Z[None, :, :])
    return mats[:, :, 0]  # shape (len(t), n)


def cheb(m, x):
    x = np.asarray(x, dtype=float)
    return np.cosh(m * np.arccosh(x))


def V(lam, x0, M=600, Mfine=20000, solver="CLARABEL"):
    lam = np.sort(np.asarray(lam, dtype=float))
    lam = lam - lam.mean()
    n = len(lam)
    # Chebyshev-clustered grid on [-1,1] (extremal points cluster at the ends)
    tg = np.cos(np.linspace(0, np.pi, M))[::-1]
    B = basis(lam, tg)
    b0 = basis(lam, [x0])[0]
    a = cp.Variable(n, complex=True)
    cons = [cp.abs(B @ a) <= 1]
    prob = cp.Problem(cp.Maximize(cp.real(b0 @ a)), cons)
    try:
        prob.solve(solver=solver)
    except Exception:
        prob.solve(solver="SCS", eps=1e-9, max_iters=200000)
    av = a.value
    if av is None:
        return np.nan, np.nan, None
    Vgrid = prob.value
    tf = np.cos(np.linspace(0, np.pi, Mfine))[::-1]
    supf = np.max(np.abs(basis(lam, tf) @ av))
    Vlow = abs(b0 @ av) / supf
    return Vgrid, Vlow, av


if __name__ == "__main__":
    # sanity: polynomial limit
    for n in [2, 3, 4, 5]:
        for x0 in [1.5, 3.0, 7.0]:
            lam = 1e-3 * np.arange(n)
            vg, vl, _ = V(lam, x0)
            print(n, x0, "Vgrid/T", vg / cheb(n - 1, x0), "Vlow/T", vl / cheb(n - 1, x0))

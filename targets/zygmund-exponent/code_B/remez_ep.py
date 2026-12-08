"""Continuous endpoint-gap Remez constants for exponential sums (constructor_B.md, section 3.6).

For real frequencies lam_1..lam_n, compute (approximately)
    K(lam, rho) = sup { |p(0)| : p(x) = sum_k c_k exp(i lam_k x), |p| <= 1 on [rho, 1] }
by a linear program: |p(x_g)| <= 1 on a grid is replaced by Re(e^{-i phi_l} p(x_g)) <= 1 for nang angles
(a circumscribed polygon), and Re p(0) is maximized (p(0) real w.l.o.g.).  The LP value V satisfies
cos(pi/nang) V <= K_grid <= V, where K_grid is the sup with the constraint imposed on the grid only.
The polynomial limit (all lam_k -> 0) is the Chebyshev value T_{n-1}((1+rho)/(1-rho)).
Single-threaded, runtime about a minute.
"""
import sys
import numpy as np
from scipy.optimize import linprog, minimize

NANG = 32
GRID = 600


def lp_value(lams, rho, grid=GRID, nang=NANG):
    lams = np.asarray(lams, dtype=float)
    n = len(lams)
    x = np.linspace(rho, 1.0, grid)
    phis = 2 * np.pi * np.arange(nang) / nang
    arg = lams[None, None, :] * x[:, None, None] - phis[None, :, None]
    A = np.concatenate([np.cos(arg), -np.sin(arg)], axis=2).reshape(grid * nang, 2 * n)
    b = np.ones(grid * nang)
    cobj = np.concatenate([-np.ones(n), np.zeros(n)])
    res = linprog(cobj, A_ub=A, b_ub=b, bounds=[(None, None)] * (2 * n), method="highs")
    if res.status != 0:
        return np.nan
    return -res.fun


def cheb(n, rho):
    y = (1 + rho) / (1 - rho)
    return np.cosh((n - 1) * np.arccosh(y))


def search(n, rho, rng, nrand=120):
    best, bestlam = 0.0, None
    # polynomial-like clusters
    for eps in (0.5, 0.2):
        lam = eps * np.arange(n)
        v = lp_value(lam, rho)
        if v > best:
            best, bestlam = v, lam
    # random configurations at several frequency scales
    for Om in (2.0, 6.0, 20.0, 60.0):
        for _ in range(nrand // 4):
            lam = np.sort(rng.uniform(-Om, Om, n))
            if np.min(np.diff(lam)) < 1e-2:
                continue
            v = lp_value(lam, rho)
            if v > best:
                best, bestlam = v, lam
    # local ascent from the best random configuration
    f = lambda l: -lp_value(np.sort(l), rho) if np.min(np.diff(np.sort(l))) > 1e-2 else 0.0
    r = minimize(f, bestlam, method="Nelder-Mead", options={"maxiter": 200, "xatol": 1e-3, "fatol": 1e-4})
    if -r.fun > best:
        best, bestlam = -r.fun, np.sort(r.x)
    return best, bestlam


def main():
    rng = np.random.default_rng(12345)
    print("cos(pi/nang) =", np.cos(np.pi / NANG))
    print(" n   rho    Cheb T_{n-1}   LP(eps=0.2)   best LP found   best/Cheb   e^{2(n-1)sqrt(rho/(1-rho))}")
    for n in (2, 3, 4, 5, 6):
        for rho in (1.0 / n, 0.1):
            ch = cheb(n, rho)
            v02 = lp_value(0.2 * np.arange(n), rho)
            best, lam = search(n, rho, rng)
            bound = np.exp(2 * (n - 1) * np.sqrt(rho / (1 - rho)))
            print(f"{n:2d}  {rho:5.3f}  {ch:12.4f}  {v02:12.4f}  {best:14.4f}  {best/ch:9.4f}  {bound:12.4f}   lam*={np.round(lam,2)}")
            sys.stdout.flush()


if __name__ == "__main__":
    main()

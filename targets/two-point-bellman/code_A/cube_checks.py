"""Numerical evidence for TP1/TP2 (constructor A, target two-point-bellman).

TP1: for mean-zero f on {-1,1}^n, E|grad f|^2 >= (4/3) E f_+^2  (claimed proved); estimate the true constant
     c*(n) = inf E|grad f|^2 / E (f - Ef)_+^2 by multistart local optimisation.
     Also check E[(5/4) f_+^2 - |grad f|^2] <= 3 (Ef)_+^2 + (1/2) (Ef)_-^2 on optimised f.
TP2: sup { E[f^2 - |grad f|^2 - K dist(f,{0,1})] : E f = 1/4 } = 0 for K >= 1 (claimed proved).

Usage: python3 cube_checks.py  (single core, a few minutes)
"""
import numpy as np
from scipy.optimize import minimize

rng = np.random.default_rng(12345)


def flips(n):
    idx = np.arange(2 ** n)
    return [idx ^ (1 << j) for j in range(n)]


def grad_sq(f, F):
    """|grad f|^2 pointwise, d_j f = (f - f o S_j)/2."""
    return sum(((f - f[Fj]) / 2.0) ** 2 for Fj in F)


def dirichlet(f, F):
    return grad_sq(f, F).mean()


# ---------- TP1: one-sided Poincare constant ----------
def ratio_obj(g, F):
    f = g - g.mean()
    num = dirichlet(f, F)
    pos = np.maximum(f, 0.0)
    den = (pos ** 2).mean()
    if den < 1e-14:
        return 1e6, np.zeros_like(g)
    # gradients
    N = len(g)
    # d num / d f : (1/N) * sum_j (f - f[Fj]) * 2 * (1/4) * 2  (each edge counted from both ends)
    dnum = np.zeros(N)
    for Fj in F:
        dnum += (f - f[Fj])
    dnum = dnum / N  # derivative of mean over x of sum_j ((f-f[Fj])/2)^2 wrt f(x): each pair appears twice
    dden = 2 * pos / N
    r = num / den
    df = (dnum * den - num * dden) / den ** 2
    dg = df - df.mean()
    return r, dg


def tp1(nmax=6, starts=60):
    out = {}
    for n in range(1, nmax + 1):
        F = flips(n)
        best = np.inf
        bestf = None
        for s in range(starts):
            g0 = rng.standard_normal(2 ** n)
            if s % 3 == 0:  # sparse spike starts
                g0 = np.zeros(2 ** n)
                g0[rng.integers(0, 2 ** n, size=rng.integers(1, max(2, 2 ** n // 4)))] = 1.0
                g0 += 0.05 * rng.standard_normal(2 ** n)
            res = minimize(ratio_obj, g0, args=(F,), jac=True, method="L-BFGS-B",
                           options={"maxiter": 3000, "gtol": 1e-12, "ftol": 1e-15})
            if res.fun < best:
                best = res.fun
                bestf = res.x - res.x.mean()
        out[n] = (best, bestf)
        print(f"TP1 n={n}: min E|grad f|^2 / E f_+^2 (mean 0) ~ {best:.6f}   (claimed lower bound 4/3 = 1.333333)")
    return out


def tp1_inhom(n=4, trials=200):
    """check E[(5/4) f_+^2 - |grad f|^2] <= 3 x_+^2 + x_-^2/2 by maximising the gap at random means."""
    F = flips(n)
    worst = -np.inf
    for t in range(trials):
        x = rng.uniform(-2, 2)

        def obj(g):
            f = x + g - g.mean()
            val = (1.25 * np.maximum(f, 0) ** 2 - grad_sq(f, F)).mean()
            bound = 3 * max(x, 0) ** 2 + 0.5 * min(x, 0) ** 2
            return -(val - bound)

        g0 = rng.standard_normal(2 ** n) * rng.uniform(0.1, 5)
        res = minimize(obj, g0, method="Powell", options={"maxiter": 20000, "xtol": 1e-10, "ftol": 1e-12})
        worst = max(worst, -res.fun)
    print(f"TP1 inhomogeneous, n={n}: max over trials of [LHS - (3x_+^2 + x_-^2/2)] = {worst:.3e} (claimed <= 0)")


# ---------- TP2 ----------
def tp2(nmax=5, K=1.0, starts=80):
    for n in range(1, nmax + 1):
        F = flips(n)
        best = -np.inf

        def obj(g):
            f = 0.25 + g - g.mean()
            d = np.minimum(np.abs(f), np.abs(f - 1.0))
            return -(f ** 2 - grad_sq(f, F) - K * d).mean()

        for s in range(starts):
            if s % 2 == 0:
                g0 = 0.3 * rng.standard_normal(2 ** n)
            else:  # near Boolean starts
                g0 = (rng.random(2 ** n) < 0.25).astype(float) + 0.05 * rng.standard_normal(2 ** n)
            res = minimize(obj, g0, method="Powell", options={"maxiter": 40000, "xtol": 1e-10, "ftol": 1e-13})
            best = max(best, -res.fun)
        print(f"TP2 n={n}, K={K}: sup E[f^2-|grad f|^2-K d(f)] at Ef=1/4 ~ {best:.6f} (claimed 0 for n>=2, K>=1; dyadic value 1/16=0.0625)")


if __name__ == "__main__":
    tp1(nmax=6, starts=45)
    tp1_inhom(n=3, trials=150)
    tp2(nmax=4, K=1.0, starts=40)
    tp2(nmax=3, K=0.5, starts=40)

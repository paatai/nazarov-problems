"""Stress test of (ED_s) with C = 1 (open inequality; numerical evidence only): symmetric R > 0 on {-1,1}^n.
D_s(R) = sum_i i c_i^2, c_i the coefficients of R^(1-s) in the orthonormal polynomials of the weight 2^-n binom(n,k) R_k^(2s) (Lanczos with
full reorthogonalization).  Maximizes D_s(R)/E RNR over log R (finite differences, n <= 16) and over the family R^2 = 1-eta+eta prod(1+beta x_i), n <= 80.
WARNING: double precision fails for n = 160 (it shows ratios up to 4.8; the true values at these points, with 120 and 200 digits, are
0.937 and 0.292).  See high_precision.py for n = 160."""
import sys
import numpy as np
from math import lgamma, log
from scipy.optimize import minimize
rng = np.random.default_rng(1)


def lb(n): return np.array([lgamma(n + 1) - lgamma(k + 1) - lgamma(n - k + 1) - n * log(2) for k in range(n + 1)])


def coef(logw, logR, n):
    """squares of the coefficients of the vector sqrt(B) R in the orthonormal basis sqrt(w) p_i"""
    v = np.exp((logw - logw.max()) / 2); t = np.exp((B[n] / 2 + logR) - (B[n] / 2 + logR).max()); t /= np.linalg.norm(t)
    x = np.arange(n + 1) - n / 2; Q = np.zeros((n + 1, n + 1)); Q[0] = v / np.linalg.norm(v); m = n
    for i in range(1, n + 1):
        u = x * Q[i - 1]
        for _ in range(3): u -= Q[:i].T @ (Q[:i] @ u)
        nu = np.linalg.norm(u)
        if nu < 1e-250: m = i - 1; break
        Q[i] = u / nu
    return (Q[:m + 1] @ t) ** 2


B = {}
def ratio(logR, n, s):
    if n not in B: B[n] = lb(n)
    c = coef(B[n] + 2 * s * logR, logR, n); r = coef(B[n].copy(), logR, n); i = np.arange(len(c)); j = np.arange(len(r))
    return float((i * c).sum() / max((j * r).sum(), 1e-300))


if __name__ == '__main__':
    print('free optimization over symmetric R (finite differences)')
    for s in (.25, .5, .75):
        out = []
        for n in (2, 4, 8, 12, 16):
            best = 0
            for st in range(6):
                k = np.arange(n + 1) / n; z0 = rng.normal(size=n + 1).cumsum() * .3 if st < 3 else np.logaddexp(0, rng.uniform(-n, 0) + rng.uniform(.5, 3) * n * k)
                f = lambda z: -ratio(z - z.mean(), n, s) + 1e-6 * float(np.maximum(0, np.abs(z - z.mean()) - 40).sum())
                r = minimize(f, z0, method='L-BFGS-B', options={'maxiter': 80}); best = max(best, -r.fun)
            out.append(f'n={n}: {best:.4f}')
        print(f'   s={s}: ' + ', '.join(out), flush=True)
    print('family R^2 = 1-eta+eta prod(1+beta x_i): maximum over eta, beta')
    for s in (.1, .25, .5, .75):
        out = []
        for n in (10, 20, 40, 80):
            k = np.arange(n + 1)
            def g(p):
                be = 1 / (1 + np.exp(-p[1])); lp = (n - k) * np.log1p(-be) + k * np.log1p(be); return -ratio(.5 * np.logaddexp(np.log1p(-1 / (1 + np.exp(-p[0]))), -np.logaddexp(0, -p[0]) + lp), n, s)
            best = min((minimize(g, x0, method='Nelder-Mead', options={'maxiter': 120}).fun for x0 in ([-n * .15, 0], [-n * .4, .5], [-n * .3, 1.5], [-2, -1])))
            out.append(f'n={n}: {-best:.4f}')
        print(f'   s={s}: ' + ', '.join(out), flush=True)

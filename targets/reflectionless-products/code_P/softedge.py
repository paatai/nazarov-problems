"""Sanity check for P.3 / P.8 (soft edge of a window equilibrium), not a proof.

Discrete problem: N particles of charge 1/N in [-3, 3], external potential U(t) = t^2/2,
pair potential V(z) = -|z|^{1-beta}/(1-beta).  The continuum minimizer has a soft edge at -R
with density A (R^2 - t^2)^{beta/2}.  We check that the first particle tends to -R (no
stragglers, P.3) and that the empirical density near the edge behaves like dist^{beta/2} (P.8).
"""
import sys

import numpy as np
from scipy.optimize import minimize
from scipy.special import betainc


def solve(n, beta):
    c = 1.0 / n

    def fun(q):
        d = q[:, None] - q[None, :]
        ad = np.abs(d)
        np.fill_diagonal(ad, 1.0)
        v = -ad ** (1 - beta) / (1 - beta)
        np.fill_diagonal(v, 0.0)
        e = 0.5 * c * c * v.sum() + c * np.sum(q * q / 2)
        g = -np.sign(d) * ad ** (-beta)
        np.fill_diagonal(g, 0.0)
        grad = c * c * g.sum(axis=1) + c * q
        return e, grad

    q0 = np.linspace(-1.0, 1.0, n)
    res = minimize(fun, q0, jac=True, method="L-BFGS-B", bounds=[(-3, 3)] * n,
                   options={"maxiter": 20000, "ftol": 1e-15, "gtol": 1e-12})
    return np.sort(res.x)


def quantile_model(u, r, beta):
    """Quantile of the density proportional to (r^2 - t^2)^{beta/2} on [-r, r]."""
    a = 1 + beta / 2
    s = np.linspace(0, 1, 20001)
    cdf = betainc(a, a, s)
    return -r + 2 * r * np.interp(u, cdf, s)


def main():
    beta = float(sys.argv[1]) if len(sys.argv) > 1 else 0.5
    print(f"beta = {beta}")
    for n in (100, 200, 400, 800):
        q = solve(n, beta)
        u = (np.arange(n) + 0.5) / n
        rs = np.linspace(0.3, 3, 2701)
        err = [np.mean((quantile_model(u, r, beta) - q) ** 2) for r in rs]
        r = rs[int(np.argmin(err))]
        k = max(3, n // 20)
        dist = q[:k] - (-r)
        slope = np.polyfit(np.log(u[:k]), np.log(np.maximum(dist, 1e-12)), 1)[0]
        print(f"N={n:4d}  R_fit={r:.4f}  q_1+R={q[0] + r:+.5f}  "
              f"q_2-q_1={q[1] - q[0]:.5f}  bulk gap={q[n // 2] - q[n // 2 - 1]:.5f}  "
              f"edge quantile exponent={slope:.3f} (predicted {1 / (1 + beta / 2):.3f})")


if __name__ == "__main__":
    main()

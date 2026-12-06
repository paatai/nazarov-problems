"""Explicit constants for Theorem A (constructor_A.md, Sections 4-5) and Theorem B (Section 7).

Theorem A:  C_A = C3*(2 log K + 1) + 1,  where
  beta0 = (2 + mu0)/(K - 1),            need eta + beta0 < 1,
  C1    = 1/eta + 2/(1-eta-beta0) + 12*eta/(1-eta-beta0)**2,
  l0    = log(1 + mu0),
  C3    = max(C1*mu0/l0, 1/l0).
Theorem B:  c0(rho) = sup_T  r^2/((1+r)^2 T^2),  r = min(1/2, exp(-Gamma(T,rho))) (supremum, not attained),
  Gamma = sum_{i>=1} T^{-i rho}(i log T + log 2) + 2 sum_{i>=1} T^{-i(1-rho)}.
"""
import math
import numpy as np
from scipy.optimize import minimize


def CA(K, mu0, eta):
    beta0 = (2.0 + mu0) / (K - 1.0)
    g = 1.0 - eta - beta0
    if K <= 2 or mu0 <= 0 or eta <= 0 or g <= 0:
        return math.inf
    C1 = 1.0 / eta + 2.0 / g + 12.0 * eta / g**2
    l0 = math.log1p(mu0)
    C3 = max(C1 * mu0 / l0, 1.0 / l0)
    return C3 * (2.0 * math.log(K) + 1.0) + 1.0


def optimize_CA():
    best = (math.inf, None)
    for K in np.linspace(3, 40, 75):
        for mu0 in np.linspace(0.01, 1.0, 100):
            for eta in np.linspace(0.02, 0.6, 59):
                v = CA(K, mu0, eta)
                if v < best[0]:
                    best = (v, (K, mu0, eta))
    v0, x0 = best
    res = minimize(lambda x: CA(*x), np.array(x0), method="Nelder-Mead",
                   options=dict(xatol=1e-8, fatol=1e-10, maxiter=20000))
    return best, (res.fun, res.x)


def Gamma(T, rho, imax=4000):
    lt = math.log(T)
    s1 = sum(T ** (-i * rho) * (i * lt + math.log(2.0)) for i in range(1, imax))
    s2 = 2.0 * sum(T ** (-i * (1.0 - rho)) for i in range(1, imax))
    return s1 + s2


def c0(rho):
    """sup over T>=4 of rho_T^2/((1+rho_T)^2 T^2); search over log T = x/rho."""
    best = (0.0, None)
    for x in np.linspace(0.05, 6.0, 400):
        lt = x / rho
        if lt < math.log(4.0):
            continue
        if lt > 700:
            continue
        T = math.exp(lt)
        G = Gamma(T, rho)
        logr = min(math.log(0.5), -G)
        r = math.exp(logr)
        lc = 2 * logr - 2 * math.log1p(r) - 2 * lt
        if best[1] is None or lc > best[0]:
            best = (lc, x)
    return best


if __name__ == "__main__":
    (v0, x0), (v1, x1) = optimize_CA()
    print("grid best C_A = %.3f at K=%.3f mu0=%.4f eta=%.4f" % (v0, *x0))
    print("refined  C_A = %.3f at K=%.4f mu0=%.5f eta=%.5f" % (v1, *x1))
    for K, mu0, eta in [(9, 0.08, 0.14), (10, 0.1, 0.15), (11, 0.1, 0.15)]:
        print("C_A(K=%g, mu0=%g, eta=%g) = %.3f" % (K, mu0, eta, CA(K, mu0, eta)))
    print()
    print("Theorem B: log c0(rho), best x = rho*log T, and rho*log c0(rho)")
    for rho in [0.5, 0.3, 0.2, 0.1, 0.05, 0.02, 0.01]:
        lc, x = c0(rho)
        print("rho=%.3f  log c0=%.4f  x=%.3f  rho*log c0=%.4f" % (rho, lc, x, rho * lc))

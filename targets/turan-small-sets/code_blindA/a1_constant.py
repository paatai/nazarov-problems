"""Numerical optimisation of the constant in claim A1 (evidence only; the rigorous check is a1_certify.py).

Bound proved in blind_A.md (Step 6): for every s in [u^2, 1) and omega > u/sigma (sigma = s/u^2),
  Phi/u <= F(sigma, omega; u) / u, where
  F/u = (1 + omega/pi) * L(sigma u^2)/u + g(omega)/sigma + (u/sigma^2) h(omega) / (2 (1 - u/(sigma omega))),
  L(y) = log((1+sqrt y)/(1-sqrt y)), g(w) = sqrt(2 pi/w^2 + 5/w + 2/pi), h(w) = 1/w^2 + 2/(pi w).
C(u) = inf over admissible (sigma, omega); the claimed constant is sup_{0<u<=1/2} C(u).
"""
import numpy as np
from scipy.optimize import minimize

PI = np.pi


def L(y):
    r = np.sqrt(y)
    return np.log((1 + r) / (1 - r))


def g(w):
    return np.sqrt(2 * PI / w**2 + 5 / w + 2 / PI)


def h(w):
    return 1 / w**2 + 2 / (PI * w)


def Fu(sigma, omega, u):
    if sigma < 1 or sigma * u * u >= 1 or omega <= u / sigma:
        return np.inf
    return ((1 + omega / PI) * L(sigma * u * u) / u + g(omega) / sigma
            + (u / sigma**2) * h(omega) / (2 * (1 - u / (sigma * omega))))


def C_of_u(u):
    best = (np.inf, None)
    for s0 in [1.0, 1.2, 1.5, 2.0, 3.0]:
        for w0 in [0.5, 1.0, 1.5, 2.0, 3.0]:
            res = minimize(lambda v: Fu(np.exp(v[0]), np.exp(v[1]), u), [np.log(s0), np.log(w0)],
                           method="Nelder-Mead", options=dict(xatol=1e-10, fatol=1e-12, maxiter=4000))
            if res.fun < best[0]:
                best = (res.fun, (np.exp(res.x[0]), np.exp(res.x[1])))
    return best


if __name__ == "__main__":
    for u in [1e-6, 1e-4, 1e-3, 0.01, 0.05, 0.1, 0.2, 0.3, 0.4, 0.45, 0.5]:
        val, (sig, om) = C_of_u(u)
        print(f"u={u:<8g} C(u)={val:.5f}  sigma={sig:.4f} omega={om:.4f}")

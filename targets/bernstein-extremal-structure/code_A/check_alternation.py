# Curated by Paata Ivanisvili
"""Floating-point check (EVIDENCE ONLY) of Corollary 6: alternation points x_k = phi^{-1}(pi k) computed from the solution of the
equation (solve_curve.py), phi(x) = x + (2/pi) int_0^inf v(x tau)/(1+tau^2) d tau, against the scaled alternation points 2m sqrt(t_k)
of the best polynomials (Remez, m = 8, 12, 16, extrapolated in 1/m^2).
Usage: python3 check_alternation.py p h smin smax
"""
import sys
import numpy as np
from scipy.optimize import brentq
from mpmath import mpf
from solve_curve import continuation
from remez_check import remez

p, h, smin, smax = map(float, sys.argv[1:5])
s, x, u, v, L, res, it, w = continuation(p, h, smin, smax)


def phi(X):
    # trapezoidal rule in s = log t for (2/pi) int v(t) X/(t^2+X^2) dt, v = pi to the right of the grid
    I = np.sum(v * X * x / (x * x + X * X)) * h
    b = x[-1] * np.exp(h / 2)
    return X + 2 / np.pi * (I + np.pi * (np.pi / 2 - np.arctan(b / X)))


xk = [0.0] + [brentq(lambda X: phi(X) - np.pi * k, 1e-6, np.pi * k) for k in range(1, 8)]
data = {}
for m in (8, 12, 16):
    E, ref, co, err = remez(mpf(p) / 2, m)
    data[m] = [2 * m * float(t) ** 0.5 for t in ref[:8]]
print(f"p={p}")
c1 = 2 / np.pi * np.sum((np.pi - v) * x) * h
for k in range(1, 8):
    A = np.array([[1, 1 / m ** 2, 1 / m ** 4] for m in data])
    y = np.linalg.solve(A, np.array([data[m][k] for m in data]))[0]
    print(f"  k={k}: x_k={xk[k]:.6f} (equation), {y:.6f} (polynomials);  x_k-pi(k-1)={xk[k]-np.pi*(k-1):.6f};  gap x_k-x_(k-1)={xk[k]-xk[k-1]:.6f} (pi={np.pi:.6f})"
          + (f";  c_1/(pi(k-1))={c1/np.pi/(k-1):.6f}" if k > 1 else ""))

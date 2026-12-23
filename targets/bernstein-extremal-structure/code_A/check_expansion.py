# Curated by Paata Ivanisvili
"""Floating-point check (EVIDENCE ONLY) of the expansion u(x) = x + c_1/x + O(x^-3), rho(x) ~ (2/L) x^p e^{-x} (Theorem 1(e)),
from the numerical solution of solve_curve.py; u - x is recomputed with
   u(x) - x = -(2x/pi) int_0^inf (rho(t) - rho(x))/(t^2 - x^2) dt      (p.v. int_0^inf dt/(t^2-x^2) = 0).
Usage: python3 check_expansion.py p h smin smax
"""
import sys
import numpy as np
from scipy.interpolate import CubicSpline
from scipy.integrate import quad
from solve_curve import continuation

p, h, smin, smax = map(float, sys.argv[1:5])
s, x, u, v, L, res, it, w = continuation(p, h, smin, smax)
W = CubicSpline(s, w)
rho = lambda t: 2 * np.arctan(np.exp(W(np.log(t)))) if t > x[0] else np.pi
xm = x[-1]
c1 = 2 / np.pi * quad(rho, 1e-12, 30, limit=400, points=[0.01, 0.1, 1, 5, 10])[0]
c3 = 2 / np.pi * quad(lambda t: t * t * rho(t), 1e-12, 35, limit=400, points=[0.1, 1, 5, 10, 20])[0]
print(f"p={p}: L={L:.10f}, c_1={c1:.8f}, c_3=(1/pi)int t^2 rho={c3:.6f}")
for X in (2.0, 4.0, 6.0, 8.0, 10.0, 12.0):
    r0 = rho(X)
    f = lambda t: (rho(t) - r0) / (t * t - X * X)
    I = quad(f, 1e-12, X - 1e-6, limit=400)[0] + quad(f, X + 1e-6, 40, limit=400)[0] - r0 * quad(lambda t: 1 / (t * t - X * X), 40, np.inf)[0]
    U = -2 * X / np.pi * I
    print(f"  x={X:5.1f}: u-x={U:.8f}  c_1/x={c1/X:.8f}  c_1/x+c_3/x^3={c1/X+c3/X**3:.8f}   rho/((2/L)x^p e^-x)={r0/(2/L*X**p*np.exp(-X)):.6f}   L sin(rho) sinh(u)/x^p={L*np.sin(r0)*np.sinh(X+U)/X**p:.8f}")

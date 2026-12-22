# Curated by Paata Ivanisvili
"""Audit check of the constant 4/(8-e) from the side of strategies (independent of the supersolution and of the averaging argument).

In the limit problem let sigma = w/(Qm) perform a diffusion on (0,1) under the measure weighted by |phi| (small steps sigma -> sigma +- D, |phi| -> |phi|(1 +- xi),
xi = beta(sigma) D), and let every arrival at sigma = 1 be followed by the jump phi -> 0 / phi -> 2 phi, sigma -> sigma_0.  Per step the gain is |D||xi| and log|phi|
grows by xi^2/2; the jump gains 1-sigma_0 and log|phi| grows by log 2.  The growth rate of the strategy is
      r = (E int |beta| dt + 1 - sigma_0) / (E int beta^2/2 dt + log 2)      (one cycle, dt = D^2).
For beta = 1/sigma on (0,a), beta = -1/(b-sigma) on (a,1) the integrals are elementary.  max r should be 4/(8-e), attained at a = theta*, b = 2 theta*, sigma_0 = theta*/2.
Then beta is perturbed at random (piecewise constant factor, ODE solved by quadrature): r must not increase.
"""
import math
import numpy as np
from scipy.optimize import minimize

T = 4 / (8 - math.e)


def r_closed(a, b, s0):
    J = 1 / (b - 1) - 1 / (b - a)
    gain = (a - s0) + 2 * (b - a) ** 2 * J - (1 - a) + (1 - s0)
    cost = math.log(a / s0) + (b - a) ** 2 / a * J + (b - a) * J - math.log((b - a) / (b - 1)) + math.log(2)
    return gain / cost


print("r at a = theta*, b = 2 theta*, sigma_0 = theta*/2: %.10f;  4/(8-e) = %.10f" % (r_closed(T, 2 * T, T / 2), T))
best = max((minimize(lambda z: -r_closed(*z) if 0 < z[2] < z[0] < 1 and z[1] > 1.0001 else 1, x0, method="Nelder-Mead", options={"xatol": 1e-11, "fatol": 1e-14, "maxiter": 4000})
            for x0 in ([0.7, 1.4, 0.3], [0.8, 1.8, 0.5], [0.6, 1.2, 0.2])), key=lambda q: -q.fun)
print("maximum over (a,b,sigma_0): %.10f at a = %.6f, b = %.6f, sigma_0 = %.6f  (theta* = %.6f, 2 theta* = %.6f, theta*/2 = %.6f)" % ((-best.fun,) + tuple(best.x) + (T, 2 * T, T / 2)))


def r_num(beta, g, s0):
    """general beta on the grid g (midpoints), entrance at 0 like 1/sigma"""
    d = g[1] - g[0]
    lh = np.cumsum(beta * d) - beta * d / 2; h2 = np.exp(2 * (lh - lh[-1]))
    A = np.cumsum(np.abs(beta) * h2 * d) - np.abs(beta) * h2 * d / 2; E = np.cumsum(0.5 * beta ** 2 * h2 * d) - 0.25 * beta ** 2 * h2 * d
    m = g > s0
    return ((2 * A / h2)[m].sum() * d + 1 - s0) / ((2 * E / h2)[m].sum() * d + math.log(2))


n = 40000; g = (np.arange(n) + 0.5) / n
opt = np.where(g < T, 1 / g, -1 / (2 * T - g)); r0 = r_num(opt, g, T / 2)
print("quadrature for the optimal beta: %.6f" % r0)
rng = np.random.default_rng(1); worst = -1
for _ in range(3000):
    f = np.interp(g, np.linspace(0, 1, 9), 1 + rng.normal(size=9) * 10 ** rng.uniform(-2, 0)); f[g < 0.02] = 1
    sh = rng.normal() * 0.1 if rng.random() < 0.5 else 0
    b = np.where(g < T + sh, 1 / g, -1 / (2 * T - g)) * f
    worst = max(worst, r_num(b, g, min(max(T / 2 + 0.1 * rng.normal(), 0.05), 0.95)) - r0)
print("3000 random perturbations of beta, of the switching point and of sigma_0: largest increase of r = %.2e (claim <= 0 up to quadrature)" % worst)

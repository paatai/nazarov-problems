# Curated by Paata Ivanisvili
"""Floating-point check of Proposition 3 of constructor_A3.md (not used in the proof): spheroids in R^6 with the semi-axes (A,1,1,1,1,1) satisfy
dS_K = C A_K^7 du in every position.  M(a) is defined by equality in (H) along the curve a -> x(a) of the body, gamma = 0, for several P."""
import numpy as np
from math import *
n = 6; t = (np.arange(400000) + .5) / 400000 * pi; W = np.sin(t) ** (n - 2); W /= W.sum(); E = lambda f: float(W @ f); c, s = np.cos(t), np.sin(t)
kap = lambda k: pi ** (k / 2) / gamma(k / 2 + 1)
for A in (1.1, 1.3, 1.7, 2.5, .8, .5):
    rho = (c ** 2 / A ** 2 + s ** 2) ** -.5; h = np.sqrt(A ** 2 * c ** 2 + s ** 2); f = E(rho ** (n - 1)) ** (-1 / (n - 1)); rho *= f; h *= f
    a = A * f ** (n - 1) / (h / f); assert abs(E(a) - 1) < 1e-6                              # section function kappa_{n-1} |det T| / |T^t u|, normalised
    T = (1 - A ** -2) * c * s * (rho / f) ** 2; sec = np.sqrt(1 + T * T); N = E(rho ** n); v = N ** ((n - 1) / n); s0 = N ** (1 / n); x = h / s0; assert abs(E(x ** -n) - 1) < 1e-6
    for nm, P in (("P = 0", lambda x: 0 * x), ("P = 3 (1-x)_+^2", lambda x: 3 * np.maximum(1 - x, 0) ** 2), ("P = (1-x)^2/(2x)", lambda x: (1 - x) ** 2 / (2 * x))):
        M = a ** (n + 1) * (1 - x + P(x)) + (1 - x ** -n) / n; L = 1 + E(rho ** (n - 1) * (sec - 1 + sec * P(rho / sec / s0))); R = v * (1 + E(M)); print("A = %.1f, %-18s left %.6f  right %.6f  %s" % (A, nm, L, R, "ok" if L <= R * (1 + 1e-9) else "VIOLATED"))

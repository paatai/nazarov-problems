# Curated by Paata Ivanisvili
"""Lemma 8, limit Q -> infinity: beyond y = sqrt(h) only the slope of the child remains, and the ratio
-U_y/(theta_1 e^{-y}) is at least the minimum over y >= sqrt(h) of E[e^{-|y+g|} sgn(y+g)]/e^{-y}  (g standard Gaussian; the factor
e^{-h}/N(y) tends to 1).  This explains why the column 'Lemma 8' of check_lemmas.txt falls below 1 for h = 1.4: the limit is positive."""
from math import erf, exp, sqrt
import numpy as np


def Phi(x):
    return 0.5 * (1 + erf(x / sqrt(2)))


def f(y):
    return exp(y) * (exp(-y + 0.5) * Phi(y - 1) - exp(y + 0.5) * Phi(-y - 1))


for h in (1.4, 2.0, 2.6):
    y = np.linspace(sqrt(h), 9, 4000)
    v = [f(t) for t in y]
    print("h = %.1f: minimum %.3f at y = %.2f" % (h, min(v), y[int(np.argmin(v))]))

# Curated by Paata Ivanisvili
"""Theorem 3(a): density g(x) = (m/(pi|x|)) exp(p.v. int d(t)dt/(t-x)), d = xi - 1_(0,inf), for step functions xi.
Checks (1) int g = m when xi never jumps from 0 to 1, (2) int g < m when it does (an atom), (3) p.v. = 0 on E."""
import numpy as np

def build(steps):                      # steps: list of (left, right, value), value 0 left of all, 1 right of all
    lo, hi = steps[0][0], steps[-1][1]
    return lo, hi, steps

def logabs(x, steps):                  # log |f(x+i0)| for m=1: -log|x| + p.v. int d(t)dt/(t-x)
    lo, hi, st = build(steps)
    s = -np.log(abs(x))
    def I(a, b): return np.log(abs((b - x) / (a - x)))
    for a, b, v in st: s = s + v * I(a, b)
    # xi = 1 on (hi, B), minus the indicator of (0, B), B -> infinity
    s = s + (-np.log(abs(hi - x)) + np.log(abs(x)))
    return s

def mass(steps, n=4000):
    th = (np.arange(n) + .5) * np.pi / n
    tot = 0
    for a, b, v in steps:
        if v == .5:
            x = (a + b) / 2 + (b - a) / 2 * np.cos(th)
            tot += np.sum(np.exp(logabs(x, steps)) * (b - a) / 2 * np.sin(th)) * np.pi / n / np.pi
    return tot

def pv(x0, steps, n=4000):             # Cauchy transform of g at x0+-i0, mean value, via distance y -> 0
    th = (np.arange(200 * n) + .5) * np.pi / (200 * n)
    out = 0
    for a, b, v in steps:
        if v == .5:
            x = (a + b) / 2 + (b - a) / 2 * np.cos(th)
            w = np.exp(logabs(x, steps)) * (b - a) / 2 * np.sin(th) * np.pi / len(th) / np.pi
            y = 1e-3
            out += np.sum(w * (x0 - x) / ((x0 - x) ** 2 + y * y))
    return out

good = [(-2, -1, .5), (-1, -.4, 1), (-.4, .3, 0), (.3, .9, .5), (.9, 1.5, 0), (1.5, 2.5, .5)]
bad = [(-2, -1, .5), (-1, -.4, 0), (-.4, .3, 1), (.3, .9, .5), (.9, 1.5, 0), (1.5, 2.5, .5)]
print('mass, no jump 0->1 (expected 1):', mass(good))
print('mass, one jump 0->1 (expected < 1):', mass(bad))
print('principal values on E (expected 0):', [round(pv(x, good), 4) for x in (-1.5, .6, 2.0)])

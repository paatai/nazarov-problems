# Curated by Paata Ivanisvili
"""Numerical evidence for Proposition 15: minimize E(V) = int (V''^2/2 + 5/4 V^2 V'' + 5/8 V^4) over int V^4 = 1.
Discretized on an interval with clamped ends; local optimization from many random starts."""
import numpy as np
from scipy.optimize import minimize

rng = np.random.default_rng(0)
N, L = 240, 24.0
h = L / N


def parts(v):
    w = np.concatenate([[0, 0], v, [0, 0]])
    d2 = (w[2:] - 2 * w[1:-1] + w[:-2]) / h ** 2
    u = w[1:-1]
    a, b, c = np.sum(d2 ** 2) * h, np.sum(u ** 2 * d2) * h, np.sum(u ** 4) * h
    return a, b, c, d2, u


def f(v):
    a, b, c, d2, u = parts(v)
    E = a / 2 + 1.25 * b + 0.625 * c
    g = np.zeros(len(u) + 2)
    r = d2 * h + 1.25 * u ** 2 * h
    g[2:] += r / h ** 2
    g[1:-1] += -2 * r / h ** 2
    g[:-2] += r / h ** 2
    g[1:-1] += 2.5 * u * d2 * h + 2.5 * u ** 3 * h
    gc = np.zeros_like(g)
    gc[1:-1] = 4 * u ** 3 * h
    R = E / c
    G = (g - R * gc) / c
    return R, G[2:-2]


best = []
x = np.linspace(-L / 2, L / 2, N)
for k in range(40):
    v = np.zeros(N)
    for _ in range(rng.integers(1, 6)):
        v += rng.normal() * 3 * np.exp(-((x - rng.uniform(-8, 8)) / rng.uniform(0.4, 4)) ** 2)
    r = minimize(f, v, jac=True, method="L-BFGS-B", options={"maxiter": 4000, "maxfun": 6000})
    a, b, c, _, _ = parts(r.x)
    best.append((r.fun, -b / np.sqrt(a * c)))
best.sort()
print("smallest E/int V^4 found:", [round(t[0], 5) for t in best[:6]])
print("corresponding -int V^2 V'' / (|V''|_2 |V^2|_2):", [round(t[1], 5) for t in best[:6]], " (critical value 2/sqrt5 = %.5f)" % (2 / 5 ** 0.5))

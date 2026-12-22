# Curated by Paata Ivanisvili
"""Numerical search (evidence only) for the largest ratio |F|_2/|G|_2 in the flat model, radial case.

Phi convex and radial, Phi' = psi >= 0 nondecreasing, psi(r) = r for r >= R;  F = r^2/2 - Phi + const with F = 0 for r >= R.
Delta G = 1 - det D^2 Phi gives F' = r - psi, G' = (r^2 - psi^2)/(2r).  The isolated facet (psi = 0 for r < R) has the ratio 2.
"""
import numpy as np
from scipy.optimize import minimize

R, n = 1.0, 160
r = (np.arange(n) + 0.5) * R / n
dr = R / n


def ratio_grad(x):
    e = np.exp(x - x.max())
    s = e.sum()
    psi = R * np.cumsum(e)[:n] / s                       # the last weight is a jump at r = R
    F1, G1 = r - psi, (r * r - psi * psi) / (2 * r)
    tail = lambda h: -(np.cumsum(h[::-1])[::-1] - h / 2) * dr
    F, G = tail(F1), tail(G1)
    a, b = (F * F * r).sum() * dr, (G * G * r).sum() * dr
    # derivative of log(a/b)/2 with respect to F1, G1, then psi, then x
    back = lambda h: -(np.cumsum(h) - h / 2) * dr
    dF1, dG1 = back(F * r * dr) / a, back(G * r * dr) / b
    dpsi = -dF1 + dG1 * psi / r
    c = np.append(np.cumsum(dpsi[::-1])[::-1], 0.0) * R / s
    g = e * (c - (c * e).sum() / s)
    return -0.5 * np.log(a / b), -g


rng = np.random.default_rng(0)
best = (0, None)
for trial in range(60):
    x0 = rng.normal(size=n + 1) * rng.choice([0.1, 1, 3, 6])
    if trial % 3 == 0:
        x0[-1] += 6                                       # start near the isolated facet
    if trial % 3 == 1:
        x0[: rng.integers(1, 40)] += 4
    res = minimize(ratio_grad, x0, jac=True, method="L-BFGS-B", options=dict(maxiter=4000))
    v = np.exp(-res.fun)
    if v > best[0]:
        best = (v, res.x)
e = np.exp(best[1] - best[1].max())
psi = R * np.cumsum(e)[:n] / e.sum()
print("largest ratio found: %.4f" % best[0])
print("psi at r = 0.05, 0.15, ..., 0.95:", np.round(np.interp(np.arange(0.05, 1, 0.1), r, psi), 3))

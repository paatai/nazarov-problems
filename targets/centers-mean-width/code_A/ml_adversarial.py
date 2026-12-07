"""Adversarial test of the missing lemma ML on prismatoids in R^3: minimize slack = c_x - (p/2 - 1/6)."""
import numpy as np
from scipy.optimize import differential_evolution
from prism_test import evaluate, box

def slack_box(z):
    l0x, l0y, l1x, l1y, th0, th1, tx, ty = z
    sx, cx, p = evaluate(box(np.exp(l0x), np.exp(l0y), th0), box(np.exp(l1x), np.exp(l1y), th1, tx, ty))
    return cx - (p / 2 - 1 / 6)

def tri(z):
    return np.array([[np.sinh(z[0]), np.sinh(z[1])], [np.sinh(z[2]), np.sinh(z[3])], [np.sinh(z[4]), np.sinh(z[5])]])

def slack_tri(z):
    sx, cx, p = evaluate(tri(z[:6]), tri(z[6:]))
    return cx - (p / 2 - 1 / 6) if np.isfinite(cx) else 1.0

def slack_tri_seg(z):
    P1 = np.array([[np.sinh(z[6]), np.sinh(z[7])], [np.sinh(z[8]), np.sinh(z[9])]])
    sx, cx, p = evaluate(tri(z[:6]), P1)
    return cx - (p / 2 - 1 / 6) if np.isfinite(cx) else 1.0

r = differential_evolution(slack_box, [(-3, 14)] * 4 + [(0, np.pi)] * 2 + [(-50, 50)] * 2, seed=1, maxiter=300, popsize=30, tol=1e-12)
print(f"box/box: min ML slack = {r.fun:.6f}")
r = differential_evolution(slack_tri, [(-12, 12)] * 12, seed=2, maxiter=300, popsize=25, tol=1e-12)
print(f"triangle/triangle: min ML slack = {r.fun:.6f}")
r = differential_evolution(slack_tri_seg, [(-12, 12)] * 10, seed=3, maxiter=300, popsize=25, tol=1e-12)
print(f"triangle/segment: min ML slack = {r.fun:.6f}")

"""Evidence for the boundary-centroid lemma (constructor_A.md, Section 7): c_bd,x >= T/(2(d-1)) = T/4 in R^3.

Random polytopes (T from peak_test.peak_data) and an adversarial search over prismatoids conv(P0 x {0}, P1 x {1})
with P0, P1 rotated boxes; for prismatoids T = 1 as soon as some width of P1 exceeds the width of P0.
"""
import numpy as np
from scipy.optimize import differential_evolution
from scipy.spatial import ConvexHull
from poly3 import boundary_centroid
from peak_test import peak_data, widths

rng = np.random.default_rng(11)


def random_polytopes(trials):
    worst = np.inf
    for _ in range(trials):
        P = rng.normal(size=(rng.integers(5, 12), 3)) * np.exp(rng.uniform(-3, 3, size=3))
        P = P[ConvexHull(P).vertices]
        P[:, 0] = (P[:, 0] - P[:, 0].min()) / (P[:, 0].max() - P[:, 0].min())
        cb, _ = boundary_centroid(P)
        T, _ = peak_data(P)
        worst = min(worst, cb[0] - T / 4)
    return worst


def rect(lx, ly, th, tx=0.0, ty=0.0):
    R = np.array([[np.cos(th), -np.sin(th)], [np.sin(th), np.cos(th)]])
    C = np.array([[1, 1], [1, -1], [-1, -1], [-1, 1]]) * np.array([lx, ly])
    return C @ R.T + np.array([tx, ty])


U = np.stack([np.cos(np.linspace(0, np.pi, 721)), np.sin(np.linspace(0, np.pi, 721))], 1)


def slack(z):
    P0 = rect(np.exp(z[0]), np.exp(z[1]), z[4])
    P1 = rect(np.exp(z[2]), np.exp(z[3]) * 1e-6 if z[7] > 0 else np.exp(z[3]), z[5], z[6], 0.0)
    if np.max(widths(P1, U) - widths(P0, U)) <= 0:
        return 1.0
    P = np.vstack([np.c_[np.zeros(4), P0], np.c_[np.ones(4), P1]])
    try:
        cb, _ = boundary_centroid(P)
    except Exception:
        return 1.0
    return cb[0] - 0.25


if __name__ == "__main__":
    print(f"random polytopes in R^3: min(c_bd,x - T/4) = {random_polytopes(150):.6f}")
    r = differential_evolution(slack, [(-4, 12)] * 4 + [(0, np.pi)] * 2 + [(-30, 30), (-1, 1)],
                               seed=5, maxiter=200, popsize=25, tol=1e-12)
    print(f"prismatoids (rotated rectangles / segments): min(c_bd,x - 1/4) = {r.fun:.6f} at {np.round(r.x, 3)}")

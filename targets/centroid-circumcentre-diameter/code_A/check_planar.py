# Curated by Paata Ivanisvili
"""Numerical test (evidence only) of the table of M: random convex polygons Q with I in Q in D(kappa), compared with the tabulated upper bounds.  Needs table.bin."""
import numpy as np
from scipy.spatial import ConvexHull
NK = 3601; U = np.fromfile("table.bin", count=91 * NK).reshape(91, NK); rng = np.random.default_rng(3); worst = -9; close = 9
for t in range(60000):
    kap = rng.uniform(-0.6, 2.5) if rng.random() < .5 else rng.uniform(-0.2, 0.3); R = np.sqrt(1 + kap * kap); pm = np.arccos(-kap / R); th = rng.uniform(0, np.pi / 2)
    if rng.random() < .7:                                   # hull of I and an arc
        a, b = np.sort(np.clip(th + rng.normal(size=2) * .7, -pm, pm)); f = np.linspace(a, b, 40); X = np.c_[R * np.sin(f), kap + R * np.cos(f)]
    else:
        f = rng.uniform(-pm, pm, rng.integers(1, 7)); X = np.c_[R * np.sin(f), kap + R * np.cos(f)] * rng.uniform(.3, 1, (len(f), 1))
        X = X[(X[:, 1] >= 0) & ((X ** 2).sum(1) <= 1 + 2 * kap * X[:, 1] + 1e-12)]
    P = np.vstack([[-1, 0], [1, 0], X]); P = P[P[:, 1] >= -1e-15]
    if len(P) < 3 or P[:, 1].max() < 1e-3: continue
    H = P[ConvexHull(P).vertices]; A, B, C = H[:1], H[1:-1], H[2:]; ar = np.abs((B[:, 0] - A[:, 0]) * (C[:, 1] - A[:, 1]) - (B[:, 1] - A[:, 1]) * (C[:, 0] - A[:, 0])) / 2
    s = np.stack([np.broadcast_to(A[:, 0], len(B)), B[:, 0], C[:, 0]], 1); r = np.stack([np.broadcast_to(A[:, 1], len(B)), B[:, 1], C[:, 1]], 1)
    m = (ar * r.sum(1) / 3).sum(); sr = (ar * (s.sum(1) * r.sum(1) + (s * r).sum(1)) / 12).sum() / m; rr = (ar * (r.sum(1) ** 2 + (r * r).sum(1)) / 12).sum() / m
    val = np.sin(th) * sr + np.cos(th) * rr; j = int(np.ceil((kap + .6) * 1000)); i = int(np.degrees(th)); up = max(U[i, j], U[min(i + 1, 90), j]) / np.cos(np.radians(.5)); worst = max(worst, val - up)
print("largest value of (v_e sbar + tau rbar) - bound over 60000 random polygons: %.2e (must be <= 0)" % worst)

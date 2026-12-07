"""Adversarial hill-climbing (evidence only): try to push s_1 - c_1, s_1 - b_1 above the claimed
suprema (1/2 in the plane; 2/3 for s-c in R^3). Multi-scale vertex parametrization
y = sign(b)(exp|b| - 1) so that degenerate extremal shapes are reachable."""
import os
os.environ.setdefault("OMP_NUM_THREADS", "1")
os.environ.setdefault("OPENBLAS_NUM_THREADS", "1")
import numpy as np
from scipy.spatial import ConvexHull
import check2d as c2
import check3d as c3

rng = np.random.default_rng(99)


def ms(b):
    return np.sign(b) * np.expm1(np.minimum(np.abs(b), 30))


def f2(par, which):
    P = ms(par.reshape(-1, 2))
    a, b = P[:, 0].min(), P[:, 0].max()
    if b - a < 1e-300:
        return -1
    P = (P - [a, 0]) / (b - a)
    try:
        V = c2.polygon(P)
    except Exception:
        return -1
    s = c2.steiner(V)
    o = c2.centroid(V) if which == "c" else c2.bcentroid(V)
    return s[0] - o[0]


def f3(par):
    P = ms(par.reshape(-1, 3))
    a, b = P[:, 0].min(), P[:, 0].max()
    P = (P - [a, 0, 0]) / (b - a)
    try:
        h = ConvexHull(P)
        P = P[h.vertices]
        h = ConvexHull(P)
        return c3.steiner3(P, h)[0] - c3.centroid3(P, h)[0]
    except Exception:
        return -1


def climb(f, dim, iters, restarts):
    best_all = -1
    for r in range(restarts):
        x = rng.normal(size=dim) * 3
        fx = f(x)
        step = 1.0
        for k in range(iters):
            y = x + step * rng.normal(size=dim) * (rng.uniform() < 0.5 or 0.1)
            fy = f(y)
            if fy > fx:
                x, fx = y, fy
                step *= 1.2
            else:
                step = max(step * 0.98, 1e-3)
        best_all = max(best_all, fx)
        print(f"   restart {r}: {fx:.6f}")
    return best_all


print("2D, s1-c1 (claim sup 1/2, not attained):")
print(" best", climb(lambda p: f2(p, "c"), 12, 4000, 4))
print("2D, s1-b1 (claim sup 1/2, not attained):")
print(" best", climb(lambda p: f2(p, "b"), 12, 4000, 4))
print("3D, s1-c1 (claim sup 2/3, not attained):")
print(" best", climb(f3, 24, 2500, 3))

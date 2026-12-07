"""Evidence for remark 8.3 (not one of the claims): in R^3, test the conjectural analogue of Lemma 3,
c(dK)_1 >= T/4, on random polytopes and by hill-climbing; and hill-climb s_1 - c(dK)_1 (lower bound 3/4)."""
import os
os.environ.setdefault("OMP_NUM_THREADS", "1")
os.environ.setdefault("OPENBLAS_NUM_THREADS", "1")
import numpy as np
from scipy.spatial import ConvexHull
from check3d import steiner3, bcentroid3, peak_T

rng = np.random.default_rng(2024)


def ms(b):
    return np.sign(b) * np.expm1(np.minimum(np.abs(b), 25))


def prep(par):
    P = ms(par.reshape(-1, 3))
    a, b = P[:, 0].min(), P[:, 0].max()
    P = (P - [a, 0, 0]) / (b - a)
    h = ConvexHull(P)
    P = P[h.vertices]
    return P, ConvexHull(P)


def gap(par):  # b_1 - T/4 (conjecture: >= 0)
    try:
        P, h = prep(par)
        return bcentroid3(P, h)[0] - peak_T(P, h, nv=180) / 4
    except Exception:
        return 1e9


def sb(par):
    try:
        P, h = prep(par)
        return steiner3(P, h)[0] - bcentroid3(P, h)[0]
    except Exception:
        return -1


def climb(f, dim, iters, restarts, sign):
    best = None
    for r in range(restarts):
        x = rng.normal(size=dim) * 3
        fx = sign * f(x)
        step = 1.0
        for k in range(iters):
            y = x + step * rng.normal(size=dim)
            fy = sign * f(y)
            if fy > fx:
                x, fx, step = y, fy, step * 1.2
            else:
                step = max(step * 0.98, 1e-3)
        print(f"   restart {r}: {sign*fx:.6f}", flush=True)
        best = sign * fx if best is None else (max if sign > 0 else min)(best, sign * fx)
    return best


if __name__ == "__main__":
    print("hill-climb min of b1 - T/4 (8 vertices):")
    print(" best", climb(gap, 24, 700, 3, -1))
    print("hill-climb max of s1 - b1 (8 vertices; known lower bound for B_3: 3/4):")
    print(" best", climb(sb, 24, 2500, 3, +1))

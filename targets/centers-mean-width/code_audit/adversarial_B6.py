"""Adversarial search against Theorem B6 in R^3: maximize s_x - c_x, s_x - (1+T)/2, T/3 - c_x over
convex hulls of N points with free logarithmic scales in the y and z directions (Nelder-Mead restarts)."""
import os
os.environ["OMP_NUM_THREADS"] = "1"
os.environ["OPENBLAS_NUM_THREADS"] = "1"
import sys
import numpy as np
from scipy.optimize import minimize
from poly3_audit import Poly3, normalize_e1

rng = np.random.default_rng(int(sys.argv[2]) if len(sys.argv) > 2 else 1)
N = int(sys.argv[1]) if len(sys.argv) > 1 else 8


def build(z):
    X = z[:3 * N].reshape(N, 3)
    a, b = z[3 * N], z[3 * N + 1]
    P = np.column_stack([X[:, 0], np.exp(a) * X[:, 1], np.exp(b) * X[:, 2]])
    return normalize_e1(P)


def quantities(z):
    P = build(z)
    K = Poly3(P)
    s, _ = K.steiner()
    c, _ = K.centroid()
    return K, s, c


def obj_sc(z):
    try:
        K, s, c = quantities(z)
        return -(s[0] - c[0])
    except Exception:
        return 1.0


def obj_refined_s(z):
    try:
        K, s, c = quantities(z)
        return -(s[0] - (1 + K.peak_time()) / 2)
    except Exception:
        return 1.0


def obj_refined_c(z):
    try:
        K, s, c = quantities(z)
        return -(K.peak_time() / 3 - c[0])
    except Exception:
        return 1.0


def run(obj, name, restarts=6, iters=4000):
    best = -1e9
    bestz = None
    for r in range(restarts):
        z0 = np.concatenate([rng.normal(size=3 * N), rng.uniform(-4, 4, size=2)])
        res = minimize(obj, z0, method="Nelder-Mead", options=dict(maxiter=iters, maxfev=iters, xatol=1e-9, fatol=1e-12))
        res = minimize(obj, res.x, method="Nelder-Mead", options=dict(maxiter=iters, maxfev=iters, xatol=1e-10, fatol=1e-13))
        val = -res.fun
        if val > best:
            best, bestz = val, res.x
    print("%s: best value %.6f (N=%d)" % (name, best, N))
    return best, bestz


if __name__ == "__main__":
    b1, z1 = run(obj_sc, "max s_x - c_x            [B6 claims < 2/3 = 0.666667]")
    K, s, c = quantities(z1)
    print("   at optimum: s_x=%.5f c_x=%.5f T=%.4f, log-scales (%.2f, %.2f)" % (s[0], c[0], K.peak_time(), z1[3 * N], z1[3 * N + 1]))
    run(obj_refined_s, "max s_x - (1+T)/2        [B6 Step 1 claims <= 0]")
    run(obj_refined_c, "max T/3 - c_x            [B6 Step 3 claims <= 0]")

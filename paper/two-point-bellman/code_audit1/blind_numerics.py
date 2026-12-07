"""Auditor-1 numerical sanity checks for the blind items (evidence only).

(1) Theorem B(a): max over f on {-1,1}^n with E f = 1/4 of E[f^2 - |grad f|^2 - K d(f)], K = 1, n = 2, 3, 4
    (random restarts + Nelder-Mead / L-BFGS on a smoothed objective is unnecessary: we use scipy minimize on the exact
    piecewise objective with many restarts). Expect sup = 0.
(2) Remark 3.3(1): min over mean-zero f of E|grad f|^2 / E f_+^2 on n = 2, 3, 4; expect a value in [4/3, 8/5].
(3) Remark 3.3(2): 0 <= phi(t) - (5/4) t_+^2 <= 5/8 on a grid.
"""
import itertools
import numpy as np
from scipy.optimize import minimize

rng = np.random.default_rng(1)


def cube(n):
    return np.array(list(itertools.product([1, -1], repeat=n)), dtype=float)


def flips(n):
    pts = cube(n)
    idx = {tuple(p): i for i, p in enumerate(pts)}
    perm = []
    for j in range(n):
        q = pts.copy()
        q[:, j] *= -1
        perm.append(np.array([idx[tuple(r)] for r in q]))
    return perm


def grad2(f, perm):
    return sum((0.5 * (f - f[p])) ** 2 for p in perm)


def dist01(t):
    return np.minimum(np.abs(t), np.abs(t - 1))


def thmB(n, K=1.0, restarts=300):
    perm = flips(n)
    N = 2 ** n
    best = -np.inf
    bestf = None

    def obj(z):
        f = z - z.mean() + 0.25
        return -np.mean(f ** 2 - grad2(f, perm) - K * dist01(f))

    for _ in range(restarts):
        z0 = rng.choice([0.0, 1.0], size=N) + 0.3 * rng.standard_normal(N)
        r = minimize(obj, z0, method="Nelder-Mead", options={"maxiter": 20000, "xatol": 1e-10, "fatol": 1e-12})
        if -r.fun > best:
            best = -r.fun
            bestf = r.x - r.x.mean() + 0.25
    return best, bestf


def cstar(n, restarts=300):
    perm = flips(n)
    N = 2 ** n

    def obj(z):
        f = z - z.mean()
        fp = np.mean(np.maximum(f, 0) ** 2)
        if fp < 1e-12:
            return 1e6
        return np.mean(grad2(f, perm)) / fp

    best = np.inf
    bestf = None
    for _ in range(restarts):
        r = minimize(obj, rng.standard_normal(N), method="Nelder-Mead",
                     options={"maxiter": 40000, "xatol": 1e-11, "fatol": 1e-13})
        if r.fun < best:
            best = r.fun
            bestf = r.x - r.x.mean()
    return best, bestf


if __name__ == "__main__":
    for n in (2, 3, 4):
        b, f = thmB(n, restarts=200 if n < 4 else 60)
        print(f"Theorem B, K=1, n={n}: max E[O_K] over E f = 1/4 ~ {b:.3e}; argmax rounded {np.round(f, 3)}")
    for n in (2, 3, 4):
        c, f = cstar(n, restarts=200 if n < 4 else 60)
        print(f"c*: n={n}: min ratio ~ {c:.6f}  (4/3 = {4/3:.6f}, 8/5 = 1.6)")
    t = np.linspace(-50, 50, 200001)
    phi = 5 / 16 * (t + np.sqrt(t ** 2 + 1)) ** 2
    g = phi - 1.25 * np.maximum(t, 0) ** 2
    print(f"phi - (5/4)t_+^2 on [-50,50]: min {g.min():.6e}, max {g.max():.9f} (5/8 = 0.625)")

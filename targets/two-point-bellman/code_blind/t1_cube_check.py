"""Numerical sanity checks for T1(i) (evidence only).

Cube {-1,1}^n, d_j f(x) = (f(x) - f(S_j x))/2, E uniform.
Checks, by multistart local optimisation over f in R^{2^n}:
  (a) A_n := sup_{Ef=1} [ (5/4) E f_+^2 - E|grad f|^2 ]   (proved bound: <= 2; claimed: <= 3)
  (b) r_n := inf_{Ef=0} E|grad f|^2 / E f_+^2              (proved bound: >= 4/3 > 5/4)
  (c) B_n := sup_{Ef=-1} [ (5/4) E f_+^2 - E|grad f|^2 ]  (proved bound: <= 0; claimed: <= 1/2)
"""
import os
os.environ.setdefault("OMP_NUM_THREADS", "2")
os.environ.setdefault("OPENBLAS_NUM_THREADS", "2")
import numpy as np
from scipy.optimize import minimize

rng = np.random.default_rng(12345)


def flips(n):
    idx = np.arange(2 ** n)
    return [idx ^ (1 << j) for j in range(n)]


def energy_and_grad(f, F):
    N = f.size
    e = 0.0
    g = np.zeros_like(f)
    for Fj in F:
        d = 0.5 * (f - f[Fj])
        e += np.dot(d, d)
        g += d  # d/df of sum_x d(x)^2 : each pair counted twice -> 2*d*(1/2)*2 = 2d ; scaled below
    return e / N, 2.0 * g / N


def obj_mu(v, mu, F, c=1.25):
    # f = mu + v - mean(v)  (so E f = mu exactly)
    N = v.size
    f = mu + v - v.mean()
    fp = np.maximum(f, 0.0)
    val = c * np.dot(fp, fp) / N
    e, ge = energy_and_grad(f, F)
    J = val - e
    gf = c * 2.0 * fp / N - ge
    gv = gf - gf.mean()
    return -J, -gv


def ratio_mean0(v, F):
    N = v.size
    f = v - v.mean()
    fp = np.maximum(f, 0.0)
    a = np.dot(fp, fp) / N
    if a < 1e-14:
        return 1e6, np.zeros_like(v)
    e, ge = energy_and_grad(f, F)
    R = e / a
    gf = (ge - R * 2.0 * fp / N) / a
    return R, gf - gf.mean()


def run(n, restarts):
    F = flips(n)
    N = 2 ** n
    best_A, best_B, best_r = -np.inf, -np.inf, np.inf
    for _ in range(restarts):
        scale = rng.choice([0.3, 1.0, 3.0])
        v0 = scale * rng.standard_normal(N)
        if rng.random() < 0.3:  # sparse spikes (small-support positive part)
            v0 = np.zeros(N)
            k = rng.integers(1, max(2, N // 4) + 1)
            v0[rng.choice(N, k, replace=False)] = scale * 5 * rng.random(k)
        r = minimize(obj_mu, v0, args=(1.0, F), jac=True, method="L-BFGS-B")
        best_A = max(best_A, -r.fun)
        r = minimize(obj_mu, v0, args=(-1.0, F), jac=True, method="L-BFGS-B")
        best_B = max(best_B, -r.fun)
        r = minimize(ratio_mean0, v0, args=(F,), jac=True, method="L-BFGS-B")
        best_r = min(best_r, r.fun)
    return best_A, best_B, best_r


if __name__ == "__main__":
    print("n  sup_{Ef=1}[5/4Ef+^2-E|grad f|^2]  sup_{Ef=-1}[...]  inf_{Ef=0} E|grad f|^2/Ef+^2")
    for n, R in [(1, 200), (2, 200), (3, 200), (4, 150), (5, 100), (6, 60)]:
        A, B, r = run(n, R)
        print(f"{n}  {A:.6f}  {B:.3e}  {r:.6f}")
    print("bounds proved in blind_reconstruction.md: A <= 2, B <= 0, r >= 4/3 = 1.333333")

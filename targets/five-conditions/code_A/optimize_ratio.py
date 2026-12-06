"""Numerical exploration: maximize C_target / max(other four constants) over weights on a depth-N dyadic tree.
Evidence only. Usage: python3 optimize_ratio.py TARGET N RESTARTS SEED
TARGET in {c11,c12,c13,t01,t02}; sups are over all dyadic J in [0,1) (I subset-or-equal J)."""
import sys
import numpy as onp
import autograd.numpy as np
from autograd import grad
from scipy.optimize import minimize
from dyadic import evaluate

KEYS = ["c11", "c12", "c13", "t01", "t02"]


def all_values(theta, N):
    n = 2 ** N
    v = np.exp(theta[:n]); w = np.exp(theta[n:])
    A = [None] * (N + 1); B = [None] * (N + 1)
    A[N], B[N] = v, w
    for k in range(N - 1, -1, -1):
        A[k] = 0.5 * (A[k + 1][0::2] + A[k + 1][1::2])
        B[k] = 0.5 * (B[k + 1][0::2] + B[k + 1][1::2])
    S2 = np.zeros(n); S3 = np.zeros(n); X = np.zeros(n); T1 = np.zeros(n); T2 = np.zeros(n)
    vals = {k: [] for k in KEYS}
    vals["c11"].append(A[N] * B[N])
    for k in range(N - 1, -1, -1):
        size = 2.0 ** (-k)
        a, b = A[k], B[k]
        dv = A[k + 1][0::2] - A[k + 1][1::2]
        dw = B[k + 1][0::2] - B[k + 1][1::2]
        adv = np.sqrt(dv * dv + 1e-300); adw = np.sqrt(dw * dw + 1e-300)
        S2 = dw * dw * a * size + S2[0::2] + S2[1::2]
        S3 = dv * dv * b * size + S3[0::2] + S3[1::2]
        Xn = adv * adw * size + X[0::2] + X[1::2]
        f = adv * adw / a
        g = adv * adw / b
        T1 = f * (2 * Xn - f * a * size) + T1[0::2] + T1[1::2]
        T2 = g * (2 * Xn - g * b * size) + T2[0::2] + T2[1::2]
        X = Xn
        vals["c11"].append(a * b)
        vals["c12"].append(S2 / (size * b))
        vals["c13"].append(S3 / (size * a))
        vals["t01"].append(T1 / (size * b))
        vals["t02"].append(T2 / (size * a))
    return {k: np.concatenate(vals[k]) for k in KEYS}


def smax(z, tau):
    m = np.max(z)
    return m + tau * np.log(np.sum(np.exp((z - m) / tau)))


CONSTRAINTS = None


def constraints(target):
    return CONSTRAINTS if CONSTRAINTS else [k for k in KEYS if k != target]


def objective(theta, N, target, tau):
    vals = all_values(theta, N)
    top = smax(np.log(vals[target] + 1e-200), tau)
    others = np.concatenate([np.log(vals[k] + 1e-200) for k in constraints(target)])
    return -(top - smax(others, tau))


def hard_ratio(theta, N, target):
    n = 2 ** N
    s = evaluate(onp.exp(theta[:n]), onp.exp(theta[n:]))
    return s[target] / max(s[k] for k in constraints(target)), s


def run(target, N, restarts, seed):
    rng = onp.random.default_rng(seed)
    n = 2 ** N
    best = (-1, None, None)
    g = grad(objective)
    for r in range(restarts):
        theta = onp.clip(rng.normal(size=2 * n) * rng.uniform(0.3, 3.0), -20, 20)
        for tau in [0.5, 0.2, 0.08, 0.03]:
            res = minimize(objective, theta, args=(N, target, tau), jac=lambda t, *a: g(t, *a),
                           method="L-BFGS-B", bounds=[(-25, 25)] * (2 * n), options={"maxiter": 400})
            theta = res.x
        ratio, s = hard_ratio(theta, N, target)
        if ratio > best[0]:
            best = (ratio, theta.copy(), s)
    return best


if __name__ == "__main__":
    target = sys.argv[1]; N = int(sys.argv[2]); restarts = int(sys.argv[3]); seed = int(sys.argv[4])
    if len(sys.argv) > 5:
        CONSTRAINTS = sys.argv[5].split(",")
    ratio, theta, s = run(target, N, restarts, seed)
    print(f"target={target} vs {constraints(target)} N={N} best ratio={ratio:.4f}  sups="
          + ", ".join(f"{k}={s[k]:.4g}" for k in KEYS))
    onp.save(f"/tmp/fc_best_{target}_N{N}_s{seed}.npy", theta)

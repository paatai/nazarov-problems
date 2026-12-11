"""Large-p trend of the flat-face model infimum (evidence only).  Uses flatface_inf.ratio."""
import numpy as np
from scipy.optimize import minimize
from flatface_inf import ratio, v_from_theta


def staircase_theta(N, k, c, d):
    # k equal steps of ratio c spread over the N cells, otherwise flat
    th = np.full(N - 1, -25.0)
    pos = np.linspace(2, N - 2, k).astype(int)
    for q in pos:
        th[q - 1] = np.log(-np.log(c))
    return th


def run(lam, a, b, p, N, seed=1, nrand=6):
    beta = (1 - lam) / (2 + lam)
    d = beta / b
    rng = np.random.default_rng(seed)
    f = lambda th: ratio(v_from_theta(th), a, b, d, p)
    inits = [np.full(N - 1, -20.0)]
    for k in [1, 2, 3, 5]:
        for c in [0.5, 0.8, 0.9, 0.95]:
            inits.append(staircase_theta(N, k, c, d))
    for q in [0.3, 1.0, p / 4, p]:
        inits.append(np.full(N - 1, np.log(d / q)))
    for _ in range(nrand):
        inits.append(rng.normal(np.log(d), 2.5, N - 1))
    best = (np.inf, None)
    for th0 in inits:
        res = minimize(f, th0, method="L-BFGS-B", options={"maxiter": 300})
        if res.fun < best[0]:
            best = (res.fun, res.x)
    ind = f(np.full(N - 1, -30.0))
    return best, ind, d


if __name__ == "__main__":
    for lam, a, b in [(1 / 3, 4, 2), (0.5, 6, 2), (1 / 3, 8, 4)]:
        for p in [8.0, 16.0, 32.0]:
            N = 40 if b == 2 else 60
            best, ind, d = run(lam, a, b, p, N)
            v = v_from_theta(best[1])
            jumps = [(j, v[j - 1], v[j]) for j in range(1, len(v)) if v[j] < 0.97 * v[j - 1] and v[j - 1] > 1e-3]
            print(f"lam={lam:.3f} b={b} p={p:.0f}: indicator={ind:.4g} min={best[0]:.4g} "
                  f"min/ind={best[0]/ind:.4f}  p*min/((1+lam)/2)^p={p*best[0]/((1+lam)/2)**p:.4f}", flush=True)
            print("   main drops (cell, from, to):",
                  " ".join(f"({j},{x:.3g},{y:.3g})" for j, x, y in jumps[:8]), flush=True)

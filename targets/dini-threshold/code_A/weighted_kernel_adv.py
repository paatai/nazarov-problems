"""Adversarial search for large W(A, P0) (see weighted_kernel.py), A = diag(2^{-n}), n < N,
over real P0 with ||P0|| = gamma, started from gamma * (forward shift) + noise and from random points.
Prints the best ratio W / Wc, Wc = 1/(4(1-gamma)^2) (commuting value), for several N.
"""
import numpy as np
from scipy.linalg import solve_continuous_lyapunov
from scipy.optimize import minimize


def W(a, P0):
    N = len(a)
    Ainv = np.diag(1.0 / a)
    B = Ainv @ (np.eye(N) - P0)
    X0 = solve_continuous_lyapunov(B, Ainv @ Ainv)
    X1 = solve_continuous_lyapunov(B, X0)
    return np.linalg.norm(0.5 * (X1 + X1.T), 2)


def search(N, gamma, x0, iters):
    a = 2.0 ** (-np.arange(N))

    def f(x):
        M = x.reshape(N, N)
        P0 = gamma * M / np.linalg.norm(M, 2)
        try:
            return -W(a, P0)
        except Exception:  # noqa: BLE001
            return 0.0

    res = minimize(f, x0, method="L-BFGS-B", options={"maxiter": iters})
    M = res.x.reshape(N, N)
    return -res.fun, gamma * M / np.linalg.norm(M, 2)


def main():
    rng = np.random.default_rng(1)
    for gamma in [0.5, 0.9]:
        Wc = 1 / (4 * (1 - gamma) ** 2)
        for N in [6, 10, 14]:
            S = np.zeros((N, N))
            for n in range(N - 1):
                S[n + 1, n] = 1.0
            best = 0.0
            for trial in range(3):
                x0 = (S + 0.3 * rng.standard_normal((N, N))).ravel() if trial < 2 else rng.standard_normal(N * N)
                w, P = search(N, gamma, x0, 40)
                best = max(best, w)
            print(f"gamma={gamma} N={N}: best W/Wc = {best / Wc:.4f}", flush=True)


if __name__ == "__main__":
    main()

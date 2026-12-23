"""Numerical probe of the missing lemma (W) of constructor_A.md, section 6.3.

For A = diag(2^{-n}), n = 0..N-1, and a real P0 with ||P0|| = gamma, the kernel of
m(w) = (i w A + I - P0)^{-1} is K(s) = exp(-s B) A^{-1} for s > 0 (and 0 for s < 0),
B = A^{-1}(I - P0). We compute

    W(A, P0) = || Q ||,   Q = int_0^infty s K(s) K(s)^* ds,

via two Lyapunov solves: B X0 + X0 B^T = A^{-2}, B X1 + X1 B^T = X0, Q = X1.
Also the transposed version Q' = int s K(s)^* K(s) ds.
For P0 = 0 (or P0 commuting with A) one has ||Q|| <= 1/(4 (1-gamma)^2).
The question is whether W stays bounded as N grows for non-commuting P0.
"""
import sys

import numpy as np
from scipy.linalg import solve_continuous_lyapunov
from scipy.optimize import minimize


def weighted_norms(N, P0):
    a = 2.0 ** (-np.arange(N))
    Ainv = np.diag(1.0 / a)
    B = Ainv @ (np.eye(N) - P0)
    X0 = solve_continuous_lyapunov(B, Ainv @ Ainv)
    X1 = solve_continuous_lyapunov(B, X0)
    X1 = 0.5 * (X1 + X1.T)
    # transposed version: int s K^T K ds with K^T(s) = Ainv exp(-s B^T)
    Y0 = solve_continuous_lyapunov(B.T, np.eye(N))
    Y1 = solve_continuous_lyapunov(B.T, Y0)
    Qt = Ainv @ Y1 @ Ainv
    Qt = 0.5 * (Qt + Qt.T)
    return np.linalg.norm(X1, 2), np.linalg.norm(Qt, 2)


def normalize(M, gamma):
    return gamma * M / np.linalg.norm(M, 2)


def adversarial(N, gamma, seed, iters=60):
    rng = np.random.default_rng(seed)
    x0 = rng.standard_normal(N * N)

    def f(x):
        P0 = normalize(x.reshape(N, N), gamma)
        try:
            w, _ = weighted_norms(N, P0)
        except Exception:
            return 0.0
        return -w

    res = minimize(f, x0, method="L-BFGS-B", options={"maxiter": iters})
    return -res.fun


def main():
    gamma = float(sys.argv[1]) if len(sys.argv) > 1 else 0.5
    print(f"gamma = {gamma}; bound for commuting P0: {1 / (4 * (1 - gamma) ** 2):.4f}")
    rng = np.random.default_rng(0)
    print("N   P0=0      random-orth(max of 20)   rank-one shift e_{n+1}<-e_n   adversarial(L-BFGS)")
    for N in [2, 4, 6, 8, 10, 12, 14]:
        w0, _ = weighted_norms(N, np.zeros((N, N)))
        wr = 0.0
        for _ in range(20):
            U, _r = np.linalg.qr(rng.standard_normal((N, N)))
            wr = max(wr, max(weighted_norms(N, gamma * U)))
        S = np.zeros((N, N))
        for n in range(N - 1):
            S[n + 1, n] = 1.0
        ws = max(weighted_norms(N, gamma * S)) if N > 1 else 0.0
        wa = adversarial(N, gamma, seed=N) if N <= 10 else float("nan")
        print(f"{N:2d}  {w0:.4f}    {wr:.4f}                 {ws:.4f}                      {wa:.4f}")


if __name__ == "__main__":
    main()

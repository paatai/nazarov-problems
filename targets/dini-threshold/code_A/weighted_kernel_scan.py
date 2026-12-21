"""Scan of W(A, P0) = || int_0^infty s K(s) K(s)^* ds || (see weighted_kernel.py) for shift-type P0,
longer chains, denser spectra (q modes per octave) and gamma close to 1.
Eigenvalues a_n = 2^{-n/q}, n = 0..N-1. P0 = gamma * S (forward shift) or gamma * S^T (backward shift).
Prints W / Wc with Wc = 1/(4 (1-gamma)^2), the value for P0 = gamma I (commuting case).
"""
import numpy as np
from scipy.linalg import solve_continuous_lyapunov


def W(a, P0):
    N = len(a)
    Ainv = np.diag(1.0 / a)
    B = Ainv @ (np.eye(N) - P0)
    X0 = solve_continuous_lyapunov(B, Ainv @ Ainv)
    X1 = solve_continuous_lyapunov(B, X0)
    X1 = 0.5 * (X1 + X1.T)
    return np.linalg.norm(X1, 2)


def shift(N):
    S = np.zeros((N, N))
    for n in range(N - 1):
        S[n + 1, n] = 1.0
    return S


def main():
    for gamma in [0.5, 0.9]:
        Wc = 1 / (4 * (1 - gamma) ** 2)
        print(f"gamma={gamma}  Wc={Wc:.3f}")
        for q in [1, 2, 4]:
            row = []
            for N in [4, 8, 12, 16, 20, 24]:
                if N / q > 24:
                    continue
                a = 2.0 ** (-np.arange(N) / q)
                S = shift(N)
                try:
                    wf = W(a, gamma * S) / Wc
                    wb = W(a, gamma * S.T) / Wc
                except Exception as e:  # noqa: BLE001
                    wf = wb = float("nan")
                row.append(f"N={N}: fwd {wf:.3f} bwd {wb:.3f}")
            print(f"  q={q}: " + " | ".join(row))


if __name__ == "__main__":
    main()

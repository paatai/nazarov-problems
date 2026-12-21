"""Lemma W probe with a McIntosh-type (Hilbert-matrix) coupling.

W(A, P0) = || int_0^infty s K(s) K(s)^* ds ||, K(s) = exp(-s B) A^{-1}, B = A^{-1}(I - P0)  (A > 0, s > 0),
computed by two Lyapunov solves (see weighted_kernel.py).
A = diag(b^{-n}), n < N (scale separation b), P0 = gamma * H / ||H||, H the N x N discrete Hilbert matrix
H[j,k] = 1/(j-k) (j != k), whose lower-triangular truncation has norm ~ (1/pi) log N while ||H|| < pi.
Also P0 = gamma * (lower-triangular part of H)/||.|| for comparison, and the transposed orientation.
Prints W / Wc with Wc = 1/(4(1-gamma)^2) (the value for P0 = gamma I).
"""
import sys

import numpy as np
from scipy.linalg import solve_continuous_lyapunov


def W(a, P0):
    N = len(a)
    Ainv = np.diag(1.0 / a)
    B = Ainv @ (np.eye(N) - P0)
    X0 = solve_continuous_lyapunov(B, Ainv @ Ainv)
    X1 = solve_continuous_lyapunov(B, X0)
    return np.linalg.norm(0.5 * (X1 + X1.T), 2)


def hilbert(N):
    j = np.arange(N)
    D = j[:, None] - j[None, :]
    H = np.zeros((N, N))
    mask = D != 0
    H[mask] = 1.0 / D[mask]
    return H


def main():
    gamma = float(sys.argv[1]) if len(sys.argv) > 1 else 0.5
    Wc = 1 / (4 * (1 - gamma) ** 2)
    print(f"gamma={gamma} Wc={Wc:.4f}")
    for b in [2.0, 4.0]:
        Nmax = 24 if b == 2.0 else 13
        for N in [4, 8, 12, 16, 20, 24]:
            if N > Nmax:
                continue
            a = b ** (-np.arange(N, dtype=float))
            H = hilbert(N)
            P = gamma * H / np.linalg.norm(H, 2)
            Lt = np.tril(H)
            PL = gamma * Lt / np.linalg.norm(Lt, 2)
            vals = []
            for M in [P, P.T, PL, PL.T]:
                try:
                    vals.append(W(a, M) / Wc)
                except Exception:  # noqa: BLE001
                    vals.append(float("nan"))
            print(f"b={b} N={N:2d}: H {vals[0]:.3f}  H^T {vals[1]:.3f}  tril(H) {vals[2]:.3f}  tril(H)^T {vals[3]:.3f}",
                  flush=True)


if __name__ == "__main__":
    main()

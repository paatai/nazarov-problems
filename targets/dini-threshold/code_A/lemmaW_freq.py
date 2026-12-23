"""Lemma W probe on the Fourier side (well conditioned, allows many scales).

For A > 0 and Q = P0^*, with m(w) = (i w A + I - Q)^{-1},
    Z := (1/2pi) int_R m(w)^* A m(w) dw ,
and Lemma W's constant satisfies ||Z|| / (2(1+gamma)) <= W(A,P0) <= ||Z|| / (2(1-gamma))
(energy identity, constructor_A.md section 6.3). For P0 = 0, Z = I/2.
Quadrature: w = +-e^t on a uniform t-grid covering all scales, real symmetry m(-w) = conj m(w).
A = diag(b^{-n}), n < N; P0 = gamma * H/||H|| with H the discrete Hilbert matrix, or its transpose,
or gamma * (forward shift).
"""
import sys

import numpy as np


def Znorm(a, Q, h=0.04, pad=8.0):
    N = len(a)
    A = np.diag(a)
    I = np.eye(N)
    t = np.arange(np.log(a.min()) * 0 - np.log(a.max()) - pad, -np.log(a.min()) + pad, h)
    Z = np.zeros((N, N))
    for tt in t:
        w = np.exp(tt)
        M = np.linalg.solve(1j * w * A + I - Q, I)
        Z += (M.conj().T @ A @ M).real * w * h
    Z /= np.pi  # (1/2pi) * 2 (both signs of w, real part)
    Z = 0.5 * (Z + Z.T)
    return np.linalg.norm(Z, 2)


def hilbert(N):
    j = np.arange(N)
    D = j[:, None] - j[None, :]
    H = np.zeros((N, N))
    m = D != 0
    H[m] = 1.0 / D[m]
    return H


def main():
    gamma = float(sys.argv[1]) if len(sys.argv) > 1 else 0.5
    b = float(sys.argv[2]) if len(sys.argv) > 2 else 2.0
    print(f"gamma={gamma} b={b}; P0=0 gives ||Z||=0.5; commuting P0=gamma I gives ||Z||=1/(2(1-gamma))={1/(2*(1-gamma)):.3f}")
    for N in [4, 8, 16, 32, 64]:
        a = b ** (-np.arange(N, dtype=float))
        H = hilbert(N)
        P = gamma * H / np.linalg.norm(H, 2)
        S = np.zeros((N, N))
        for n in range(N - 1):
            S[n + 1, n] = 1.0
        z0 = Znorm(a, np.zeros((N, N)))
        zH = Znorm(a, P.T)      # Q = P0^*, P0 = gamma H/||H||
        zHt = Znorm(a, P)       # P0 = (gamma H/||H||)^T
        zS = Znorm(a, gamma * S.T)  # P0 = gamma * forward shift
        print(f"N={N:3d}: P0=0 {z0:.4f} | P0=gH {zH:.4f} | P0=gH^T {zHt:.4f} | P0=gS {zS:.4f}", flush=True)


if __name__ == "__main__":
    main()

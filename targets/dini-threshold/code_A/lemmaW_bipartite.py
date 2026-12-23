"""Check of Proposition W-fail (constructor_A.md section 6.3) on the Fourier side.

Space C^{2N}, A = diag(eps^n), n < 2N. Q maps odd to even coordinates:
    Q[2a, 2b+1] = (gamma/pi) / (b - a + 1/2),   all other entries 0,
so ||Q|| <= gamma (Toeplitz symbol of modulus pi) and Q^2 = 0; P0 := Q^*.
Z := (1/2pi) int m^* A m dw with m = (i w A + I - Q)^{-1}; <Zu,u> = int <A zeta, zeta> for zeta = K(.)^* u.
Prediction as eps -> 0: <Zu,u> -> (1/2) ||(I + T_+Q) u||^2, T_+ = strictly upper triangular part.
u = normalized constant vector on the odd coordinates; then ||(I + T_+Q)u||^2 = 1 + ||T_+Q u||^2 >= 1 + (gamma/pi)^2 (log(2N+1) - 1)^2.
"""
import sys

import numpy as np


def Zmat(a, Q, h=0.04, pad=8.0):
    n = len(a)
    A = np.diag(a)
    I = np.eye(n)
    t = np.arange(-np.log(a.max()) - pad, -np.log(a.min()) + pad, h)
    Z = np.zeros((n, n))
    for tt in t:
        w = np.exp(tt)
        M = np.linalg.solve(1j * w * A + I - Q, I)
        Z += (M.conj().T @ A @ M).real * w * h
    Z /= np.pi
    return 0.5 * (Z + Z.T)


def bipartite(N, gamma):
    Q = np.zeros((2 * N, 2 * N))
    for a in range(N):
        for b in range(N):
            Q[2 * a, 2 * b + 1] = gamma / np.pi / (b - a + 0.5)
    return Q


def growth(gamma):
    for k in range(1, 13):
        N = 2 ** k
        Tp = np.triu(bipartite(N, gamma), 1)
        print(f"gamma={gamma} N={N:5d}: (1/2)||I+T_+Q||^2={0.5 * np.linalg.norm(np.eye(2 * N) + Tp, 2) ** 2:.4f}", flush=True)


def main():
    gamma = float(sys.argv[1]) if len(sys.argv) > 1 else 0.5
    if len(sys.argv) > 2 and sys.argv[2] == "growth":
        growth(gamma)
        return
    for N in [2, 4, 8, 16, 32]:
        Q = bipartite(N, gamma)
        Tp = np.triu(Q, 1)
        u = np.zeros(2 * N)
        u[1::2] = 1.0 / np.sqrt(N)
        pred = 0.5 * np.linalg.norm(u + Tp @ u) ** 2
        predmax = 0.5 * np.linalg.norm(np.eye(2 * N) + Tp, 2) ** 2
        lower = 0.5 * (1 + (gamma / np.pi) ** 2 * max(np.log(2 * N + 1) - 1, 0) ** 2)
        row = f"N={N:2d} ||Q||={np.linalg.norm(Q, 2):.3f} pred<Zu,u>={pred:.4f} pred||Z||={predmax:.4f} lowerbd={lower:.4f} |"
        for eps in [0.1, 0.03, 0.01]:
            a = eps ** np.arange(2 * N, dtype=float)
            Z = Zmat(a, Q)
            row += f" eps={eps}: <Zu,u>={u @ Z @ u:.4f} ||Z||={np.linalg.norm(Z, 2):.4f};"
        print(row, flush=True)


if __name__ == "__main__":
    main()

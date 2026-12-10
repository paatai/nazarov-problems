"""Periodic equilibria: one heavy atom and N light atoms per period (evidence only).

Period 1, heavy atom of weight W0 at 0, N light atoms of weight M/N at 0 < x_1 < ... < x_N < 1,
symmetric under x -> 1 - x.  A periodic discrete measure is k-reflectionless iff
sum_j w_j Phi(x_i - x_j) = 0 at every atom, with Phi(y) = zeta(beta, y) - zeta(beta, 1 - y)
on (0, 1), extended 1-periodically and oddly (paper, lem:periodic / cor:periodic).
For a fixed cyclic order the energy with pair potential Psi, Psi' = -Phi, Psi'' > 0 on (0, 1),
is convex, so the equilibrium is unique once the heavy atom is fixed; it is found by damped Newton.
Output: the gap x_1 between the heavy atom and the nearest light atom, as N grows.
"""
import sys
import numpy as np
from math import factorial

B2K = [1 / 6, -1 / 30, 1 / 42, -1 / 30, 5 / 66, -691 / 2730, 7 / 6, -3617 / 510]


def hurwitz(s, y, K=12, P=8):
    """Hurwitz zeta(s, y) for s != 1, y > 0 (vectorized), Euler-Maclaurin."""
    y = np.asarray(y, dtype=float)
    out = np.zeros_like(y)
    for n in range(K):
        out += (n + y) ** (-s)
    a = K + y
    out += a ** (1 - s) / (s - 1) + 0.5 * a ** (-s)
    poch = s
    for k in range(1, P + 1):
        out += B2K[k - 1] / factorial(2 * k) * poch * a ** (-s - 2 * k + 1)
        poch *= (s + 2 * k - 1) * (s + 2 * k)
    return out


def frac(y):
    return y - np.floor(y)


def Phi(beta, y):
    z = frac(y)
    return hurwitz(beta, z) - hurwitz(beta, 1 - z)


def dPhi(beta, y):
    z = frac(y)
    return -beta * (hurwitz(beta + 1, z) + hurwitz(beta + 1, 1 - z))


def residual_and_jac(beta, x, W0, w):
    D = x[:, None] - x[None, :]
    np.fill_diagonal(D, 0.5)
    P = Phi(beta, D)
    dP = dPhi(beta, D)
    np.fill_diagonal(P, 0.0)
    np.fill_diagonal(dP, 0.0)
    F = W0 * Phi(beta, x) + P @ w
    J = -dP * w[None, :]
    J[np.diag_indices_from(J)] = W0 * dPhi(beta, x) + dP @ w
    return F, J


def solve(beta, N, W0=1.0, M=1.0, tol=1e-13, itmax=200):
    w = np.full(N, M / N)
    x = (np.arange(N) + 0.5) / N
    for it in range(itmax):
        F, J = residual_and_jac(beta, x, W0, w)
        if np.max(np.abs(F)) < tol:
            break
        dx = np.linalg.solve(J, -F)
        t = 1.0
        while True:
            xn = x + t * dx
            gaps = np.diff(np.concatenate(([0.0], xn, [1.0])))
            if np.all(gaps > 0):
                Fn, _ = residual_and_jac(beta, xn, W0, w)
                if np.max(np.abs(Fn)) < (1 - 0.25 * t) * np.max(np.abs(F)) or t < 1e-6:
                    break
            t *= 0.5
        x = xn
    F, _ = residual_and_jac(beta, x, W0, w)
    return x, np.max(np.abs(F)), it


def main():
    betas = [0.3, 0.5, 0.8]
    configs = [(1.0, 1.0), (0.2, 1.0)]
    Ns = [8, 16, 32, 64, 128, 256, 512]
    print("beta  W0   M    N     gap x_1        2nd gap x_2-x_1   min interior gap   max|F|    iters")
    for beta in betas:
        for W0, M in configs:
            for N in Ns:
                x, res, it = solve(beta, N, W0, M)
                g = np.diff(x)
                sym = np.max(np.abs(x + x[::-1] - 1))
                print(f"{beta:.1f}  {W0:.1f}  {M:.1f}  {N:4d}  {x[0]:.10f}  {g[0]:.3e}         {g.min():.3e}          "
                      f"{res:.1e}  {it:3d}  sym={sym:.1e}")
                sys.stdout.flush()


if __name__ == "__main__":
    main()

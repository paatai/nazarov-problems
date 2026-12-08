"""Audit B: independent check of Proposition B.10 (single-threaded, numpy only).

System psi_j = (2/n)^(1/2) (cos a_j + z sin a_j), a_j = pi j/n.  For psi = c0 + c1 z with real c0, c1 >= 0 (up to signs),
||psi||_* = sup{|c0 h(0) + c1 h'(0)| : ||h||_inf <= 1} = sup_{0<=x<=1} (|c0| x + |c1| (1 - x^2))   (Schwarz-Pick, Moebius maps).
Checks: (B_R) via the eigenvalues of sum_j psi_j psi_j^T in the basis {1, z}; min_j ||psi_j||_* vs sqrt(3/(2n));
rho_min = min{|x| : x in R^2, |x.u_j| >= 2^(-1/2) for all j} by brute force over directions vs 1/(sqrt2 sin(pi/(2n)));
the final inequality 1/(sqrt2 sin(pi/(2n))) >= 0.6752 beta^-2 - 0.4502 with n = floor(3/(2 beta^2)) on a fine beta grid.
"""
import numpy as np


def dual_norm(c0, c1):
    x = np.linspace(0, 1, 200001)
    return np.max(np.abs(c0) * x + np.abs(c1) * (1 - x * x))


def main():
    worst_ratio = np.inf
    for n in [2, 3, 4, 6, 10, 25, 100]:
        a = np.pi * np.arange(1, n + 1) / n
        U = np.stack([np.cos(a), np.sin(a)], 1) * np.sqrt(2 / n)
        ev = np.linalg.eigvalsh(U.T @ U)
        dn = min(dual_norm(*U[j]) for j in range(n))
        th = np.linspace(0, np.pi, 400001)
        need = np.min(np.abs(np.cos(a[None, :] - th[:, None])), axis=1)      # min_j |cos(a_j - theta)|
        rho_min = 1 / (np.sqrt(2) * need.max())
        pred = 1 / (np.sqrt(2) * np.sin(np.pi / (2 * n)))
        print(f"n={n:4d}: eig(sum psi psi^T) = {ev.round(12)}, min_j ||psi_j||_* = {dn:.8f} vs sqrt(3/(2n)) = "
              f"{np.sqrt(1.5/n):.8f}, rho_min = {rho_min:.6f} vs 1/(sqrt2 sin(pi/2n)) = {pred:.6f}")
    betas = np.linspace(1e-3, np.sqrt(3) / 2, 200000)
    n = np.floor(3 / (2 * betas ** 2))
    lhs = 1 / (np.sqrt(2) * np.sin(np.pi / (2 * n)))
    rhs = 0.6752 / betas ** 2 - 0.4502
    print(f"min over beta grid of [1/(sqrt2 sin(pi/2n)) - (0.6752 beta^-2 - 0.4502)] = {np.min(lhs - rhs):.3e} "
          f"(must be >= 0); also check (3/(2n))^(1/2) >= beta: {np.all(np.sqrt(1.5 / n) >= betas - 1e-15)}")


if __name__ == "__main__":
    main()

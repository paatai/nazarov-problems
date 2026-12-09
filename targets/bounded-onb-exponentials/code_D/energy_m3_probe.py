"""Constructor D: probe of the Sonine-energy upper bound for ||X||^2 (above regime, L = 3) for m = 2, 3.

For a in C^m, (Xa)_k = [sum_l a_l U_l(-i d/dLam)] gamma_k, gamma_k = 2 nu i^k Lam^{-3/2} u_nu(Lam), nu = k+1,
u = sqrt(Lam) J_nu(Lam), u'' = -Q u, Q = 1 - (nu^2 - 1/4)/Lam^2.  Writing (Xa)_k = 2 nu i^k Lam^{-3/2} (A u + B u'),
Cauchy-Schwarz and Sonine (Q u^2 + u'^2 <= 2/pi) give ||Xa||^2 <= a^* (sum_nu M_nu) a,
M_nu = (8 nu^2/(pi Lam^3)) (alpha alpha^*/Q + beta beta^*), A = alpha^T a, B = beta^T a.
m = 2: alpha = (1, 3i/Lam), beta = (0, -2i).
m = 3: alpha = (1, 3i/Lam, 4Q - 1 - 15/Lam^2), beta = (0, -2i, 12/Lam).
Prints lambda_max(sum M_nu) (the energy bound for ||X||^2) and the true ||X||^2 (floating point, for comparison)."""
import sys
import numpy as np
from scipy.special import jv


def energy_bound(n, Lam, m):
    S = np.zeros((m, m), dtype=complex)
    for nu in range(1, n + 1):
        Q = 1 - (nu * nu - 0.25) / Lam ** 2
        if m == 2:
            al = np.array([1, 3j / Lam])
            be = np.array([0, -2j])
        else:
            al = np.array([1, 3j / Lam, 4 * Q - 1 - 15 / Lam ** 2])
            be = np.array([0, -2j, 12 / Lam])
        S += 8 * nu * nu / (np.pi * Lam ** 3) * (np.outer(al, al.conj()) / Q + np.outer(be, be.conj()))
    return np.linalg.eigvalsh(S).max()


def true_X2(n, Lam, m):
    k = np.arange(n)
    c = lambda s: (1j) ** (s % 4) * jv(s, Lam)
    X = np.array([[c(kk - l) - c(kk + l + 2) for l in range(m)] for kk in k])
    return np.linalg.eigvalsh(X.conj().T @ X).max()


if __name__ == "__main__":
    out = open(__file__.replace(".py", ".txt"), "w")
    for m in (2, 3):
        for kap in (1.755, 2.0, 2.2, 2.5, 3.0, 4.0):
            row = []
            for n in (2, 4, 8, 32, 128, 512):
                Lam = kap * (n + 1)
                row.append(f"n={n}: E={energy_bound(n, Lam, m):.4f} true={true_X2(n, Lam, m):.4f}")
            s = f"m={m} Lam/(n+1)={kap}: " + "; ".join(row)
            print(s, flush=True)
            out.write(s + "\n")
    out.close()

"""Curated by Paata Ivanisvili.

Hardest test for a counterexample (evidence only): start the search for K_delta = lambda K, lambda small, at
non-elliptic Radon curves.  These solve the limit equation (lambda -> 0) h(theta) * rho_K(theta + pi/2) = const exactly.

Step 1: Radon curves with prescribed coefficient alpha_3 = s of cos 6 theta in log rho (rho = radius of curvature).
Step 2: least squares for the equation at lambda > 0, started at the Radon curve.
"""
import numpy as np
from scipy.optimize import least_squares
from search_solutions import support, evaluate, chord_end, residual

J = 10          # modes 4, 6, ..., 20 of log rho
DIM = 2 * (J - 1)
IDX6 = 2        # position of the coefficient of cos 6 theta


def radon_residual(par, M=64):
    hc = support(par, J)
    theta = np.pi * np.arange(M) / M
    h, _, _ = evaluate(hc, theta)
    _, tb = chord_end(hc, theta, 0.0 * h, +1.0)
    v = h * tb
    return v / v.mean() - 1.0


def main():
    for s in (0.2, 0.5):
        def f(q):
            p = np.insert(q, IDX6, s)
            return radon_residual(p)
        sol = least_squares(f, np.zeros(DIM - 1), method="lm", max_nfev=3000)
        p = np.insert(sol.x, IDX6, s)
        print("Radon curve with cos 6 theta coefficient %.2f: residual of the Radon equation %.1e" % (s, np.max(np.abs(sol.fun))), flush=True)
        for lam in (0.05, 0.1, 0.2, 0.4):
            r0 = np.max(np.abs(residual(p, J, lam, M=64)))
            g = lambda q: residual(q, J, lam, M=64)
            so = least_squares(g, p, method="lm", max_nfev=6000, xtol=1e-14, ftol=1e-14, gtol=1e-14)
            print("   lambda=%.2f: residual at the Radon curve %.2e (/lambda^3 = %.2f) -> after least squares residual %.1e, |par| = %.1e"
                  % (lam, r0, r0 / lam ** 3, np.max(np.abs(so.fun)), np.linalg.norm(so.x)), flush=True)


if __name__ == "__main__":
    main()

"""LP check of Lemma S (evidence only).

Maximize U_beta(a) - M' over positive measures beta on the circle with mass <= 1, subject to
m*log|e^{it}-a| + U_beta(e^{it}) - M' <= 0 at grid points t_j.  beta is discretized as point masses at
midpoints phi_k (constraints are imposed only at the grid points t_j, so this is a heuristic discretization,
neither a rigorous upper nor lower bound).  Compare with m*log(e/m) (Lemma S) and m*log(1/(1-|a|^2)) (Jensen).
"""
import numpy as np
from scipy.optimize import linprog


def grid(eta, n_fine=260, n_coarse=140):
    # geometric grid in |t| from eta/20 to pi, symmetric, plus coarse uniform part
    g = np.geomspace(eta / 20, np.pi, n_fine)
    u = np.linspace(0, np.pi, n_coarse)
    t = np.unique(np.concatenate([-g, g, -u, u, [0.0]]))
    t = t[(t > -np.pi) & (t <= np.pi)]
    return np.sort(t)


def solve(m, eta):
    a = 1.0 - eta
    t = grid(eta)
    phi = 0.5 * (t[:-1] + t[1:])
    phi = np.append(phi, 0.5 * (t[-1] + t[0] + 2 * np.pi))
    zt = np.exp(1j * t)
    zp = np.exp(1j * phi)
    Lmat = np.log(np.abs(zt[:, None] - zp[None, :]))  # U of unit atom at phi_k evaluated at t_j
    obj_row = np.log(np.abs(a - zp))
    nk = len(phi)
    # variables x = (w_1..w_nk, Mp); maximize obj_row.w - Mp  -> minimize -(...)
    c = np.concatenate([-obj_row, [1.0]])
    A_ub = np.hstack([Lmat, -np.ones((len(t), 1))])
    b_ub = -m * np.log(np.abs(zt - a))
    A_mass = np.concatenate([np.ones(nk), [0.0]])[None, :]
    A_ub = np.vstack([A_ub, A_mass])
    b_ub = np.concatenate([b_ub, [1.0]])
    bounds = [(0, None)] * nk + [(None, None)]
    res = linprog(c, A_ub=A_ub, b_ub=b_ub, bounds=bounds, method="highs")
    return -res.fun if res.status == 0 else np.nan


if __name__ == "__main__":
    print(" m       eta      LP-opt/m   log(e/m)   log(1/(1-a^2))")
    for m in [0.2, 0.05, 0.01]:
        for eta in [1e-1, 1e-2, 1e-3, 1e-4]:
            v = solve(m, eta)
            a = 1 - eta
            print(f"{m:6.3f} {eta:8.1e} {v/m:10.3f} {np.log(np.e/m):10.3f} {np.log(1/(1-a*a)):10.3f}")

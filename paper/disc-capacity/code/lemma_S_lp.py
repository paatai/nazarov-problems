"""Discretized linear program for Lemma S (evidence only; see Remark 7.2(c)).

Maximize U_{mu'}(a) - M over positive measures mu' carried by the unit circle with mass <= 1,
subject to m*log|e^{it}-a| + U_{mu'}(e^{it}) - M <= 0 at grid points t_j.  mu' is discretized as
point masses at the midpoints phi_k of the grid, and the constraint is imposed only at the grid
points, so the optimal value is neither a rigorous upper nor a rigorous lower bound.

Output: for m in {0.2, 0.05, 0.01} and eta = 1 - a in {1e-1, ..., 1e-4}, the optimum divided by m,
the bounds log(e/m) and log(1/(1-a^2)) of Lemma S (divided by m), and theta = log(1/m) - optimum/m.

Run single-threaded:  OMP_NUM_THREADS=1 python3 lemma_S_lp.py
"""
import os

for _v in ("OMP_NUM_THREADS", "OPENBLAS_NUM_THREADS", "MKL_NUM_THREADS"):
    os.environ.setdefault(_v, "1")

import numpy as np
from scipy.optimize import linprog


def grid(eta, n_fine=260, n_coarse=140):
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
    lmat = np.log(np.abs(zt[:, None] - zp[None, :]))
    obj_row = np.log(np.abs(a - zp))
    nk = len(phi)
    # variables (w_1, ..., w_nk, M); maximize obj_row.w - M
    cost = np.concatenate([-obj_row, [1.0]])
    a_ub = np.hstack([lmat, -np.ones((len(t), 1))])
    b_ub = -m * np.log(np.abs(zt - a))
    a_mass = np.concatenate([np.ones(nk), [0.0]])[None, :]
    a_ub = np.vstack([a_ub, a_mass])
    b_ub = np.concatenate([b_ub, [1.0]])
    bounds = [(0, None)] * nk + [(None, None)]
    res = linprog(cost, A_ub=a_ub, b_ub=b_ub, bounds=bounds, method="highs")
    return -res.fun if res.status == 0 else np.nan


if __name__ == "__main__":
    print("     m      eta   LP-opt/m   log(e/m)  log(1/(1-a^2))   theta")
    for m in [0.2, 0.05, 0.01]:
        for eta in [1e-1, 1e-2, 1e-3, 1e-4]:
            v = solve(m, eta)
            a = 1 - eta
            print(
                f"{m:6.3f} {eta:8.1e} {v / m:10.3f} {np.log(np.e / m):10.3f}"
                f" {np.log(1 / (1 - a * a)):15.3f} {np.log(1 / m) - v / m:7.3f}"
            )

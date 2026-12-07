"""Independent check of the Lemma S numerics (evidence only).

Problem: maximize U_beta(a) - M' over beta >= 0 on T, beta(T) <= 1, subject to
    g(theta) := m log|e^{i theta} - a| + U_beta(e^{i theta}) - M' <= 0 on T,   a = 1 - eta.
Lemma S says the value is <= m log(e/m) (and <= m log 1/(1-a^2)).

Discretization different from code_A: beta has piecewise-constant density on arcs (not point masses), with exact
potentials via Im Li_2: int_{phi1}^{phi2} log|z - e^{i phi}| d phi = Im[Li2(z e^{-i phi2}) - Li2(z e^{-i phi1})], |z| <= 1.
Then U_beta is continuous, the LP solution is re-checked on a much finer grid, and M' is raised by the largest violation.
The reported value "feasible" is therefore the objective of a configuration that satisfies the constraint on the fine
grid (a lower bound for the supremum up to fine-grid resolution).  Also evaluates the explicit "hole" configuration
(beta = sigma minus an arc of mass m centred at 1) used heuristically in constructor_A Remark S1.
"""
import sys
import numpy as np
import mpmath as mp
from scipy.optimize import linprog
from scipy.special import spence

# Cl_2(x) = x - x log|x| + sum_k |B_2k| x^(2k+1) / (2k (2k+1)!),  |x| < 2 pi; used after reduction to [-pi, pi]
_CL2 = [float(abs(mp.bernoulli(2 * k)) / (2 * k * mp.factorial(2 * k + 1))) for k in range(1, 30)]


def Cl2(x):
    x = np.remainder(np.asarray(x, dtype=float) + np.pi, 2 * np.pi) - np.pi
    ax = np.abs(x)
    with np.errstate(divide="ignore", invalid="ignore"):
        out = np.where(ax > 0, x - x * np.log(ax), 0.0)
    x2 = x * x
    p = x.copy()
    for ck in _CL2:
        p = p * x2
        out = out + ck * p
    return out


def Li2(x):
    return spence(1 - x)


def arc_int(z, p1, p2):
    """int_{p1}^{p2} log|z - e^{i phi}| d phi for |z| <= 1 (vectorized over z and arcs)."""
    z = np.asarray(z, dtype=complex)
    if np.all(np.abs(np.abs(z) - 1) < 1e-14):
        th = np.angle(z)[:, None]
        return Cl2(th - p2[None, :]) - Cl2(th - p1[None, :])
    z = z[:, None]
    return np.imag(Li2(z * np.exp(-1j * p2[None, :])) - Li2(z * np.exp(-1j * p1[None, :])))


def arcs(eta, n_geo=150, n_uni=60):
    g = np.geomspace(eta / 10, np.pi, n_geo)
    u = np.linspace(0, np.pi, n_uni)
    e = np.unique(np.round(np.concatenate([-g, g, -u, u, [0.0]]), 15))
    e = e[(e >= -np.pi) & (e <= np.pi)]
    return np.sort(e)


def solve(m, eta):
    a = 1.0 - eta
    e = arcs(eta)
    p1, p2 = e[:-1], e[1:]
    dphi = p2 - p1
    mid = 0.5 * (p1 + p2)
    th = np.sort(np.concatenate([e, mid]))
    zt = np.exp(1j * th)
    Amat = arc_int(zt, p1, p2) / dphi[None, :]  # potential at zt of unit mass spread uniformly on each arc
    obj = (arc_int(np.array([a]), p1, p2) / dphi[None, :])[0]
    nk = len(p1)
    c = np.concatenate([-obj, [1.0]])
    A_ub = np.vstack([np.hstack([Amat, -np.ones((len(th), 1))]), np.concatenate([np.ones(nk), [0.0]])[None, :]])
    b_ub = np.concatenate([-m * np.log(np.abs(zt - a)), [1.0]])
    res = linprog(c, A_ub=A_ub, b_ub=b_ub, bounds=[(0, None)] * nk + [(None, None)], method="highs")
    w, Mp = res.x[:nk], res.x[nk]
    # fine re-check of the constraint
    fine = np.unique(np.concatenate([np.linspace(-np.pi, np.pi, 20001),
                                     np.concatenate([np.linspace(p1[k], p2[k], 17) for k in range(nk)])]))
    gf = m * np.log(np.abs(np.exp(1j * fine) - a)) + (arc_int(np.exp(1j * fine), p1, p2) / dphi[None, :]) @ w - Mp
    viol = max(0.0, gf.max())
    return -res.fun, -res.fun - viol, viol, w.sum()


def hole(m, eta, n=4001):
    """beta = sigma - (sigma restricted to the arc |phi| < pi m); best M' from a fine grid."""
    a = 1.0 - eta
    p1 = np.array([-np.pi, np.pi * m])
    p2 = np.array([-np.pi * m, np.pi])
    th = np.unique(np.concatenate([np.linspace(-np.pi, np.pi, n), np.linspace(-5 * np.pi * m, 5 * np.pi * m, n),
                                   np.geomspace(eta / 10, np.pi, n), -np.geomspace(eta / 10, np.pi, n)]))
    U = arc_int(np.exp(1j * th), p1, p2).sum(axis=1) / (2 * np.pi)
    Mp = np.max(m * np.log(np.abs(np.exp(1j * th) - a)) + U)
    Ua = arc_int(np.array([a]), p1, p2).sum() / (2 * np.pi)
    return Ua - Mp


if __name__ == "__main__":
    xs = np.array([0.3, 1.0, 2.5, -1.2, 3.1, 6.0])
    print("sanity Cl2 series vs mpmath:", np.max(np.abs(Cl2(xs) - np.array([float(mp.clsin(2, x)) for x in xs]))))
    # sanity: full circle integral of log|z - e^{i phi}| is 0 for |z| <= 1
    print("sanity full-circle integrals:", arc_int(np.array([0.5, 0.9 + 0.1j]), np.array([-np.pi]), np.array([np.pi])).ravel(),
          arc_int(np.exp(1j * np.array([0.4, -2.0])), np.array([-np.pi]), np.array([np.pi])).ravel())
    sys.stdout.flush()
    print(" m      eta      LP/m     feasible/m   viol/m    mass   hole/m    log(1/m)  log(e/m)")
    for m in [0.2, 0.05, 0.01]:
        for eta in [1e-1, 1e-2, 1e-3, 1e-4]:
            v, vf, viol, mass = solve(m, eta)
            h = hole(m, eta)
            print(f"{m:5.2f} {eta:8.0e} {v/m:9.3f} {vf/m:11.3f} {viol/m:9.2e} {mass:6.3f} {h/m:8.3f} "
                  f"{np.log(1/m):9.3f} {np.log(np.e/m):9.3f}", flush=True)

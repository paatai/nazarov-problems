"""D1 evidence: LP approximation of Phi^+(nu_kappa, b, delta) (evidence only, not proof).

Primal: maximize  G + sum_j w_j (t_j^delta - t_j) + (1-delta) * lambda_inc(J)
subject to (cellwise)  sum_j w_j rho_j(cell) + lambda_inc(cell) <= nu(cell),  w >= 0,
where rho_j ranges over a finite dictionary of log-concave laws (truncated exponentials on grid subintervals, two-piece
log-linear laws), lambda_inc ranges over nonnegative combinations of 1_{(x_k, b)} (all nondecreasing densities on a grid),
and lambda_0 is the remainder. Cellwise constraints are a (vanishing) relaxation and the dictionary is a restriction, so the
LP value is an approximation of Phi^+, not a bound in either direction.

Run single-threaded:  OMP_NUM_THREADS=1 taskset -c 0 python3 d1_lp.py
"""
import os

os.environ.setdefault("OMP_NUM_THREADS", "1")
os.environ.setdefault("OPENBLAS_NUM_THREADS", "1")

import sys
import numpy as np
from scipy.optimize import linprog
from scipy.sparse import csc_matrix


def tail_model(kappa, x):
    if kappa == 1.0:
        return np.clip(1 - x, 0, 1)
    return np.clip(1 - kappa * x, 0, None) ** (1 / kappa)


def cell_masses_exp(s, u1, u2, edges):
    """Cell masses of the law with density propto exp(-s x) on [u1,u2]."""
    lo = np.clip(edges[:-1], u1, u2)
    hi = np.clip(edges[1:], u1, u2)
    if abs(s) < 1e-12:
        m = hi - lo
    else:
        # integral of exp(-s x) from lo to hi, shifted for stability
        ref = u1 if s > 0 else u2
        m = (np.exp(-s * (lo - ref)) - np.exp(-s * (hi - ref))) / s
    tot = m.sum()
    return m / tot


def cell_masses_twopiece(s1, s2, x0, u1, u2, edges, fine=40):
    """Density propto exp(min(-s1 (x-x0), -s2 (x-x0))) on [u1,u2] with s1 <= s2 (concave log-density), by fine quadrature."""
    out = np.zeros(len(edges) - 1)
    for i in range(len(edges) - 1):
        a, b = max(edges[i], u1), min(edges[i + 1], u2)
        if b <= a:
            continue
        xs = np.linspace(a, b, fine + 1)
        mid = 0.5 * (xs[1:] + xs[:-1])
        f = np.exp(np.minimum(-s1 * (mid - x0), -s2 * (mid - x0)))
        out[i] = f.sum() * (b - a) / fine
    return out / out.sum()


def solve(kappa, b, delta, N=200, coarse=20, slopes=None, twopiece=True, verbose=True):
    c = 1.0 / kappa
    edges = np.linspace(0, c, N + 1)
    h = c / N
    Kb = int(round(b / h))
    assert abs(edges[Kb] - b) < 1e-9
    nu = tail_model(kappa, edges[:-1]) - tail_model(kappa, edges[1:])
    G = tail_model(kappa, b)
    target = tail_model(kappa, delta * b)
    if slopes is None:
        slopes = [-8, -4, -2, -1, -0.5, 0, 0.25, 0.5, 1, 1.5, 2, 3, 4, 6, 8, 12, 16]
    cg = np.linspace(0, c, coarse + 1)
    cols, gains = [], []
    for i1 in range(coarse):
        for i2 in range(i1 + 1, coarse + 1):
            u1, u2 = cg[i1], cg[i2]
            for s in slopes:
                r = cell_masses_exp(s, u1, u2, edges)
                t = r[Kb:].sum()
                if t <= 1e-14 or t >= 1 - 1e-14:
                    continue  # equality-type laws: can be replaced by lambda_0 without loss
                cols.append(r)
                gains.append(t**delta - t)
    if twopiece:
        for i0 in range(1, coarse):
            x0 = cg[i0]
            for i1 in range(0, i0, 2):
                for i2 in range(i0 + 1, coarse + 1, 2):
                    for s1 in [-2, 0, 1, 2]:
                        for s2 in [2, 4, 8, 16]:
                            if s2 <= s1:
                                continue
                            r = cell_masses_twopiece(s1, s2, x0, cg[i1], cg[i2], edges)
                            t = r[Kb:].sum()
                            if t <= 1e-14 or t >= 1 - 1e-14:
                                continue
                            cols.append(r)
                            gains.append(t**delta - t)
    R = np.array(cols).T  # N x Jd
    # lambda_inc columns: 1_{(x_k, b)} for k < Kb, cell masses h on cells k..Kb-1
    L = np.zeros((N, Kb))
    for k in range(Kb):
        L[k:Kb, k] = h
    gains_inc = (1 - delta) * (b - edges[:Kb])
    A = np.hstack([R, L])
    cobj = -np.concatenate([np.array(gains), gains_inc])
    res = linprog(cobj, A_ub=csc_matrix(A), b_ub=nu, bounds=(0, None), method="highs")
    assert res.status == 0, res.message
    val = G - res.fun
    if verbose:
        x = res.x
        w_mass = x[: R.shape[1]].sum()
        inc_mass = (L @ x[R.shape[1]:]).sum()
        print(
            f"kappa={kappa:4.2f} b={b:5.2f} delta={delta:4.2f} N={N} dict={R.shape[1]:6d}: "
            f"LP value={val:.6f}  target=phi(S(b))={target:.6f}  gap={target-val:.3e}  "
            f"(G={G:.4f}; mixture mass {w_mass:.4f}, monotone mass {inc_mass:.4f})"
        )
    return val, target


if __name__ == "__main__":
    quick = len(sys.argv) > 1 and sys.argv[1] == "quick"
    # sanity: kappa = 1 (uniform) -- the target is reachable (lambda_inc uniform + uniform law on [b,1))
    solve(1.0, 0.5, 0.5, N=100, coarse=20, twopiece=False)
    for kappa, b, delta in [(0.5, 1.0, 0.5), (0.5, 1.5, 0.3), (0.9, 0.5, 0.5), (0.2, 2.0, 0.5)]:
        for N, coarse in ([(100, 10), (200, 20)] if quick else [(100, 10), (200, 20), (400, 40)]):
            solve(kappa, b, delta, N=N, coarse=coarse, twopiece=(coarse <= 20))

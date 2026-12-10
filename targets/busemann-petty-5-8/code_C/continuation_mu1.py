"""[numerical] Continuation in the free jet parameter mu_1 = int_0^1 g (constructor B, Thm 3.2 / Lemma M_6), R^6, R = Z = 1.

For each target m, minimise ||r(q)||^2 subject to mu_1(q) = m (penalty weight W, Gauss-Newton / LM), continuing from the
previous minimiser.  eps(m) := min ||r||_inf on a fine grid.  A non-ellipsoidal (BP5) body with mu_1 = m would give eps(m) -> 0
under refinement (m -> larger Chebyshev degree).  M_6 predicts eps(m) > 0 for m != 1.
Also records: max curvature-sign violation (convexity), r_e from the moment formula, mu_2 (must be 2/3 at a solution).
Run: nice -n 10 python3 continuation_mu1.py M  > continuation_mu1_M.txt
"""
import sys
import json
import numpy as np
from scipy.optimize import least_squares
from bp6 import BP

M = int(sys.argv[1]) if len(sys.argv) > 1 else 16
W = 1e3
bp = BP(m=M, n=6)
fine = 0.5 * np.arccos(np.cos(np.linspace(0, np.pi, 2001))[1:])
psi_f = np.linspace(0, np.pi / 2, 2001)
z, w = None, None


def mu1_c(q):
    from bp6 import gl01
    zz, ww = gl01(200)
    g, _ = bp.g_and_dg(q, zz)
    return np.sum(ww * g)


def fun(q, m):
    return np.concatenate([bp.residual(q), [W * (mu1_c(q) - m)]])


def jac(q, m):
    return bp.jac(q, lambda qq: fun(qq, m))


def run(ms, q0):
    rows = []
    q = q0.copy()
    for m in ms:
        sol = least_squares(fun, q, jac=jac, args=(m,), method="lm", xtol=1e-15, ftol=1e-15, gtol=1e-15, max_nfev=400)
        q = sol.x
        rf = bp.residual(q, fine)
        mu1, mu2 = bp.moments(q)
        kap = bp.curvature(q, psi_f)
        rows.append(dict(m=float(m), eps=float(np.max(np.abs(rf))), eps_l2=float(np.sqrt(np.mean(rf ** 2))),
                         mu1=mu1, mu2=mu2, r_e=float(2 * (mu1 / mu2 - 1)), min_curv=float(kap.min()),
                         max_logrho=float(np.max(np.abs(bp.logrho_x(q, np.cos(2 * psi_f))))),
                         argmax_r=float(fine[np.argmax(np.abs(rf))]), q=q.tolist()))
        r = rows[-1]
        print(f"m={m:.4f} eps={r['eps']:.3e} eps_l2={r['eps_l2']:.3e} mu1={mu1:.6f} mu2={mu2:.6f} r_e={r['r_e']:.4f} "
              f"min_curv={r['min_curv']:.3f} |log rho|max={r['max_logrho']:.3e} argmax_alpha={r['argmax_r']:.3f}",
              flush=True)
    return rows


if __name__ == "__main__":
    q0 = np.zeros(M)
    up = run(np.round(np.arange(1.0, 1.6001, 0.025), 4), q0)
    down = run(np.round(np.arange(1.0, 0.6999, -0.025), 4), q0)
    json.dump(dict(M=M, W=W, up=up, down=down), open(f"continuation_mu1_M{M}.json", "w"))

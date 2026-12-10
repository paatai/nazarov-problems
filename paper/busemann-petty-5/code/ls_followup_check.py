"""Paper audit 1: reproduce the follow-up of the two stalled least-squares runs of Section 5.3 (no script was kept).

For the stored endpoints of 'n=3.0 trial=7' and 'n=4.0 trial=5' in ../code/newton_rev.json:
  (1) min of h'' + h at the endpoint (is the convexity penalty active?);
  (2) restart of the same Levenberg-Marquardt problem from the endpoint (same residual, same tolerances);
  (3) for the n=4 run: the (BP5) residual of the convex body defined by the endpoint (intersection of its supporting
      half-planes in the meridian plane, as in newton_rev.body_of), and 10 steps of the normalised map T: K -> (IK)^o;
  (4) for the n=4 run: the same search with J = 16 coefficients, started from the endpoint.
Imports the paper's newton_rev.py and rev_tools.py read-only (no bytecode is written), from the script's own directory
if they are there (so that the script can be copied into code/ unchanged), and otherwise from ../code.
Run:  python3 -B ls_followup_check.py  >  ls_followup_check.txt     (about 5 minutes on one core)
"""
import json
import os
import sys

sys.dont_write_bytecode = True
HERE = os.path.dirname(os.path.abspath(__file__))
CODE = HERE if os.path.exists(os.path.join(HERE, "newton_rev.py")) else os.path.join(HERE, "..", "code")
sys.path.insert(0, CODE)

import numpy as np
from scipy.optimize import least_squares

import newton_rev as nrv
from rev_tools import jacobi_rule, polar_intersection, normalise, bp5_residual, is_convex

ALPHAS361 = np.linspace(0, np.pi / 2, 361)


def curvature(c, a):
    j = np.arange(1, len(c) + 1)
    h = 1 + (c[None, :] * np.cos(2 * np.outer(a, j))).sum(1)
    return h - (c[None, :] * 4 * j ** 2 * np.cos(2 * np.outer(a, j))).sum(1)


def h_gen(c, a):
    j = np.arange(1, len(c) + 1)
    return 1 + (c[None, :] * np.cos(2 * np.outer(a, j))).sum(1)


def body_gen(c):
    """Same construction as newton_rev.body_of, for any number of coefficients."""
    h = h_gen(c, nrv.alpha_full)
    with np.errstate(divide="ignore"):
        q = np.where(nrv.MASK, h[None, :] / np.where(nrv.MASK, nrv.COS, 1), np.inf)
    i = q.argmin(1)
    rho = q[np.arange(len(nrv.psi)), i]
    return nrv.RevBody(np.interp(np.linspace(0, np.pi / 2, 4001), nrv.psi, rho))


def residual_gen(c, n, rule):
    """Same residual as newton_rev.residual, for any number of coefficients."""
    K = body_gen(c)
    A = nrv.section_function(K, n, np.sin(nrv.alphas), rule)
    P = h_gen(c, nrv.alphas) * A
    a2 = np.linspace(0, np.pi / 2, 400)
    pen = 10 * np.minimum(curvature(c, a2), 0)
    gl = 10 * (h_gen(c, np.array([0.0])) - h_gen(c, np.array([np.pi / 2])))
    return np.concatenate([P / P.mean() - 1, pen, gl])


def ell_dist_gen(c):
    R, Z = h_gen(c, np.array([np.pi / 2]))[0], h_gen(c, np.array([0.0]))[0]
    a = np.linspace(0, np.pi / 2, 400)
    return float(np.max(np.abs(h_gen(c, a) - np.sqrt(R ** 2 * np.sin(a) ** 2 + Z ** 2 * np.cos(a) ** 2))) / R)


if __name__ == "__main__":
    d = json.load(open(os.path.join(CODE, "newton_rev.json")))
    fine = np.linspace(0, np.pi / 2, 20001)
    for key, n in (("n=3.0 trial=7", 3.0), ("n=4.0 trial=5", 4.0)):
        rule = jacobi_rule(n, 200)
        c = np.array(d[key]["c"])
        r_end = nrv.residual(c, n, rule)
        print(f"{key}: stored res={d[key]['res']:.4e}; recomputed BP5 part max={np.max(np.abs(r_end[:61])):.4e}, "
              f"penalty part max={np.max(np.abs(r_end[61:-1])):.3e}, normalisation={abs(r_end[-1]):.3e}; "
              f"min(h''+h) on 20001 points = {curvature(c, fine).min():.4e}", flush=True)
        for nfev in (600, 3000):
            sol = least_squares(nrv.residual, c, args=(n, rule), method="lm", xtol=1e-12, ftol=1e-12, max_nfev=nfev)
            print(f"  restart (max_nfev={nfev}): res={np.max(np.abs(sol.fun[:61])):.3e} ell_dist={ell_dist_gen(sol.x):.3e} "
                  f"min(h''+h)={curvature(sol.x, fine).min():.3e} nfev={sol.nfev} status={sol.status}", flush=True)
            if np.max(np.abs(sol.fun[:61])) < 1e-12:
                break
        if n == 4.0:
            K = body_gen(c)
            res, _, _ = bp5_residual(K, n, ALPHAS361, jacobi_rule(n, 300))
            print(f"  body of the endpoint: BP5 residual at 361 angles = {np.max(np.abs(res)):.4e}; "
                  f"discrete convexity test (gap) = {is_convex(K)}", flush=True)
            rule3 = jacobi_rule(n, 300)
            K = normalise(K)
            trace = []
            for it in range(11):
                res, _, _ = bp5_residual(K, n, ALPHAS361, rule3)
                trace.append((it, float(np.max(np.abs(res))), float(np.max(np.abs(K.rho - 1)))))
                if it < 10:
                    K = normalise(polar_intersection(K, n, rule=rule3))
            print("  T-iteration from it (step, residual, max|rho-1|):")
            for t in trace:
                print(f"    {t[0]:2d}  {t[1]:.3e}  {t[2]:.3e}")
            c16 = np.concatenate([c, np.zeros(8)])
            sol = least_squares(residual_gen, c16, args=(n, rule), method="lm", xtol=1e-12, ftol=1e-12, max_nfev=2500)
            print(f"  J=16 search from the endpoint: res={np.max(np.abs(sol.fun[:61])):.4e} ell_dist={ell_dist_gen(sol.x):.4e} "
                  f"min(h''+h)={curvature(sol.x, fine).min():.3e} nfev={sol.nfev}", flush=True)
            K16 = body_gen(sol.x)
            res, _, _ = bp5_residual(K16, n, ALPHAS361, rule3)
            print(f"  body of the J=16 endpoint: BP5 residual at 361 angles = {np.max(np.abs(res)):.4e}")

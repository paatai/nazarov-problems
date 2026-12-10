"""Follow-up of the two least-squares runs of Section 5.3 that stop after 600 evaluations (n=3 trial 7, n=4 trial 5).

Uses the residual of code/newton_rev.py and the stored end points in code/newton_rev.json.  For each run: the minimum
of h + h'' at the end point (is the convexity penalty active?), four successive Levenberg-Marquardt restarts of at most
600 evaluations each, one run of at most 6000 evaluations from the end point, and 40 steps of T (code/rev_iterate.py)
from the convex body {x : <x,u> <= h(u)} defined by the end point.
Run: python3 ls_restart.py > ls_restart.txt
"""
import sys
import os
import json
sys.dont_write_bytecode = True
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "code"))
import numpy as np
from scipy.optimize import least_squares
from newton_rev import residual, h_of, body_of, ellipse_dist, alphas, J
from rev_tools import jacobi_rule
from rev_iterate import run

out = []


def say(s=""):
    print(s, flush=True)
    out.append(s)


stored = json.load(open(os.path.join(HERE, "..", "code", "newton_rev.json")))
a2 = np.linspace(0, np.pi / 2, 4000)
jj = np.arange(1, J + 1)


def curv_min(c):
    return float((h_of(c, a2) - (c[None, :] * 4 * jj ** 2 * np.cos(2 * np.outer(a2, jj))).sum(1)).min())


def lm(c, n, rule, nfev):
    sol = least_squares(residual, c, args=(n, rule), method="lm", xtol=1e-12, ftol=1e-12, max_nfev=nfev)
    return sol.x, float(np.max(np.abs(sol.fun[:len(alphas)]))), int(sol.nfev)


for key, n in (("n=3.0 trial=7", 3.0), ("n=4.0 trial=5", 4.0)):
    rule = jacobi_rule(n, 200)
    c = np.array(stored[key]["c"])
    r0 = float(np.max(np.abs(residual(c, n, rule)[:len(alphas)])))
    say(f"{key}: stored end point: residual {r0:.3e} (json {stored[key]['res']:.3e}), ellipse distance "
        f"{ellipse_dist(c)[0]:.3e}, min(h+h'') = {curv_min(c):+.3e}")
    x = c.copy()
    for k in range(4):
        x, r, nf = lm(x, n, rule, 600)
        say(f"  restart {k+1}: residual {r:.3e} after {nf} evaluations, ellipse distance {ellipse_dist(x)[0]:.3e}, "
            f"min(h+h'') = {curv_min(x):+.3e}")
    x, r, nf = lm(c, n, rule, 6000)
    say(f"  one run of up to 6000 evaluations from the stored point: residual {r:.3e} after {nf}, "
        f"ellipse distance {ellipse_dist(x)[0]:.3e}, min(h+h'') = {curv_min(x):+.3e}")
    hist, _ = run(body_of(c), n, iters=40, rule=jacobi_rule(n, 300))
    say(f"  T iterated from the body defined by the stored h: residual {hist[0]['res']:.3e} -> {hist[5]['res']:.3e} (5 steps)"
        f" -> {hist[-1]['res']:.3e} (40 steps); distance to the ball {hist[0]['dist']:.3e} -> {hist[-1]['dist']:.3e}")

open(os.path.join(HERE, "ls_restart.txt"), "w").write("\n".join(out) + "\n")

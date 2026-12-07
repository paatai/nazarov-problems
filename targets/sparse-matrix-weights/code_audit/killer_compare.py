"""Compare the best non-commutative self-similar testing constant with the best commuting (diagonal) one at the same Q.

(a) commuting: all rotation angles in killer_scan.build set to 0 (W diagonal, two decoupled scalar self-similar weights);
(b) general: 20 parameters, started from the commuting optimum, from the previous general optimum, and from random points.
Output: Q, best T/[W]^dy for (a) and (b), and the cross part of (X) for (b).
"""
import os
os.environ.setdefault("OMP_NUM_THREADS", "1")
os.environ.setdefault("OPENBLAS_NUM_THREADS", "1")
import sys
import time
import numpy as np
from scipy.optimize import minimize
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from killer_scan import obj, evaluate, report, starts

ANG = [0, 3, 4, 7, 10, 13, 16, 19]
FREE = [i for i in range(20) if i not in ANG]


def embed(x):
    p = np.zeros(20)
    p[FREE] = x
    return p


def opt(f, x0, maxfev):
    r = minimize(f, x0, method='Nelder-Mead', options=dict(maxfev=maxfev, xatol=1e-7, fatol=1e-10, adaptive=True))
    r = minimize(f, r.x, method='Powell', options=dict(maxfev=maxfev, xtol=1e-7, ftol=1e-11))
    return r


if __name__ == "__main__":
    rng = np.random.default_rng(int(sys.argv[1]) if len(sys.argv) > 1 else 0)
    Qs = [float(x) for x in (sys.argv[2].split(',') if len(sys.argv) > 2 else ['10', '100', '1000'])]
    seed_general = None
    if len(sys.argv) > 3:
        seed_general = np.array([float(t) for t in sys.argv[3].split(',')])
    prev_c, prev_g = None, seed_general
    for Q in Qs:
        t0 = time.time()
        # (a) commuting
        cands = [x[FREE] for x in starts(rng, 6)]
        if prev_c is not None:
            cands.insert(0, prev_c)
        bc = (np.inf, None)
        for x0 in cands:
            r = opt(lambda x: obj(embed(x), Q), x0, 3000)
            if r.fun < bc[0]:
                bc = (r.fun, r.x)
        prev_c = bc[1]
        pc = embed(bc[1])
        # (b) general, from the commuting optimum (+ small rotations), the previous general optimum, random starts
        cands = [pc + np.concatenate([[0.0] * 0, np.zeros(20)]) + 0.05 * rng.standard_normal(20) * np.isin(np.arange(20), ANG)]
        if prev_g is not None:
            cands.insert(0, prev_g)
        cands += starts(rng, 5)[3:]
        bg = (np.inf, None)
        for p0 in cands:
            r = opt(lambda p: obj(p, Q), p0, 4000)
            if r.fun < bg[0]:
                bg = (r.fun, r.x)
        prev_g = bg[1]
        print(f"Q={Q:g} [{time.time()-t0:.0f}s]", flush=True)
        rc = report(pc, 'commuting')
        rg = report(bg[1], 'general  ')
        print(f"  ratio general/commuting (T/[W]^dy): {(rg['T']/rg['a2'])/(rc['T']/rc['a2']):.4f}", flush=True)
        print("  general params:", ",".join(f"{t:.6g}" for t in bg[1]), flush=True)

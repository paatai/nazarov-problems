"""sup over constant bias a of T/[W]^dy for the untruncated DP26 weight (dp26_ifs.py), as a function of N (Q ~ 2N)."""
import os
os.environ.setdefault("OMP_NUM_THREADS", "1")
import sys
import numpy as np
from scipy.optimize import minimize_scalar
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from ifs_testing import analyse
from dp26_ifs import dp26_ifs

def ratio(N, a):
    r = analyse(*dp26_ifs(N, a))
    return r['T'] / r['a2'], r['a2'], r

if __name__ == "__main__":
    agrid = np.concatenate([np.geomspace(1e-4, 0.25, 60)])
    print("table T/[W]^dy (rows N, columns a):")
    cols = [0.001, 0.003, 0.01, 0.03, 0.1, 0.25]
    print("       N  " + "  ".join(f"a={a:<6g}" for a in cols))
    for N in (1e2, 1e3, 1e4, 1e5, 1e6, 1e7):
        print(f"{N:8.0e}  " + "  ".join(f"{ratio(N, a)[0]:8.4f}" for a in cols), flush=True)
    print("sup over a (grid of 60 log-spaced values in [1e-4, 1/4], then refined):")
    for N in (1e2, 3e2, 1e3, 3e3, 1e4, 3e4, 1e5, 3e5, 1e6, 3e6, 1e7):
        vals = [ratio(N, a)[0] for a in agrid]
        k = int(np.argmax(vals))
        lo, hi = agrid[max(k - 1, 0)], agrid[min(k + 1, len(agrid) - 1)]
        res = minimize_scalar(lambda a: -ratio(N, a)[0], bounds=(lo, hi), method='bounded', options=dict(xatol=1e-7))
        t, q, r = ratio(N, res.x)
        print(f"  N={N:8.0e}  [W]^dy={q:12.1f}  best a={res.x:.5f}  sup_a T/[W]^dy={t:.4f}  (a*sqrt(N)={res.x*np.sqrt(N):.3f}, a*N={res.x*N:.1f})", flush=True)

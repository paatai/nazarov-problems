"""Broad random-restart search (equal budget per Q) for the sup of T/[W]^dy over self-similar two-child families.
Also records, for the best point, the non-normality of P = <W><V> at I0 and the relative-balance constant of (H_C) along S."""
import os
os.environ.setdefault("OMP_NUM_THREADS", "1")
os.environ.setdefault("OPENBLAS_NUM_THREADS", "1")
import sys
import time
import numpy as np
from scipy.optimize import minimize
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from killer_scan import obj, report, starts, build, evaluate
from ifs_testing import msqrt


def nonnormality(p):
    """||P P^T - P^T P|| / ||P||^2 for P = <W>_{I0}<V>_{I0} (0 iff normal), and the (H_C)-type ratio
    max over children K of lambda_max of <V>_I^{-1/2} Re(<V>_I <W>_K <V>_K) <V>_I^{-1/2} / [W]^dy (C=1 is (H_1))."""
    A1, A2, g1, g2 = build(p)
    r = evaluate(p)
    w, v = r['w'], r['v']
    P = w @ v
    nn = np.linalg.norm(P @ P.T - P.T @ P, 2) / np.linalg.norm(P, 2) ** 2
    si = np.linalg.inv(msqrt(v))
    hc = 0.0
    for A in (A1, A2):
        Ai = np.linalg.inv(A)
        wK, vK = A.T @ w @ A, Ai @ v @ Ai.T
        Z = v @ wK @ vK
        hc = max(hc, np.linalg.eigvalsh(si @ (0.5 * (Z + Z.T)) @ si).max() / r['a2'])
    return nn, hc


if __name__ == "__main__":
    seed = int(sys.argv[1])
    Qs = [float(x) for x in sys.argv[2].split(',')]
    nstart = int(sys.argv[3])
    fev = int(sys.argv[4]) if len(sys.argv) > 4 else 3000
    for Q in Qs:
        rng = np.random.default_rng(seed)
        t0 = time.time()
        vals = []
        best = (np.inf, None)
        for p0 in starts(rng, nstart):
            r = minimize(obj, p0, args=(Q,), method='Nelder-Mead', options=dict(maxfev=fev, adaptive=True))
            r = minimize(obj, r.x, args=(Q,), method='Powell', options=dict(maxfev=fev))
            res = evaluate(r.x)
            if res is not None and res['a2'] <= 1.05 * Q:
                vals.append(res['T'] / res['a2'])
            if r.fun < best[0]:
                best = (r.fun, r.x)
        vals = np.sort(vals)[::-1]
        print(f"Q={Q:g} [{time.time()-t0:.0f}s] {len(vals)} feasible local optima; top T/[W]^dy: "
              + ", ".join(f"{t:.3f}" for t in vals[:8]), flush=True)
        report(best[1], 'best')
        nn, hc = nonnormality(best[1])
        print(f"  best point: non-normality of <W><V> at I0 = {nn:.3f}; max_K lambda(<V>_I^-1/2 Re(<V>_I<W>_K<V>_K)<V>_I^-1/2)/[W] = {hc:.3f}", flush=True)
        print("  params:", ",".join(f"{t:.6g}" for t in best[1]), flush=True)

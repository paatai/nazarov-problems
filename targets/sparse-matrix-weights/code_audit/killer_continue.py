"""Track a (locally) optimal self-similar family in Q by continuation (local Nelder-Mead + Powell from the previous optimum)."""
import os
os.environ.setdefault("OMP_NUM_THREADS", "1")
os.environ.setdefault("OPENBLAS_NUM_THREADS", "1")
import sys
import time
import numpy as np
from scipy.optimize import minimize
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from killer_scan import obj, report

if __name__ == "__main__":
    p = np.array([float(t) for t in sys.argv[1].split(',')])
    Qs = [float(x) for x in sys.argv[2].split(',')]
    fev = int(sys.argv[3]) if len(sys.argv) > 3 else 4000
    for Q in Qs:
        t0 = time.time()
        for _ in range(2):
            r = minimize(obj, p, args=(Q,), method='Nelder-Mead',
                         options=dict(maxfev=fev, xatol=1e-8, fatol=1e-11, adaptive=True))
            r = minimize(obj, r.x, args=(Q,), method='Powell', options=dict(maxfev=fev, xtol=1e-8, ftol=1e-12))
            p = r.x
        print(f"Q={Q:g} [{time.time()-t0:.0f}s]  angles A1=({p[0]:+.4f},{p[3]:+.4f}) A2=({p[4]:+.4f},{p[7]:+.4f}) "
              f"B1={p[10]:+.4f} B2={p[16]:+.4f}", flush=True)
        report(p, 'cont')
    print("final params:", ",".join(f"{t:.6g}" for t in p))

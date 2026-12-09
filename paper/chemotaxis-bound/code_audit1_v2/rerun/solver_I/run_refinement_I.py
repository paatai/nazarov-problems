"""Solver (I) (inner_solver.py, unchanged): stability of the peaks under grid and time-step refinement, and, for point
data, under more angular modes. Default settings: grid hmin_fac = 0.05, ratio = 1.02, hmax = 0.01; dt = s_T / 200;
K = ceil(8 / V^(1/2)). Usage: python3 run_refinement_I.py. Evidence only."""
import time

import numpy as np

from inner_solver import run
from run_table1_I import kpoint

FINE = dict(hmin_fac=0.025, ratio=1.01, hmax=0.005)
CASES = [
    ("ring ", 1e4, 0, "default", {}),
    ("ring ", 1e4, 0, "grid halved", dict(grid_kw=FINE)),
    ("ring ", 1e4, 0, "dt halved", dict(dt_fac=1 / 400.0)),
    ("ring ", 1e6, 0, "default", {}),
    ("ring ", 1e6, 0, "grid halved", dict(grid_kw=FINE)),
    ("ring ", 1e6, 0, "dt halved", dict(dt_fac=1 / 400.0)),
    ("point", 1e4, kpoint(1e4), "default", {}),
    ("point", 1e4, kpoint(1e4), "grid halved", dict(grid_kw=FINE)),
    ("point", 1e4, kpoint(1e4), "dt halved", dict(dt_fac=1 / 400.0)),
    ("point", 1e4, int(np.ceil(1.25 * kpoint(1e4))), "K x 1.25", {}),
]

if __name__ == "__main__":
    for kind, g, K, label, kw in CASES:
        t0 = time.time()
        o = run(g, Tmean=1.0, K=K, **kw)
        print(f"{kind} gamma={g:.0e} K={K:4d} {label:11s} peak={o['peak']:.5f} t_peak={o['t_peak']:.5f} "
              f"r_peak={o['r_peak']:.4f} N={o['N']} ({time.time() - t0:.0f}s)", flush=True)

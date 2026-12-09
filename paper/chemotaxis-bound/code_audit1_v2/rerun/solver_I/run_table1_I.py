"""Solver (I) (inner_solver.py, unchanged): Table 1 (ring and point data, T = 1), the ring peak at gamma = 400
(item (d)), and the T-dependence at gamma = 1e5 (item (e)), with peak times and radii. Mode "extra": the other
ring runs of solver (I) with gamma >= 1e3 (gamma = 3e3; gamma = 1e6 with T = 4, 16, as in extras.py), whose peak
times and radii enter item (d) only.
Reported quantity: max of sup_x rho(x,t) over T - 8 s_T <= t <= T + 30 s_T (s_T = sd of tau_1).
Point data: angular modes k = 0..K, K = ceil(8 / V^(1/2)), V = (4/gamma) log(ell^2 / 1.5^2), as in extras.py.
Usage: python3 run_table1_I.py [ring|point|Tdep|extra|all]   (default: all). Evidence only."""
import sys
import time

import numpy as np

from inner_solver import run


def kpoint(g, T=1.0, Rb=1.5):
    ell2 = 1.0 + T * (g - 8.0) / 2.0
    return int(np.ceil(8.0 / np.sqrt(4.0 / g * np.log(ell2 / Rb ** 2))))


def report(kind, g, T, K):
    t0 = time.time()
    o = run(g, Tmean=T, K=K)
    tau = (o["t_peak"] - T) / o["sigma"]
    print(f"{kind}(I) gamma={g:.0e} T={T:g} K={K} peak={o['peak']:.5f} t_peak={o['t_peak']:.5f} "
          f"(t_peak-T)/s_T={tau:.2f} r_peak={o['r_peak']:.4f} N={o['N']} mass_in={o['mass_in']:.6f} "
          f"({time.time() - t0:.0f}s)", flush=True)


if __name__ == "__main__":
    what = sys.argv[1] if len(sys.argv) > 1 else "all"
    if what in ("ring", "all"):
        for g in [400.0, 1e3, 1e4, 1e5, 1e6]:
            report("RING", g, 1.0, 0)
    if what in ("point", "all"):
        for g in [1e3, 3e3, 1e4, 3e4, 1e5, 3e5, 1e6]:
            report("POINT", g, 1.0, kpoint(g))
    if what in ("Tdep", "all"):
        for T in [1.0, 4.0, 16.0]:
            report("RING", 1e5, T, 0)
        for T in [1.0, 4.0, 16.0]:
            report("POINT", 1e5, T, kpoint(1e5, T))
    if what in ("extra", "all"):
        report("RING", 3e3, 1.0, 0)
        for T in [4.0, 16.0]:
            report("RING", 1e6, T, 0)

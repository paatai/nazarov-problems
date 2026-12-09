"""Solver (II), ring data at T = 1: dependence of the peak on the far-field mesh width h_far = cfar * gamma^-1/2
(cfar = None: radial_fp default h_far = 0.02), on the time step dt = dt_fac * s_T, and on the far-field flux:
"hybrid" (the reported runs: central fluxes for r > 1.5 where the cell Peclet number is <= 1.8, exponentially
fitted fluxes elsewhere) versus "sg" (exponentially fitted fluxes everywhere).
Usage: python3 run_mesh_study_II.py [small|1e6] [nproc]. Evidence only."""
import sys
import time
from multiprocessing import Pool

from radial_fp import simulate

SMALL = [
    (1e3, "hybrid", None, 0.01), (1e3, "hybrid", 1.0, 0.01), (1e3, "hybrid", 0.5, 0.01), (1e3, "hybrid", 0.25, 0.01),
    (1e3, "hybrid", None, 0.005),
    (1e4, "hybrid", 2.0, 0.01), (1e4, "hybrid", 1.0, 0.01), (1e4, "hybrid", 0.5, 0.01), (1e4, "hybrid", 0.25, 0.01),
    (1e4, "hybrid", 1.0, 0.005),
    (1e4, "sg", 2.0, 0.01), (1e4, "sg", 1.0, 0.01), (1e4, "sg", 0.5, 0.01), (1e4, "sg", 0.25, 0.01),
    (1e5, "hybrid", 2.0, 0.01), (1e5, "hybrid", 1.0, 0.01), (1e5, "hybrid", 0.5, 0.01), (1e5, "hybrid", 1.0, 0.005),
]
LARGE = [(1e6, "hybrid", 1.0, 0.02), (1e6, "hybrid", 2.0, 0.01)]


def job(case):
    g, flux, cfar, dt_fac = case
    t0 = time.time()
    o = simulate(g, flux=flux, cfar=cfar, dt_fac=dt_fac)
    hfar = cfar * g ** -0.5 if cfar is not None else 0.02
    return (f"gamma={g:.0e} flux={flux:6s} h_far={hfar:.5f} ({hfar * g ** 0.5:.2f} gamma^-1/2) dt={dt_fac} s_T "
            f"peak={o['peak']:.5f} t_peak={o['t_peak']:.5f} r_peak={o['r_peak']:.4f} N={o['N']} "
            f"({time.time() - t0:.0f}s)")


if __name__ == "__main__":
    which = sys.argv[1] if len(sys.argv) > 1 else "small"
    nproc = int(sys.argv[2]) if len(sys.argv) > 2 else 4
    cases = SMALL if which == "small" else LARGE
    with Pool(nproc) as p:
        for line in p.imap(job, cases):
            print(line, flush=True)

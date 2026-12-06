"""Table 2, solver (II), ring data (inside_rim.py, unchanged): sup over |x| < r1 - delta versus the global sup.
Reported runs: h_far = gamma^-1/2, dt = 0.02 s_T, suprema over T/2 <= t <= T + 10 s_T.
The runs with t_end_sig = 30 and 100 extend the time window for (gamma, T) = (1e5, 1).
Usage: python3 run_table2_II.py [table|long|all]   (default: all). Evidence only."""
import sys

import numpy as np

from inside_rim import main


def s_T(g, T):
    ell2 = 1.0 + T * (g - 8.0) / 2.0
    return np.sqrt(32.0 * (ell2 ** 2 - 1.0) / ((g - 16.0) * (g - 8.0) ** 2))


if __name__ == "__main__":
    what = sys.argv[1] if len(sys.argv) > 1 else "all"
    if what in ("table", "all"):
        for g, T in [(1e4, 1.0), (1e5, 1.0), (1e5, 4.0)]:
            print(f"--- (gamma, T) = ({g:.0e}, {T:g}), window T/2 <= t <= T + 10 s_T, s_T = {s_T(g, T):.6f}", flush=True)
            main(g, T=T, cfar=1.0, dt_fac=0.02, t_end_sig=10.0)
    if what in ("long", "all"):
        for tes in [30.0, 100.0]:
            print(f"--- (gamma, T) = (1e+05, 1), window T/2 <= t <= T + {tes:g} s_T, s_T = {s_T(1e5, 1.0):.6f}", flush=True)
            main(1e5, T=1.0, cfar=1.0, dt_fac=0.02, t_end_sig=tes)

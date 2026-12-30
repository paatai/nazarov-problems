# Curated by Paata Ivanisvili
# Refinement test for lp_tropical.py (pair-sum constraint on): dependence on the grid n and on the ghost radius R.
# The hull constraint alone gives A/(pi/2) <= 1+h in the continuum, so value-(1+h) > 0 measures the discretization error.
import os, sys, time
os.environ.setdefault("OMP_NUM_THREADS", "1")
import numpy as np
from lp_tropical import solve
ns = [int(x) for x in sys.argv[1].split(",")]
Rs = [float(x) for x in sys.argv[2].split(",")]
cases = [(.05, .003), (.03, .003), (.03, .01), (.05, .01), (.1, .003)]
t0 = time.time()
for s2, h in cases:
    for n in ns:
        row = []
        for R in Rs:
            v, res = solve(1 - s2, s2, h, .5, R, n=n, extra=True)
            row.append("R=%g: %s" % (R, "%.4f" % (v / (np.pi / 2)) if res.status == 0 else "status %d" % res.status))
        print("s2", s2, "h", h, "n", n, "| 1+h =", 1 + h, "|", "  ".join(row), "|", round(time.time() - t0), "s", flush=True)

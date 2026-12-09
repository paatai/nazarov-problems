"""Auditor 2: convergence study for the two polynomial witnesses whose re-evaluation lands
close to the rounded-up entries of Table 3 (60 deg n=32: 0.1690; 90 deg n=24: 0.3843).
The sector mass on |z| = r has square-root singularities in r (births of crossing pairs),
so the r-rule converges slowly; we refine the number of r-panels and the angular grid."""
import json
import sys
import numpy as np
from a2_witnesses import sector_ratio, D

for fn, e in [("sector_min_eps60.json", 60), ("sector_min_eps90.json", 90)]:
    d = json.load(open(D + fn))
    c = np.array(d["best_coeffs_re"]) + 1j * np.array(d["best_coeffs_im"])
    for npan, N in [(80, 16384), (160, 16384), (320, 16384), (640, 16384), (640, 32768)]:
        print(f"{fn} deg {len(c)}: r-panels {npan}x10, N={N}: ratio = {sector_ratio(c, e, npan, N):.7f}")
        sys.stdout.flush()

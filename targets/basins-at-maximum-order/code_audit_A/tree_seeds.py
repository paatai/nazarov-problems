# Curated by Paata Ivanisvili
"""Several noise realisations (seeds 1..5) for the trees of tree_flow.py, and short bars (few basins).
Every seed that is run is printed; nothing is selected.  Correction P with decaying coefficients (see correction_tail.py)."""
import numpy as np
from tree_flow import build, analyse, crest_fraction, TREES

h, n = 2.0, 1.5
SHORT = {
    "S1: one bar of half-length 0.5": ([(0.5, .06, [])], 5, 4.5),
    "S2: one bar of half-length 1": ([(1.0, .06, [])], 5.5, 4.5),
    "S3: one bar of half-length 2": ([(2.0, .06, [])], 6, 5),
}
for name, (lev, Rx, Ry) in SHORT.items():
    tr, a, nrm = build(lev, n, h, corr=False)
    for lam in (1e-4, 1e-3, 1e-2):
        M = [analyse(tr, lam, sd, Rx, Ry, grid=0.1, verbose=False) for sd in range(1, 6)]
        print("%s lam=%.0e: |A|/pi = %s; basins met: %s; |p| = %s" % (
            name, lam, " ".join("%.1f" % (r["area"] / np.pi) for r in M), " ".join(str(r["M"]) for r in M),
            " ".join("%.2f" % abs(r["p"]) for r in M)), flush=True)
for name, (lev, Rx, Ry) in TREES.items():
    if name[0] not in "ABC":
        continue
    tr, a, nrm = build(lev, n, h, corr=True)
    for lam in (1e-4, 1e-3):
        M = []
        for sd in range(1, 6):
            r = analyse(tr, lam, sd, Rx, Ry, verbose=False)
            M.append((r["area"] / np.pi, r["M"], crest_fraction(r, tr), r["near"]))
        print("%s lam=%.0e: |A|/pi = %s; basins met: %s; share of crest points that ascend to p: %s; maxima near the crests: %s" % (
            name, lam, " ".join("%.0f" % m[0] for m in M), " ".join(str(m[1]) for m in M),
            " ".join("%.3f" % m[2] for m in M), " ".join(str(m[3]) for m in M)), flush=True)

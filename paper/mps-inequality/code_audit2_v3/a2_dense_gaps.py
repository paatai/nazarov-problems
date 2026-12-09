"""Auditor 2 (v3): all gaps > 1.01 of the density-one optima (Section 8.6), from the out_dense.json written by a rerun of
large_search/dense_C.py in mode "dense" (not stored; usage: python3 a2_dense_gaps.py path/to/out_dense.json)."""
import json
import sys

import numpy as np

d = json.load(open(sys.argv[1]))
for key in sorted(d, key=lambda k: (d[k]["N"], d[k]["V"])):
    r = d[key]
    g = np.diff(np.array(r["lam"]))
    big = np.sort(g[g > 1.01])
    print("N=%d V=%.2f ratio=%.4f total twist=%.3f  #gaps>1.01=%d  sizes: %s" %
          (r["N"], r["V"], r["best"] / r["int"], g.sum() - len(g), big.size, " ".join("%.3f" % x for x in big)))

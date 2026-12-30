# Curated by Paata Ivanisvili
import numpy as np
from slit import test
from crit2 import ok
for r in (1,.8,.6,.5,.45,.4,.35,.3):
    gs=np.r_[1e-7,1e-6,1e-5,np.geomspace(1e-4,.3,60)]
    rows=[(g,test(r,g)[0]) for g in gs if not ok(r,g)]
    w=max(rows,key=lambda t:t[1]); print(f"r={r}: largest uncovered-by-Theorem-1 g={rows[-1][0]:.3f}; worst ratio of (X)+slit lemma {w[1]:.3f} at g={w[0]:.2e}; at the smallest g: {rows[0][1]:.3f}",flush=True)

"""Monte Carlo estimate of sigma^2_BF(2) = lim Var N_BF(box)/area for the planar
Bargmann-Fock field, K(x) = exp(-|x|^2/2) (evidence only).

N_BF(box) = number of nodal components contained in a square box (BMM24 convention),
computed as the number of nodal domains not touching the box boundary.
Usage: python3 bf_variance.py SIDE[,SIDE...] SAMPLES STEP SEED OUTFILE
"""
import json
import sys
import time
import numpy as np
from nodal_tools import BFTorus, count_inner_domains_box

sides = [float(s) for s in sys.argv[1].split(',')]
M = int(sys.argv[2])
h = float(sys.argv[3])
seed = int(sys.argv[4])
outfile = sys.argv[5]
margin = 8.0
rng = np.random.default_rng(seed)
results = []
for B in sides:
    t0 = time.time()
    tor = BFTorus(B + margin, h)
    nb = int(round(B / h)) + 1
    counts = np.empty(M, dtype=np.int64)
    for i in range(M):
        g = tor.sample(rng)
        counts[i] = count_inner_domains_box(g[:nb, :nb])
    area = ((nb - 1) * h) ** 2
    v = counts.var(ddof=1)
    # standard error of the variance from the fourth central moment
    c = counts - counts.mean()
    se_v = np.sqrt(max((c ** 4).mean() - v ** 2, 0) / M)
    r = {'side': (nb - 1) * h, 'step': h, 'samples': M, 'mean_per_area': counts.mean() / area,
         'var_per_area': v / area, 'se_var_per_area': se_v / area,
         'mean': counts.mean(), 'var': v, 'seconds': time.time() - t0}
    results.append(r)
    print(json.dumps(r), flush=True)
    with open(outfile, 'w') as fh:
        json.dump(results, fh, indent=1)

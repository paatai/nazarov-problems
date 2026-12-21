"""Monte Carlo of N(f_n) for Kostlan's ensemble on S^2 (evidence only).

Reports E N/n, Var N/n and the parity check N = n (mod 2) (Prop C(b), m = 2).
Grid: lat-long, rescaled step h (angular step h/sqrt(n)).
Usage: python3 kostlan_s2_variance.py N[,N...] SAMPLES STEP SEED OUTFILE
"""
import json
import sys
import time
import numpy as np
from nodal_tools import KostlanS2, count_components_sphere_latlong

degrees = [int(s) for s in sys.argv[1].split(',')]
M = int(sys.argv[2])
h = float(sys.argv[3])
seed = int(sys.argv[4])
outfile = sys.argv[5]
rng = np.random.default_rng(seed)
results = []
for n in degrees:
    t0 = time.time()
    nth = int(np.ceil(np.pi * np.sqrt(n) / h))
    nth += nth % 2
    nph = 2 * nth
    ks = KostlanS2(n, nth, nph)
    counts = []
    batch = max(1, min(32, 2_000_000 // (nth * nph)))
    while len(counts) < M:
        f, fn, fs = ks.sample(rng, min(batch, M - len(counts)))
        for b in range(f.shape[0]):
            counts.append(count_components_sphere_latlong(f[b], fn[b], fs[b]))
    counts = np.array(counts)
    v = counts.var(ddof=1)
    c = counts - counts.mean()
    se_v = np.sqrt(max((c ** 4).mean() - v ** 2, 0) / M)
    r = {'n': n, 'step': h, 'grid': [nth, nph], 'samples': M, 'mean_over_n': counts.mean() / n,
         'var_over_n': v / n, 'se_var_over_n': se_v / n, 'parity_violations': int(((counts - n) % 2 != 0).sum()),
         'seconds': time.time() - t0}
    results.append(r)
    print(json.dumps(r), flush=True)
    with open(outfile, 'w') as fh:
        json.dump(results, fh, indent=1)

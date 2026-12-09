"""random search: does the ray information (I2) of the BB plan suffice? (LP over relaxed sets)"""
import numpy as np, sys, time
from common import Measure, model_density
from configs import rand_density
from ray_lp import ray_lp
seed = int(sys.argv[1]); ntr = int(sys.argv[2]); Ny = int(sys.argv[3]) if len(sys.argv) > 3 else 400
rng = np.random.default_rng(seed)
xs = np.linspace(0, 1, 100001)
res = []
for tr in range(ntr):
    kappa = float(rng.choice([-1.0, -0.5, 0.0, 0.3, 0.6, 0.9]))
    if rng.uniform() < 0.3:
        # model measure, mapped to (0,1)
        c = 1/kappa if kappa > 0 else 8.0
        ys = xs * c * (0.999 if kappa > 0 else 1)
        dens = model_density(kappa, ys)
        if rng.uniform() < 0.5: dens = dens[::-1]
    else:
        dens, _ = rand_density(rng, kappa, xs)
    mu = Measure(xs, dens)
    ng = int(rng.integers(2, 4))
    pts = np.sort(rng.uniform(0, 1, 2 * ng))
    gaps = [(pts[2*i], pts[2*i+1]) for i in range(ng)]
    if rng.uniform() < 0.3: gaps[0] = (0.0, gaps[0][1])
    if rng.uniform() < 0.3: gaps[-1] = (gaps[-1][0], 1.0)
    C = []
    prev = 0.0
    for (g0, g1) in gaps:
        if g0 > prev + 1e-3: C.append((prev, g0))
        prev = g1
    if prev < 1 - 1e-3: C.append((prev, 1.0))
    if not C: continue
    delta = float(rng.uniform(0.15, 0.9))
    r = ray_lp(mu, C, delta, kappa, Ny=Ny, mode='I2')
    if r.get('status', 1) != 0: continue
    res.append((r['ratio'], kappa, delta, len(C), tr))
res.sort(reverse=True)
for w in res[:10]:
    print("ratio=%.4f kappa=%.2f delta=%.3f ncompC=%d trial=%d" % w)
print("n=", len(res))

"""random search with the fast ray LP: does (I2) suffice? also record the (H_T)-free 'full' value."""
import numpy as np, sys, time
from common import Measure, model_density
from configs import rand_density
from ray_lp2 import ray_lp2
seed = int(sys.argv[1]); ntr = int(sys.argv[2]); maxg = int(sys.argv[3]) if len(sys.argv) > 3 else 4
rng = np.random.default_rng(seed)
xs = np.linspace(0, 1, 100001)
res = []
t0 = time.time()
for tr in range(ntr):
    kappa = float(rng.choice([-1.0, -0.5, 0.0, 0.3, 0.6, 0.9]))
    if rng.uniform() < 0.4:
        c = 1/kappa if kappa > 0 else float(rng.uniform(3, 12))
        ys = xs * c * (0.999 if kappa > 0 else 1)
        dens = model_density(kappa, ys)
        if rng.uniform() < 0.5: dens = dens[::-1]
    else:
        dens, _ = rand_density(rng, kappa, xs)
    mu = Measure(xs, dens)
    ng = int(rng.integers(2, maxg + 1))
    pts = np.sort(rng.uniform(0, 1, 2 * ng))
    gaps = [(pts[2*i], pts[2*i+1]) for i in range(ng)]
    if rng.uniform() < 0.5: gaps[0] = (0.0, gaps[0][1])
    if rng.uniform() < 0.3: gaps[-1] = (gaps[-1][0], 1.0)
    C = []; prev = 0.0
    for (g0, g1) in gaps:
        if g0 > prev + 1e-3: C.append((prev, g0))
        prev = g1
    if prev < 1 - 1e-3: C.append((prev, 1.0))
    if not C: continue
    delta = float(rng.uniform(0.1, 0.95))
    r = ray_lp2(mu, C, delta, kappa, Nu=3000, Nm=1500, mode='I2')
    if r.get('status', 1) != 0: continue
    res.append((r['ratio'], kappa, delta, len(C), tr, r['excess']))
res.sort(reverse=True)
for w in res[:8]:
    print("ratio=%.5f kappa=%.2f delta=%.3f ncompC=%d trial=%d excess=%.2e" % w)
print("n=", len(res), "violations(ratio>1+1e-4):", sum(1 for w in res if w[0] > 1 + 1e-4), f"({time.time()-t0:.0f}s)")

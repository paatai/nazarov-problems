import numpy as np, sys
from common import Measure, model_density
from configs import rand_density
from pieces_R import R_bound
from ray_lp2 import ray_lp2
rng = np.random.default_rng(int(sys.argv[1])); ntr = int(sys.argv[2])
xs = np.linspace(0, 1, 100001)
worst = 0; minshare = 1; lpgap = -1; cnt = {}
for tr in range(ntr):
    kappa = float(rng.choice([-1.0, -0.5, 0.0, 0.3, 0.6, 0.9]))
    dens, _ = rand_density(rng, kappa, xs); mu = Measure(xs, dens)
    ng = int(rng.integers(1, 7)); pts = np.sort(rng.uniform(0, 1, 2 * ng))
    gaps = [(pts[2*i], pts[2*i+1]) for i in range(ng)]
    if rng.uniform() < 0.4: gaps[0] = (0.0, gaps[0][1])
    if rng.uniform() < 0.3: gaps[-1] = (gaps[-1][0], 1.0)
    C = []; prev = 0.0
    for (g0, g1) in gaps:
        if g0 > prev + 1e-3: C.append((prev, g0))
        prev = g1
    if prev < 1 - 1e-3: C.append((prev, 1.0))
    if not C: continue
    delta = float(rng.uniform(0.1, 0.95))
    s, tot, target, share, P = R_bound(mu, C, delta, kappa)
    for p in P: cnt[p[0]] = cnt.get(p[0], 0) + 1
    worst = max(worst, tot / target); minshare = min(minshare, share)
    if tr % 10 == 0:
        r = ray_lp2(mu, C, delta, kappa, Nu=3000, Nm=1500, mode='I2')
        if r.get('status', 1) == 0: lpgap = max(lpgap, (r['muB'] - tot) / target)
print('max (sum of piece bounds)/(1-phi(s)) =', worst, ' min(W - w/(1-s)) =', minshare,
      ' max (LP value - piece sum)/target =', lpgap, ' piece types:', cnt)

import numpy as np, sys, time
from common import Measure, model_density
from configs import rand_density
from ray_lp import ray_lp
seed = int(sys.argv[1]); target = [int(t) for t in sys.argv[2].split(',')]
rng = np.random.default_rng(seed)
xs = np.linspace(0, 1, 100001)
for tr in range(max(target) + 1):
    kappa = float(rng.choice([-1.0, -0.5, 0.0, 0.3, 0.6, 0.9]))
    if rng.uniform() < 0.3:
        c = 1/kappa if kappa > 0 else 8.0
        ys = xs * c * (0.999 if kappa > 0 else 1)
        dens = model_density(kappa, ys); ismodel = True
        if rng.uniform() < 0.5: dens = dens[::-1]
    else:
        dens, _ = rand_density(rng, kappa, xs); ismodel = False
    mu = Measure(xs, dens)
    ng = int(rng.integers(2, 4))
    pts = np.sort(rng.uniform(0, 1, 2 * ng))
    gaps = [(pts[2*i], pts[2*i+1]) for i in range(ng)]
    if rng.uniform() < 0.3: gaps[0] = (0.0, gaps[0][1])
    if rng.uniform() < 0.3: gaps[-1] = (gaps[-1][0], 1.0)
    C = []; prev = 0.0
    for (g0, g1) in gaps:
        if g0 > prev + 1e-3: C.append((prev, g0))
        prev = g1
    if prev < 1 - 1e-3: C.append((prev, 1.0))
    delta = float(rng.uniform(0.15, 0.9))
    if tr in target and C:
        print(f"trial {tr}: kappa={kappa} delta={delta:.4f} model={ismodel} C={[(round(a,4),round(b,4)) for a,b in C]}")
        for Ny in [400, 1000, 2500]:
            t0 = time.time()
            r = ray_lp(mu, C, delta, kappa, Ny=Ny, mode='I2')
            rf = ray_lp(mu, C, delta, kappa, Ny=min(Ny, 1000), mode='full') if Ny <= 1000 else None
            print(f"   Ny={Ny}: I2 ratio={r['ratio']:.4f} muB={r['muB']:.5f} bound={r['bound']:.5f}" + (f"  | full-core ratio={rf['ratio']:.4f}" if rf else "") + f" ({time.time()-t0:.1f}s)")

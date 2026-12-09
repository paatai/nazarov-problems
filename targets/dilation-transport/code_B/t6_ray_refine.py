import numpy as np, time
from common import Measure, model_density
from ray_lp import ray_lp
L = 10.0
xs = np.linspace(0, L, 400001)
mu = Measure(xs, model_density(0.0, xs))
for Ny in [250, 500, 1000, 2000]:
    t0 = time.time()
    r = ray_lp(mu, [(0.0, 2.0), (3.0, L)], 0.5, 0.0, Ny=Ny, mode='I2')
    print(f"Ny={Ny}: muB={r['muB']:.6f} bound={r['bound']:.6f} ratio={r['ratio']:.5f} ({time.time()-t0:.1f}s)")

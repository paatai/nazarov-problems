import numpy as np, time
from common import Measure, model_density
from ray_lp2 import ray_lp2
from ray_lp import ray_lp
L = 10.0
xs = np.linspace(0, L, 400001)
mu = Measure(xs, model_density(0.0, xs))
delta = 0.5
cases = {
 'one boundary gap C=[1,L)': [(1.0, L)],
 'one interior gap C=[0,2]u[3,L)': [(0.0, 2.0), (3.0, L)],
 'boundary+interior C=[1,3]u[4,L)': [(1.0, 3.0), (4.0, L)],
 'three comps C=[0.3,1]u[1.6,2.2]u[3,L)': [(0.3, 1.0), (1.6, 2.2), (3.0, L)],
}
for name, C in cases.items():
    for (Nu, Nm) in [(2000, 1000), (8000, 4000)]:
        for mode in ['I2', 'full']:
            t0 = time.time()
            r = ray_lp2(mu, C, delta, 0.0, Nu=Nu, Nm=Nm, mode=mode)
            print(f"{name:40s} N={Nu}+{Nm} {mode:4s}: ratio={r['ratio']:.5f} muB={r['muB']:.6f} bound={r['bound']:.6f} ncons={r['ncons']} ({time.time()-t0:.1f}s)")

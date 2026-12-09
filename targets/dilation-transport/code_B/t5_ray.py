import numpy as np, time
from common import Measure, model_density
from ray_lp import ray_lp
L = 10.0
xs = np.linspace(0, L, 200001)
mu = Measure(xs, model_density(0.0, xs))
delta = 0.5
cases = {
 'one boundary gap C=[1,L)': [(1.0, L)],
 'one interior gap C=[0,2]u[3,L)': [(0.0, 2.0), (3.0, L)],
 'boundary+interior C=[1,3]u[4,L)': [(1.0, 3.0), (4.0, L)],
 'boundary+interior C=[0.5,1.5]u[3,L)': [(0.5, 1.5), (3.0, L)],
 'three comps C=[0.3,1]u[1.6,2.2]u[3,L)': [(0.3, 1.0), (1.6, 2.2), (3.0, L)],
}
for name, C in cases.items():
    for mode in ['I1', 'I2']:
        t0 = time.time()
        r = ray_lp(mu, C, delta, 0.0, Ny=500, mode=mode)
        print(f"{name:42s} {mode}: muB={r['muB']:.5f} bound={r['bound']:.5f} ratio={r['ratio']:.4f} ncons={r['ncons']} ({time.time()-t0:.1f}s)")

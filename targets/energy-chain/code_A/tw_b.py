"""Peak of the front from level 1 (forcing f=1) into a constant state b."""
import numpy as np
from chain import run

dt = 0.005
T = 120.0
N = 500
nsteps = int(T / dt)
for b in [0.0, 0.05, 0.1, 0.15, 0.2, 0.25, 0.3, 0.35, 0.4, 0.5, 0.6, 0.7, 0.8, 0.9, 0.95]:
    u, sm, gm = run(np.full(N, b), np.ones(nsteps), dt, 1000000)
    # stationary peak: look at sites in the middle
    print(f"b={b:.2f}: peak (sites 100-200) = {sm[100:200].max():.5f}, (sites 200-300) = {sm[200:300].max():.5f}")

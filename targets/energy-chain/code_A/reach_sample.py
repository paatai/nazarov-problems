"""Sample (approximately) reachable windows (u_{j-1},u_j,u_{j+1},u_{j+2}) from random scenarios
and save the binned maxima / windows for later analysis."""
import numpy as np, sys
from chain import run_snap

rng = np.random.default_rng(int(sys.argv[1]) if len(sys.argv) > 1 else 0)
dt = 0.02
T = 30.0
N = 150
nsteps = int(T / dt)
W = []
for rep in range(400):
    kind = rng.integers(0, 4)
    if kind == 0:
        u0 = rng.integers(0, 2, N).astype(float)
    elif kind == 1:
        u0 = rng.random(N)
    elif kind == 2:
        u0 = np.zeros(N); L = rng.integers(0, 40); u0[L:] = rng.integers(0, 2, N - L) * rng.random()
    else:
        u0 = (rng.random(N) < rng.random()) * 1.0
    # random bang-bang forcing with random block lengths
    f = np.empty(nsteps); i = 0; val = rng.integers(0, 2)
    while i < nsteps:
        ln = int(rng.exponential(rng.choice([0.3, 1.0, 3.0, 10.0])) / dt) + 1
        f[i:i + ln] = val if rng.random() < 0.8 else rng.random(); i += ln; val = 1 - val
    snaps = run_snap(u0, f, dt, 5)
    S = snaps[:, : N - 50]
    # windows (j-1, j, j+1, j+2) for j=1..
    w = np.stack([S[:, :-3], S[:, 1:-2], S[:, 2:-1], S[:, 3:]], axis=-1).reshape(-1, 4)
    # keep only windows where u_j > 0.9 to limit memory, plus a random subsample
    keep = (w[:, 1] > 0.9) | (rng.random(w.shape[0]) < 0.01)
    W.append(w[keep].astype(np.float32))
W = np.concatenate(W)
np.save(f"reach_{sys.argv[1] if len(sys.argv) > 1 else 0}.npy", W)
print(W.shape, W[:, 1].max())

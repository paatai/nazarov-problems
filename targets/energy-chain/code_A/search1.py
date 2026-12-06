"""Adversarial search: maximize sup_{j,t} u_j(t) over initial data in [0,1] (first L sites) and
bang-bang forcing, by random restarts + greedy coordinate flips."""
import numpy as np, sys, time
from chain import run

dt = 0.02
T = 40.0
N = 260
nsteps = int(T / dt)
rng = np.random.default_rng(int(sys.argv[1]) if len(sys.argv) > 1 else 0)
L = 30          # number of free initial sites
K = 20          # number of forcing blocks
blk = nsteps // K


def objective(x, fb):
    u0 = np.zeros(N); u0[:L] = x
    f = np.repeat(fb, blk)
    f = np.concatenate([f, np.full(nsteps - f.size, fb[-1])])
    u, sm, gm = run(u0, f, dt, 1000000)
    return sm[: N - 60].max()


best = -1
for rep in range(40):
    x = rng.integers(0, 2, L).astype(float)
    fb = rng.integers(0, 2, K).astype(float)
    val = objective(x, fb)
    improved = True
    while improved:
        improved = False
        for i in rng.permutation(L + K):
            if i < L:
                x[i] = 1 - x[i]
            else:
                fb[i - L] = 1 - fb[i - L]
            v = objective(x, fb)
            if v > val + 1e-9:
                val = v; improved = True
            else:
                if i < L:
                    x[i] = 1 - x[i]
                else:
                    fb[i - L] = 1 - fb[i - L]
    if val > best:
        best = val
        print(rep, round(val, 5), "x=", "".join(str(int(a)) for a in x), "f=", "".join(str(int(a)) for a in fb), flush=True)
print("best", best)

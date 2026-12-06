"""CMA-ES adversarial search: maximize sup_{j,t} u_j(t) over
  - initial data x_j in [0,1] on the first L sites, then a periodic tail pattern of period P (values in [0,1]),
  - forcing f piecewise constant on K blocks of length T/K (values in [0,1]).
usage: python3 search_cma.py seed L P K T
"""
import numpy as np, sys, cma
from chain import run

seed, L, P, K, T = int(sys.argv[1]), int(sys.argv[2]), int(sys.argv[3]), int(sys.argv[4]), float(sys.argv[5])
dt = 0.02
N = int(3.2 * T) + L + 60
nsteps = int(T / dt)
blk = max(nsteps // K, 1)


def decode(z):
    v = np.clip(z, 0, 1)
    x = v[:L]; tail = v[L:L + P]; fb = v[L + P:]
    return x, tail, fb


def objective(z):
    x, tail, fb = decode(z)
    u0 = np.zeros(N); u0[:L] = x
    if P > 0:
        u0[L:] = np.resize(tail, N - L)
    f = np.repeat(fb, blk)
    f = np.concatenate([f, np.full(max(nsteps - f.size, 0), fb[-1])])[:nsteps]
    u, sm, gm = run(u0, f, dt, 10 ** 9)
    return -sm[: N - 50].max()


rng = np.random.default_rng(seed)
dim = L + P + K
best = (0, None)
for restart in range(6):
    z0 = rng.random(dim)
    es = cma.CMAEvolutionStrategy(z0, 0.3, {'seed': seed * 100 + restart, 'verbose': -9, 'maxfevals': 6000,
                                             'bounds': [-0.2, 1.2]})
    while not es.stop():
        Z = es.ask()
        es.tell(Z, [objective(z) for z in Z])
    val = -es.result.fbest
    if val > best[0]:
        best = (val, np.clip(es.result.xbest, 0, 1))
    print(f"restart {restart}: {val:.5f}  best so far {best[0]:.5f}", flush=True)
x, tail, fb = decode(best[1])
print("BEST", best[0])
print("x=", np.round(x, 3).tolist())
print("tail=", np.round(tail, 3).tolist())
print("f=", np.round(fb, 3).tolist())

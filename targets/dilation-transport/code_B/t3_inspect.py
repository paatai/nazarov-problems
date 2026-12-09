import numpy as np, sys
from common import Measure, kconcave_density
from vt_greedy import greedy
seed = int(sys.argv[1]); target_trial = int(sys.argv[2]); N = int(sys.argv[3]) if len(sys.argv) > 3 else 4000
ngrid = int(sys.argv[4]) if len(sys.argv) > 4 else 100001
rng = np.random.default_rng(seed)
xs0 = np.linspace(0, 1, 100001)
def rand_density(kappa, xs):
    m = rng.integers(1, 4)
    if kappa > 0 or kappa == 0:
        hs = []
        for _ in range(m):
            sl = rng.normal() * 4; c = rng.uniform(0.5, 2); x0 = rng.uniform(0, 1)
            hs.append((c, sl, x0))
        h = np.min([c + sl * (xs - x0) for (c, sl, x0) in hs], axis=0)
        if kappa == 0:
            return kconcave_density(0, xs, h * rng.uniform(1, 6)), hs
        h = h - h.min() + rng.uniform(0.01, 0.5)
        return kconcave_density(kappa, xs, h), hs
    else:
        hs = []
        for _ in range(m):
            sl = rng.normal() * 4; c = rng.uniform(0.2, 1); x0 = rng.uniform(0, 1)
            hs.append((c, sl, x0))
        h = np.max([c + sl * (xs - x0) for (c, sl, x0) in hs], axis=0); h = h - h.min() + rng.uniform(0.02, 0.5)
        return kconcave_density(kappa, xs, h), hs
for trial in range(target_trial + 1):
    kappa = rng.choice([-1.0, -0.5, 0.0, 0.3, 0.6, 0.9])
    st = rng.bit_generator.state
    dens, hs = rand_density(kappa, xs0)
    if trial == target_trial:
        rng.bit_generator.state = st
        xs = np.linspace(0, 1, ngrid)
        dens, hs = rand_density(kappa, xs)
        mu = Measure(xs, dens)
    m = rng.integers(1, 6)
    pts = np.sort(rng.uniform(0, 1, 2 * m)); lens = rng.uniform(0.005, 0.08, m)
    B = sorted([(pts[2*i], min(pts[2*i] + lens[i], 1.0)) for i in range(m)])
    Bm = []
    for l, r in B:
        if Bm and l <= Bm[-1][1] + 1e-9: Bm[-1] = (Bm[-1][0], max(Bm[-1][1], r))
        else: Bm.append((l, r))
    delta = rng.uniform(0.15, 0.9)
print("kappa", kappa, "delta", delta, "B", [(round(a,4), round(b,4)) for a,b in Bm], "density pieces", hs)
r = greedy(mu, Bm, delta, kappa, N=N, return_all=True)
print({k: r[k] for k in ['s','obj','target','muA','Etau','taumax','ncomp']})
print("C components", r['Cints'])
x, T, tau, Z = r['x'], r['T'], r['tau'], r['Z']
for q in np.linspace(0, len(x)-1, 25).astype(int):
    print(f"x={x[q]:.4f} T={T[q]:.4f} tau={tau[q]:.4f} Z={Z[q]:.4f}")

"""random test of the greedy variable-time BB plan: is int g(tau) dmu_C >= phi(mu(C)) ?"""
import numpy as np, sys
from common import Measure, kconcave_density
from vt_greedy import greedy
rng = np.random.default_rng(int(sys.argv[1]) if len(sys.argv) > 1 else 0)
xs = np.linspace(0, 1, 100001)

def rand_density(kappa):
    m = rng.integers(1, 4)
    if kappa > 0 or kappa == 0:
        # concave PL: min of affine
        hs = []
        for _ in range(m):
            sl = rng.normal() * 4; c = rng.uniform(0.5, 2)
            x0 = rng.uniform(0, 1)
            hs.append(c + sl * (xs - x0))
        h = np.min(hs, axis=0)
        if kappa == 0:
            return kconcave_density(0, xs, h * rng.uniform(1, 6))
        h = h - h.min() + rng.uniform(0.01, 0.5)
        return kconcave_density(kappa, xs, h)
    else:
        hs = []
        for _ in range(m):
            sl = rng.normal() * 4; c = rng.uniform(0.2, 1)
            x0 = rng.uniform(0, 1)
            hs.append(c + sl * (xs - x0))
        h = np.max(hs, axis=0); h = h - h.min() + rng.uniform(0.02, 0.5)
        return kconcave_density(kappa, xs, h)

worst = []
for trial in range(int(sys.argv[2]) if len(sys.argv) > 2 else 60):
    kappa = rng.choice([-1.0, -0.5, 0.0, 0.3, 0.6, 0.9])
    mu = Measure(xs, rand_density(kappa))
    m = rng.integers(1, 6)
    pts = np.sort(rng.uniform(0, 1, 2 * m))
    lens = rng.uniform(0.005, 0.08, m)
    B = []
    for i in range(m):
        c = pts[2*i]
        B.append((c, min(c + lens[i], 1.0)))
    # merge overlaps
    B.sort(); Bm = []
    for l, r in B:
        if Bm and l <= Bm[-1][1] + 1e-9:
            Bm[-1] = (Bm[-1][0], max(Bm[-1][1], r))
        else:
            Bm.append((l, r))
    delta = rng.uniform(0.15, 0.9)
    r = greedy(mu, Bm, delta, kappa, N=4000)
    if r['s'] <= 0 or not np.isfinite(r['s']):
        continue
    ratio_gap = (r['obj'] - r['target'])
    slack = r['muA'] - r['target']
    worst.append((ratio_gap, slack, kappa, delta, len(Bm), r['ncomp'], r['Etau'], trial))
worst.sort()
for w in worst[:12]:
    print("obj-target=%.5f  slack(muA-target)=%.5f  kappa=%.2f delta=%.3f nB=%d ncompC=%d Etau=%.3f trial=%d" % w)
print("n=", len(worst), " fails:", sum(1 for w in worst if w[0] < -1e-4))

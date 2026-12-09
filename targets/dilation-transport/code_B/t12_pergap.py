import numpy as np, sys
from common import Measure, model_density
from configs import rand_density
from pergap import pergap_sum
seed = int(sys.argv[1]); ntr = int(sys.argv[2])
rng = np.random.default_rng(seed)
xs = np.linspace(0, 1, 100001)
out = {'onlyI': [], 'withLR': []}
for tr in range(ntr):
    kappa = float(rng.choice([-1.0, -0.5, 0.0, 0.3, 0.6, 0.9]))
    dens, _ = rand_density(rng, kappa, xs)
    mu = Measure(xs, dens)
    ng = int(rng.integers(1, 6))
    # small gaps spread out (to get type I) or random
    if rng.uniform() < 0.5:
        cs = np.sort(rng.uniform(0, 1, ng)); w = rng.uniform(0.002, 0.03, ng)
        gaps = [(max(c - x, 0), min(c + x, 1)) for c, x in zip(cs, w)]
    else:
        pts = np.sort(rng.uniform(0, 1, 2 * ng)); gaps = [(pts[2*i], pts[2*i+1]) for i in range(ng)]
    if rng.uniform() < 0.3: gaps[0] = (0.0, gaps[0][1])
    C = []; prev = 0.0
    for (g0, g1) in sorted(gaps):
        if g0 > prev + 1e-3: C.append((prev, g0))
        prev = max(prev, g1)
    if prev < 1 - 1e-3: C.append((prev, 1.0))
    if not C: continue
    delta = float(rng.uniform(0.1, 0.95))
    tot, chi, types, s, g = pergap_sum(mu, C, delta, kappa)
    key = 'onlyI' if all(t in ('I', 'Lb', 'Rb') for t in types) else 'withLR'
    out[key].append((tot / chi, kappa, delta, ''.join(t[0] if len(t) == 1 else t for t in types), tr))
for key in out:
    L = sorted(out[key], reverse=True)
    print(key, 'n=', len(L), 'max ratio', L[0][0] if L else None, 'n(ratio>1+1e-6)=', sum(1 for w in L if w[0] > 1 + 1e-6))
    for w in L[:5]: print('   ratio=%.5f kappa=%.2f delta=%.3f types=%s trial=%d' % w)

# Curated by Paata Ivanisvili
import sys, math
sys.path.insert(0, '.')
import numpy as np
from cost import psi_minus_nu, delta_series, cost, threshold_intervals
from cost import greedy
from flint import arb, ctx
rng = np.random.default_rng(5)
beta = 0.15
A = float(sys.argv[1]); TR = int(sys.argv[2])
for s in (2, 4, 8):
    for q in (1, 2, 3):
        ks = [10 * s * 4 ** i for i in range(q)]
        if ks[-1] + s > 1100: break
        blocks = [list(range(k, k + s)) for k in ks]
        K = sorted({x for B in blocks for x in B}); n = len(K)
        rat = (0, 0, 0)
        for trial in range(TR):
            if trial % 3 == 0:
                comp = threshold_intervals(K, rng.uniform(0, 6.3, n), beta)
            elif trial % 3 == 1:
                m = 6 * q; c0 = rng.uniform(0, 1)
                cen = np.sort((c0 + rng.uniform(0.02, 0.5) * rng.uniform(0, 1, m)) % 1.0); w = rng.dirichlet(np.ones(m)) * beta * 0.5
                comp = [(a, a + l) for a, l in zip(cen, w)]
                comp = [(a, min(b, comp[i + 1][0] - 1e-6)) if i + 1 < m else (a, b) for i, (a, b) in enumerate(comp)]
            else:
                m = max(8, ks[-1] // 3)
                cen = np.sort(rng.uniform(0, 1, m)); w = rng.dirichlet(np.ones(m)) * beta
                comp = [(a, a + l) for a, l in zip(cen, w)]
                comp = [(a, min(b, comp[i + 1][0] - 1e-9)) if i + 1 < m else (a, b) for i, (a, b) in enumerate(comp)]
            l = A * n; ctx.prec = int(500 + 5 * l / math.log(2))
            bt, sm = psi_minus_nu(comp, max(K))
            d = delta_series(sm, l, max(K))
            P = math.sqrt(float(sum((abs(z) ** 2 for z in d), arb(0)).mid()))
            ex = cost(d, K); gr = greedy(d, blocks)
            lp = math.log(P)
            if lp > 0:
                if math.log(ex) / lp > rat[0]:
                    rat = (math.log(ex) / lp, rat[1], trial)
                rat = (rat[0], max(rat[1], math.log(gr) / lp), rat[2])
        print("A=%g s=%d blocks at %s: max log cost/log P %.3f (set %d), max log greedy/log P %.3f" % (A, s, ks, rat[0], rat[2], rat[1]), flush=True)

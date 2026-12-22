# Curated by Paata Ivanisvili
# NOTE_integrated_positivity.md, experiment (b): random clusters, smallest correlation of R^s rho and K_W*rho in L^2(rho) (usage: python3 clusters.py seed; seed 3 was used)
import numpy as np, sys, time
from corr import mix, fields_corr
from scipy.optimize import minimize
rng = np.random.default_rng(int(sys.argv[1])); t0 = time.time()
for s, k1, k2 in ((1.45, 0.1, 8.0), (1.45, 1.5, 1.5), (1.45, 0.9, 1.5), (1.45, 0.9, 1.9), (1.49, 0.1, 1.95)):
    As, Cs = mix(s, s, 26, -13, 13); Aw, Cw = mix(s+k1, s+k2, 26, -13, 13); vals = []
    for N, cnt in ((2, 150), (3, 250), (4, 120)):
        for _ in range(cnt):
            p = np.concatenate([rng.normal(size=N)*2, rng.uniform(-2.5, 1.5, size=N), (rng.normal(size=(N, 3))*np.exp(rng.uniform(-1.5, 2.5, size=(N, 1)))).ravel()]); vals.append((fields_corr(p, N, As, Cs, Aw, Cw), N, p))
    vals.sort(key=lambda v: v[0]); f, N, p = vals[0]
    r = minimize(fields_corr, p, args=(N, As, Cs, Aw, Cw), method='L-BFGS-B', options=dict(maxiter=25), bounds=[(-5, 5)]*N+[(-3, 2.5)]*N+[(-25, 25)]*(3*N))
    print('s=%.2f kappa_1=%.1f kappa_2=%.2f: smallest correlation in %d random configurations (2-4 blobs) %.4f, after local minimization %.4f; negative: %d  (%.0fs)' % (s, k1, k2, len(vals), f, r.fun, sum(v[0] < 0 for v in vals), time.time()-t0), flush=True)

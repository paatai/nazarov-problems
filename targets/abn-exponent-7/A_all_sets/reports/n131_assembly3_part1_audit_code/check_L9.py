# Curated by Paata Ivanisvili
# ASSEMBLY_3_B.md, Lemma 9: for a finite union Omega, W = {u_Omega > lambda}, h <= kappa' lambda/4, kappa' <= 1/2: |W_h minus Omega| <= 4 kappa' |Omega| (W_h: points at distance < h/2 from W). Random Omega with many small gaps.
import numpy as np, time
from martin import Martin
rng = np.random.default_rng(2); worst = 0; t0 = time.time(); n = 0; worst2 = 9
while time.time()-t0 < 60:
    N = int(rng.integers(3, 14)); l = np.exp(rng.uniform(-4, 1, N)); scale = np.exp(rng.uniform(-9, -1)); g = scale*np.exp(rng.uniform(-3, 3, N-1)); a = np.concatenate([[0], np.cumsum(l[:-1]+g)]); I = [(a[i], a[i]+l[i]) for i in range(N)]
    try: M = Martin(I, n=1500)
    except Exception: continue
    um = M.max(); n += 1
    for kp in (.5, .2, .05):
        for q in (.02, .1, .3, .6):
            lam = q*um; h = kp*lam/4; tot = 0.
            for i in range(N-1):                                # gap between component i and i+1
                L, R = I[i][1], I[i+1][0]; x, u = M.at(i); k = np.flatnonzero(u > lam); dl = L-x[k[-1]] if len(k) else np.inf; x, u = M.at(i+1); k = np.flatnonzero(u > lam); dr = x[k[0]]-R if len(k) else np.inf
                tot += min(R-L, max(0, h/2-dl)+max(0, h/2-dr))
            for j, end in ((0, 0), (N-1, 1)): x, u = M.at(j); k = np.flatnonzero(u > lam); tot += max(0, h/2-((x[k[0]]-I[0][0]) if end == 0 else (I[-1][1]-x[k[-1]]))) if len(k) else 0
            worst = max(worst, tot/(4*kp*l.sum()))
print(f'{n} random unions, 12 choices of (kappa\', lambda) each: largest |W_h minus Omega|/(4 kappa\' |Omega|) = {worst:.3f} (claim <= 1)')

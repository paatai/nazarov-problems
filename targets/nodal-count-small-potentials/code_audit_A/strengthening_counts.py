# Curated by Paata Ivanisvili
"""Whole clusters for the potentials V_p of the auditor's strengthening (average (1 - w2^(2p)) cos 2phi).
usage: strengthening_counts.py p n L t ppw step      (every step-th eigenfunction of the n-th cluster of -Delta + t V_p; L = 0: compression)"""
import sys, time, numpy as np
from sphere_nodal import *
from main_counts import eigen
from strengthening_symbolic import coeffs
p, n, L = map(int, sys.argv[1:4]); t = float(sys.argv[4]); ppw, step = int(sys.argv[5]), int(sys.argv[6])
t0 = time.time(); terms = []
for k, q in enumerate(coeffs(p)): terms += [(float(q), (2, 2 * k, 0)), (-float(q), (0, 2 * k, 2))]
B, mu, vec = eigen(n, terms, t, L)
res = []
for j in range(0, len(mu), step):
    D, info = count(B, vec[j][1], ppw); res.append((mu[j], info["resolved"], D, info["unresolved_area"]))
r = np.array(res); d = r[:, 1] / n ** 2
qs = np.quantile(d, [0.25, 0.5, 0.75, 0.9, 1.0])
print(f"p={p} n={n} L={L} t={t}: {len(r)} of {len(mu)} eigenfunctions; D/n^2 (domains with |f|>1e-10 max): mean {d.mean():.4f}, quartiles {qs[0]:.4f} {qs[1]:.4f} {qs[2]:.4f}, 90% {qs[3]:.4f}, max {qs[4]:.4f}; mean D/n {r[:,1].mean()/n:.2f}; "
      f"functions with an unresolved region: {int(np.sum(r[:,3]>0))} (largest area fraction {r[:,3].max():.3f}); shifts in [{mu[0]:.3f},{mu[-1]:.3f}] [{time.time()-t0:.0f}s]", flush=True)
for a, b in ((-1, -0.9), (-0.9, -0.5), (-0.5, -0.1), (-0.1, 0.1), (0.1, 0.5), (0.5, 0.9), (0.9, 1)):
    m = (r[:, 0] >= a) & (r[:, 0] < b)
    if m.any(): print(f"    shift in [{a},{b}): {m.sum():3d} functions, D/n^2 mean {d[m].mean():.4f} max {d[m].max():.4f}, D/n mean {r[m,1].mean()/n:.2f}, all labels D/n^2 mean {np.mean(r[m,2])/n**2:.4f}")

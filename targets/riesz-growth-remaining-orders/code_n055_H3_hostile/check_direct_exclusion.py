# Curated by Paata Ivanisvili
# Independent confirmation of Theorem H4 (N055): if the multipliers for the pair (s-kappa',s), kappa' = 2-2e' with 1-gamma < e' < 1,
# gamma = s-floor(s), are positive, then the averaged bound with weight r^{kappa'}, kappa' < 2gamma, excludes planes of dimension floor(s)
# directly (h_{-kappa'}(H_P) = infinity). For each (d,s) we look for an admissible e' in (1-gamma,1).
import numpy as np
from check_phases import phases
for s in [3.1, 3.3, 3.5, 3.7, 3.9, 4.1, 4.3, 4.5, 4.7, 4.9, 5.3, 5.5, 5.7, 5.9]:
    gam = s-np.floor(s); row = []
    for d in [7, 8, 10, 12, 14, 15, 20, 30, 50, 100, 200]:
        if not s < d-1 or not (s <= 5 or s >= d-3 or d <= 15): continue
        ok = False
        for e in np.linspace(1-gam+0.01, 0.985, 4):
            lo, hi, mx = phases(d, s, e, lmax=40)
            if lo > 0 and hi > 0 and mx < np.pi: ok = True; break
        row.append("%d:%s" % (d, "yes" if ok else "no"))
    print("s = %.1f (1-gamma = %.1f) " % (s, 1-gam), " ".join(row))

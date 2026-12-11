"""Hostile audit K: adversarial K.7 test (evidence only).
Medium particles squeezed between heavy atoms that are close in the cyclic order:
weights [H, 1 x a, H, 1 x b] (units of m) and alternating [H, 1, H, 1, ...]."""
import numpy as np
from eq import solve, ratios

rows = []
for beta in (0.2, 0.5, 0.9, 0.97):
    for H in (3, 20, 200, 2000):
        for a, b in ((1, 30), (2, 30), (3, 60), (5, 5), (2, 2)):
            k = np.array([H] + [1] * a + [H] + [1] * b)
            c = k / k.sum()
            m = 1 / k.sum()
            q, res = solve(c, beta)
            r = ratios(q, c)
            nxt = np.roll(k, -1)
            mm = (k == 1) & (nxt == 1)
            lam_star = r[~mm].min()
            gmin = r.min()
            at_mm = bool(mm[np.argmin(r)])
            rows.append((beta, H, a, b, res, gmin, r[mm].min() if mm.any() else np.nan, lam_star, at_mm,
                         gmin >= min(1 / (1 + m), lam_star) - 1e-12))
        k = np.array([H, 1] * 8)
        c = k / k.sum()
        m = 1 / k.sum()
        q, res = solve(c, beta)
        r = ratios(q, c)
        rows.append((beta, H, -1, -1, res, r.min(), np.nan, r.min(), False, True))
bad = [x for x in rows if not x[-1]]
mmrows = [x for x in rows if x[8]]
print(f"{len(rows)} configurations; violations of K.7: {len(bad)}; global min at an m-m gap: {len(mmrows)}")
print(f"smallest m-m ratio seen: {np.nanmin([x[6] for x in rows]):.4f}; max residual: {max(x[4] for x in rows):.1e}")
for x in mmrows[:10]:
    print("  m-m global min:", f"beta={x[0]} H={x[1]} a={x[2]} b={x[3]} gmin={x[5]:.4f} lam*={x[7]:.4f}")

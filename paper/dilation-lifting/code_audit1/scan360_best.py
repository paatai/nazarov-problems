"""Paper audit 1: nine-level best value over the 360 configurations of Section 9.3(ii). Interior levels are evaluated only
when neither endpoint level has relative margin >= 0.2%, which cannot affect the reported minimum 0.107%. Evidence only.
"""
import itertools
import mpmath as mp
from scan360 import val_c0, val_top, val_level

mp.mp.dps = 18
grid = list(itertools.product([1, 3], ['0.003', '0.01', '0.03', '0.1', '0.3'], ['0.003', '0.01', '0.03', '0.1', '0.3', '1'],
                              ['0.01', '0.05', '0.2'], [10, 1000]))
results = []
for cfg in grid:
    v0, t, G = val_c0(cfg)
    vt, _, _ = val_top(cfg)
    rels = [(v0 - t) / (1 - t), (vt - t) / (1 - t)]
    if max(rels) < mp.mpf('0.002'):
        for k in range(1, 8):
            v, _, _ = val_level(cfg, mp.mpf(k) / 8)
            rels.append((v - t) / (1 - t))
    best = max(rels)
    results.append((best, cfg, len(rels)))
    print(cfg, "best relative margin %s (%d levels)" % (mp.nstr(100 * best, 4), len(rels)), flush=True)
results.sort()
print("negative best:", sum(1 for r in results if r[0] < 0))
print("smallest best relative margins:", [(mp.nstr(100 * r[0], 4), r[1]) for r in results[:3]])

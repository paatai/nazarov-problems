#!/usr/bin/env python3
"""Paper auditor 2, version 4: Remark 4.43(c), the per-n certificates cert_P5_orbit.json ... cert_P9_orbit.json, expanded
with the orbit convention of Definition 4.37 and the residuals of a2v4_uniform.py (masses 1, t_lm free)."""
import sys, json, time
from a2v4_uniform import Ring, build, load_entries, multipliers, certificate

PRINTED = {5: 7632, 6: 13992, 7: 13527, 8: 55093, 9: 63904}
ok = True
for n in range(5, 10):
    t0 = time.time()
    path = f'../code/cert_P{n}_orbit.json'
    ents, D = load_entries(path)
    N = n - 1
    R = Ring(N)
    P, _ = build(R)
    Q = certificate(R, P, multipliers(R, ents))
    co = list(Q.d.values())
    good = len(Q.d) == PRINTED[n] and min(co) > 0
    ok = ok and good
    print(f'n={n} (N={N}): {len(ents)} orbit entries; Q: {len(Q.d)} monomials (printed {PRINTED[n]}), '
          f'negative {sum(1 for c in co if c < 0)}, coefficients [{min(co)}, {max(co)}]; {time.time() - t0:.1f}s -> {"OK" if good else "FAIL"}',
          flush=True)
print('REMARK 4.43(c) CONFIRMED' if ok else 'REMARK 4.43(c) NOT CONFIRMED')
sys.exit(0 if ok else 1)

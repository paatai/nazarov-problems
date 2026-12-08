"""Saddle heights on Omega_K (evidence only): a connection s' -> s_i needs U(s') > U(s_i)."""
import sys
import numpy as np
from flow_w import U, critical_points, tile, in_K

rng = np.random.default_rng(int(sys.argv[1]) if len(sys.argv) > 1 else 0)
n = int(sys.argv[2]) if len(sys.argv) > 2 else 300
cnt = dict(total=0, above2=0, above5=0, aboveboth=0)
ex = []
while cnt['total'] < n:
    c = rng.normal(size=3); c *= rng.uniform() ** (1 / 3) / np.linalg.norm(c)
    if not in_K(c):
        continue
    pts = critical_points(c)
    if sum(1 for p in pts if p['kind'] == 'max') != 2 or any(p['kind'] == 'deg' for p in pts):
        continue
    sad = {tile(p['x']): p for p in pts if p['kind'] == 'sad'}
    if set(sad) != {'O0', 'O2', 'O5'}:
        continue
    u0, u2, u5 = (U(sad[k]['x'], c) for k in ('O0', 'O2', 'O5'))
    cnt['total'] += 1
    cnt['above2'] += int(u0 > u2); cnt['above5'] += int(u0 > u5); cnt['aboveboth'] += int(u0 > u2 and u0 > u5)
    if u0 > min(u2, u5):
        ex.append((round(u0 - u2, 4), round(u0 - u5, 4), list(np.round(c, 4))))
print(cnt)
print('examples with U(s\') > U(s2) or U(s5) (U(s\')-U(s2), U(s\')-U(s5), c):', ex[:8])

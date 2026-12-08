"""Isosceles parameters on the two vertical walls of the chamber, M = 1 (evidence only)."""
import numpy as np
from core import crit_w, config_from_c, chart_to_s2
from skeleton import crit_on_sphere, integrate

def U(x, A):
    return sum(np.log(np.linalg.norm(x - a)) for a in A)

for (zc, t, name) in [(0.5, 0.5, 'wall L0 (w->conj w)'), (0.3, 0.8, 'wall L0'),
                      (0.5 * np.exp(1j * np.pi / 3), 0.5, 'wall L1 (w->omega conj w)')]:
    zc = complex(zc)
    A, pts = crit_on_sphere(zc, t)
    print(name, 'c =', zc, t)
    for p in pts:
        print('   ', p['kind'], 'w =', np.round(p['w'], 6), ' U =', round(U(p['x'], A), 8))
    sads = [p for p in pts if p['kind'] == 'sad']
    maxs = [p for p in pts if p['kind'] == 'max']
    # follow descending separatrices of the higher saddle
    s = max(sads, key=lambda p: U(p['x'], A))
    other = min(sads, key=lambda p: U(p['x'], A))
    for sg in (1, -1):
        x0 = s['x'] + sg * 1e-7 * s['V'][0]; x0 /= np.linalg.norm(x0)
        j, xe = integrate(x0, A, -1, list(A) + [other['x']], [0.02, 0.02, 0.02, 1e-4])
        print('    descending separatrix of higher saddle ends at', ['a1', 'a2', 'a3', 'OTHER SADDLE (within 1e-4)'][j] if j is not None else None)

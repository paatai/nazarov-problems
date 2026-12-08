"""Scan M(c) over the chamber {0 <= arg zc <= pi/3, |zc|^2 + t^2 <= 1} (evidence only)."""
import numpy as np
from core import crit_w

def Mc(zc, t):
    cw = crit_w(zc, t)
    M = sum(1 for (_, m) in cw if m < 1)
    if abs(zc) < 1e-14:
        M += 1  # w = infinity is a superattracting fixed point
    return M, len(cw) + (1 if abs(zc) < 1e-14 else 0)

for th in (0.0, np.pi / 12, np.pi / 6, np.pi / 4, np.pi / 3):
    print('theta =', round(th, 4))
    rows = []
    for t in np.linspace(0.98, 0.02, 25):
        row = ''
        for rho in np.linspace(0.0, 0.98, 50):
            if rho * rho + t * t > 1:
                row += ' '
                continue
            M, n = Mc(rho * np.exp(1j * th) + (1e-9 if rho == 0 else 0), t)
            row += {1: '.', 2: '#'}.get(M, str(M)) if n in (3, 5) else 'x'
        rows.append(row)
    print('\n'.join(rows))

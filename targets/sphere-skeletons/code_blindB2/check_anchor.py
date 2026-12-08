"""Anchor of L4(5) (evidence only): axis parameters c = (0, 0, tau), tau < 0 (dipole D_3), and small perturbations into K."""
import numpy as np
from flow_w import critical_points, tile, descending_ends, zero_radius, in_K, Winv

ZN = ['1', 'w', 'w2']
for tau in (-0.2, -0.5, -0.8):
    for eps in (0.0, 1e-3, 1e-2):
        c = np.array([eps * np.cos(np.pi / 6), eps * np.sin(np.pi / 6), tau])
        pts = critical_points(c)
        sads = [p for p in pts if p['kind'] == 'sad']
        maxs = [p for p in pts if p['kind'] == 'max']
        rz = zero_radius(c)
        desc = []
        for s in sads:
            ends, _ = descending_ends(s, c, [q for q in sads if q is not s], rz)
            desc.append((np.round(np.angle(s['w']) * 180 / np.pi, 2), tuple(sorted(ZN[e[1]] if e[0] == 'zero' else e[0] for e in ends))))
        print('tau=%5.2f eps=%6.0e in K: %s  M=%d S=%d  (saddle angle in degrees, delta endpoints):' % (tau, eps, in_K(c), len(maxs), len(sads)),
              sorted(desc))

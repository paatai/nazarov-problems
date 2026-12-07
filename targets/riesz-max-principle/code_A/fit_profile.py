"""Fit the LP-optimal density on the unit disc (graded mesh, x0 = (0,-h)) to a power law w ~ r^a; compare a with s-2."""
import os
for _v in ("OMP_NUM_THREADS", "OPENBLAS_NUM_THREADS", "MKL_NUM_THREADS"):
    os.environ.setdefault(_v, "1")
import sys
import numpy as np
from lp_axisym import Seg, field_matrix, solve_lp

s = float(sys.argv[1]); N = 48; h = float(sys.argv[2]) if len(sys.argv) > 2 else 0.05
curves = [Seg((0, 0), (1, 0))]
edges = (np.arange(N + 1) / N) ** 2
panels = [(0, a, b) for a, b in zip(edges[:-1], edges[1:])]
pts, on = [], []
for j, (ci, a, b) in enumerate(panels):
    for t in ([a] if j == 0 else []) + [a + 0.25 * (b - a), 0.5 * (a + b), a + 0.75 * (b - a), b]:
        pts.append((float(t), 0.0)); on.append((0, float(t)))
Msup = field_matrix(curves, panels, pts, s, on)
M0 = field_matrix(curves, panels, [(0.0, -h)], s)[0]
val, w = solve_lp(Msup, M0 @ np.array([0.0, 1.0]))
mid = np.array([0.5 * (a + b) for (_, a, b) in panels])
sel = (mid > 3 * h) & (mid < 0.5) & (w > 0)
a_fit = np.polyfit(np.log(mid[sel]), np.log(w[sel]), 1)[0]
print(f"s={s} h={h}: LP value {val:.4f}; fitted exponent of w on 3h<r<0.5: {a_fit:.3f} (s-2 = {s - 2:.3f}); "
      f"active panels {int((w > 0).sum())}/{N}")
print("r, w (every 4th panel):", [(round(float(m), 4), float(f"{x:.3g}")) for m, x in zip(mid[::4], w[::4])])

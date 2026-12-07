"""Targeted LP: lower hemisphere, spherical cap or flat disc, panels graded toward the axis point p, off-support point
x0 = p - h e_z. Maximize e_z.R(x0) subject to |R_c| <= 1 at support points (or, if K is given, |R.u| <= 1 for 2K unit
vectors u, a regular 2K-gon); post-check on refined points. Usage: scan_pole.py s geom N [h1,h2,... [K]]"""
import os
for _v in ("OMP_NUM_THREADS", "OPENBLAS_NUM_THREADS", "MKL_NUM_THREADS"):
    os.environ.setdefault(_v, "1")
import sys, json
import numpy as np
from scipy.optimize import linprog
from lp_axisym import Arc, Seg, field_matrix, solve_lp, post_check


def solve_lp_poly(Msup, c, K):
    rows = [np.cos(t) * Msup[:, :, 0] + np.sin(t) * Msup[:, :, 1] for t in np.pi * np.arange(K) / K]
    A = np.concatenate(rows + [-r for r in rows], 0)
    res = linprog(-c, A_ub=A, b_ub=np.ones(A.shape[0]), bounds=[(0, None)] * Msup.shape[1], method="highs")
    return (-res.fun, res.x) if res.status == 0 else (np.nan, None)


s = float(sys.argv[1]); geom = sys.argv[2]; N = int(sys.argv[3])
if geom == "hemi":
    curves = [Arc(0.0, 1.0, 0.0, np.pi / 2)]; p = (0.0, -1.0)
elif geom.startswith("cap"):                     # spherical cap of half-angle geom[3:] degrees around the south pole
    curves = [Arc(0.0, 1.0, 0.0, float(geom[3:]) * np.pi / 180)]; p = (0.0, -1.0)
else:
    curves = [Seg((0, 0), (1, 0))]; p = (0.0, 0.0)
L = curves[0].L
edges = L * (np.arange(N + 1) / N) ** 2
panels = [(0, a, b) for a, b in zip(edges[:-1], edges[1:])]
sup_pts, sup_on = [], []
for j, (ci, a, b) in enumerate(panels):
    for t in ([a] if j == 0 else []) + [a + 0.25 * (b - a), 0.5 * (a + b), a + 0.75 * (b - a), b]:
        r, z = curves[0].pt(np.array([t])); sup_pts.append((float(r[0]), float(z[0]))); sup_on.append((0, float(t)))
Msup = field_matrix(curves, panels, sup_pts, s, sup_on)
out = []
hs = [float(v) for v in sys.argv[4].split(",")] if len(sys.argv) > 4 else (0.4, 0.3, 0.2, 0.15, 0.1, 0.07, 0.05, 0.03, 0.02, 0.01)
K = int(sys.argv[5]) if len(sys.argv) > 5 else None
for h in hs:
    x0 = (p[0], p[1] - h)
    M0 = field_matrix(curves, panels, [x0], s)[0]
    val, w = solve_lp(Msup, M0 @ np.array([0.0, 1.0])) if K is None else solve_lp_poly(Msup, M0 @ np.array([0.0, 1.0]), K)
    extra = [(p[0], p[1] - hh) for hh in (np.geomspace(0.003, 1.0, 60) if K is None else np.geomspace(1e-5, 1.0, 100))]
    extra += [(r, z) for r in np.linspace(0, 1.6, 17) for z in np.linspace(p[1] - 0.8, p[1] - 0.02, 14)]
    ss, so, where = post_check(curves, panels, w, s, extra, n_sub=8)
    res = dict(geom=geom, s=s, N=N, h=h, lp=val, post_ratio=so / ss, sup_supp=ss, sup_off=so, argmax=where,
               mass_frac_near=float(sum(w[j] * (b - a) for j, (_, a, b) in enumerate(panels) if b <= 0.1 * L) /
                                    sum(w[j] * (b - a) for j, (_, a, b) in enumerate(panels))))
    print(json.dumps(res), flush=True)
    out.append(res)

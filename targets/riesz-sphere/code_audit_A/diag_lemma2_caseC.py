"""Lemma 2 for 'cap containing N + small bump on the equator' with supp nu sampled finely near the small bump.
The coarse polar grid of check_growth_pole.py puts only a few points inside the bump's planar image (radius ~0.3), so
there sup_supp e.F is underestimated and a spurious positive excess appears.  Here: coarse grid + 651 points on the bump
image; for every direction e (16) the sampled excess sup_hole e.F - max(0, sup_supp e.F); for directions with sampled
excess > -0.05, local maximization over the hole and over supp nu.  Evidence only."""
import sys
import numpy as np
from scipy.optimize import minimize
from audit_lib import planar_field, g_density, Psi, make_bump, make_sum, rot_toward_e1, unit

FAST = dict(nphi=128, npan=2, nphi_far=512)
cC1, cC2 = rot_toward_e1(0.1), unit([1.0, 0.3, 0.05])
f = make_sum(make_bump(cC1, 0.5), make_bump(cC2, 0.3), weights=[1.0, 0.5])
c2 = Psi(cC2)[0]

for s in [float(v) for v in sys.argv[1:]] or [1.2, 1.5, 1.85]:
    inside = lambda xi: g_density(xi, f, s)[0] > 0
    pts = [np.zeros(2)]
    for rad in np.geomspace(0.1, 30, 18):
        for k in range(24):
            ang = 2 * np.pi * k / 24 + 0.1
            pts.append(rad * np.array([np.cos(ang), np.sin(ang)]))
    pts += [c2 + r * np.array([np.cos(a), np.sin(a)]) for r in np.linspace(0, 0.45, 19)
            for a in np.linspace(0, 2 * np.pi, 48, endpoint=False)]
    pts = np.array(pts)
    ins = np.array([inside(p) for p in pts])
    F = np.array([planar_field(p, f, s, **FAST)[0] for p in pts])
    worst_sampled, worst_refined = -np.inf, -np.inf
    for k in range(16):
        e = np.array([np.cos(np.pi * k / 8), np.sin(np.pi * k / 8)])
        G = F @ e
        ih, isp = np.argmax(np.where(~ins, G, -np.inf)), np.argmax(np.where(ins, G, -np.inf))
        exc = G[ih] - max(0.0, G[isp])
        worst_sampled = max(worst_sampled, exc)
        if exc > -0.05:
            def mx(x0, want):
                neg = lambda u: 1e3 if inside(u) != want else -(e @ planar_field(u, f, s, **FAST)[0])
                r = minimize(neg, x0, method="Nelder-Mead", options=dict(xatol=1e-5, fatol=1e-9,
                             initial_simplex=np.array([x0, x0 + [0.02, 0], x0 + [0, 0.02]])))
                return -r.fun
            exc = mx(pts[ih].copy(), False) - max(0.0, mx(pts[isp].copy(), True))
        worst_refined = max(worst_refined, exc)
    print(f"s = {s}: {ins.sum()} sample points in supp nu, {(~ins).sum()} in the hole; max over 16 directions of "
          f"[sup_hole e.F - max(0, sup_supp e.F)]: sampled {worst_sampled:.3e}, after local refinement "
          f"{worst_refined:.3e} (<= 0 claimed)")
    sys.stdout.flush()

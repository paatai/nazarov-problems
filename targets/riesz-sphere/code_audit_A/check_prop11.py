"""Proposition 11 stress test on non-axisymmetric densities: sup_S |R^s mu| versus Lambda (proved: <= sqrt3 Lambda),
and sup_S U versus sup_{supp mu} U (proved: equal).  Lambda is maximized over supp mu (grid plus local refinement),
sup_S over a Fibonacci grid plus local refinement.  Evidence only."""
import sys
import numpy as np
from scipy.optimize import minimize
from audit_lib import sphere_field_on, make_bump, make_sum, unit, frame, rot_toward_e1, NPOLE

KW = dict(nphi=192, npan=3)


def fibonacci(n):
    k = np.arange(n) + 0.5
    z = 1 - 2 * k / n
    ph = np.pi * (1 + 5 ** 0.5) * k
    r = np.sqrt(1 - z * z)
    return np.stack([r * np.cos(ph), r * np.sin(ph), z], 1)


def cap_grid(center, ang, nr=8, nphi=16):
    c = unit(center)
    e1, e2 = frame(c)
    pts = [c]
    for th in np.linspace(0, ang, nr + 1)[1:] * 0.999:
        for ph in 2 * np.pi * np.arange(nphi) / nphi:
            pts.append(np.cos(th) * c + np.sin(th) * (np.cos(ph) * e1 + np.sin(ph) * e2))
    return np.array(pts)


def refine(x0, objective, constraint=None):
    """Maximize objective(x) over S (optionally over {constraint > 0}) near x0, via tangent-plane coordinates."""
    e1, e2 = frame(x0)

    def pt(u):
        v = x0 + u[0] * e1 + u[1] * e2
        return v / np.linalg.norm(v)

    def neg(u):
        x = pt(u)
        if constraint is not None and constraint(x[None, :])[0] <= 0:
            return 1e6
        return -objective(x)

    res = minimize(neg, np.zeros(2), method="Nelder-Mead", options=dict(xatol=1e-5, fatol=1e-10, initial_simplex=
                   np.array([[0, 0], [0.02, 0], [0, 0.02]])))
    return -res.fun, pt(res.x)


def run(name, f, bumps, s):
    absR = lambda x: np.linalg.norm(sphere_field_on(x, f, s, **KW)[0])
    potU = lambda x: sphere_field_on(x, f, s, **KW)[1]
    supp_pts = np.vstack([cap_grid(c, 2 * np.arcsin(r0 / 2)) for c, r0 in bumps])
    supp_pts = supp_pts[f(supp_pts) > 0]
    both = lambda pts: np.array([(np.linalg.norm(R), U) for R, U in (sphere_field_on(x, f, s, **KW) for x in pts)])
    vu = both(supp_pts)
    vals, uvals = vu[:, 0], vu[:, 1]
    Lam = vals.max()
    for i in np.argsort(vals)[-3:]:
        Lam = max(Lam, refine(supp_pts[i], absR, f)[0])
    Usupp = uvals.max()
    for i in np.argsort(uvals)[-2:]:
        Usupp = max(Usupp, refine(supp_pts[i], potU, f)[0])
    grid = fibonacci(1500)
    gvu = both(grid)
    gv, gu = gvu[:, 0], gvu[:, 1]
    supS = max(gv.max(), Lam)
    arg = None
    for i in np.argsort(gv)[-3:]:
        v, x = refine(grid[i], absR)
        if v > supS:
            supS, arg = v, x
    supU = max(gu.max(), Usupp)
    for i in np.argsort(gu)[-2:]:
        supU = max(supU, refine(grid[i], potU)[0])
    where = "" if arg is None else f" (refined maximizer over S has f = {f(arg[None, :])[0]:.2e}; f > 0 means in supp mu)"
    print(f"{name}, s={s}: Lambda = {Lam:.6f}; sup_S|R|/Lambda = {supS / Lam:.6f}{where} (<= 1.7321 proved); "
          f"sup_S U / sup_supp U = {supU / Usupp:.6f} (= 1 proved)")
    sys.stdout.flush()


if __name__ == "__main__":
    a = rot_toward_e1(0.0)
    cases = [
        ("two caps at 100 deg", make_sum(make_bump(NPOLE, 0.5), make_bump(rot_toward_e1(np.deg2rad(100)), 0.5)),
         [(NPOLE, 0.5), (rot_toward_e1(np.deg2rad(100)), 0.5)]),
        ("two antipodal caps, unequal", make_sum(make_bump(NPOLE, 0.7), make_bump(-NPOLE, 0.3), weights=[1.0, 3.0]),
         [(NPOLE, 0.7), (-NPOLE, 0.3)]),
        ("three small caps", make_sum(make_bump([1, 0, 0], 0.25), make_bump([0, 1, 0], 0.25), make_bump([0, 0, 1], 0.25)),
         [([1, 0, 0], 0.25), ([0, 1, 0], 0.25), ([0, 0, 1], 0.25)]),
        ("thin ring (band at 60 deg latitude, half-width 0.1)", None, None),
    ]
    band = lambda y: np.where(np.abs(np.atleast_2d(y)[:, 2] - 0.5) < 0.1,
                              (1 - ((np.atleast_2d(y)[:, 2] - 0.5) / 0.1) ** 2) ** 4, 0.0)
    band_pts = [(np.array([np.cos(t) * np.sqrt(0.75), np.sin(t) * np.sqrt(0.75), 0.5]), 0.2) for t in
                np.linspace(0, 2 * np.pi, 12, endpoint=False)]
    cases[3] = (cases[3][0], band, band_pts)
    for s in [float(v) for v in sys.argv[1:]] or [1.2, 1.5, 1.85]:
        for name, f, bumps in cases:
            run(name, f, bumps, s)

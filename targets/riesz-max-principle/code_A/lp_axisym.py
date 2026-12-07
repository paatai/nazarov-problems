"""LP search for large ratios sup_{R^3}|R^s mu| / sup_{supp mu}|R^s mu| over axisymmetric surface measures (single-threaded).

A region is a union of meridian curves (surfaces of revolution about the z-axis). The density is piecewise constant on panels
(arclength intervals); the field of a panel at a point P is  int_panel 2 pi r(t) F_ring(gamma(t); P) dt  (unit surface density).
For a fixed off-support point x0 and direction e we solve
     maximize e.R(x0)   s.t.  |R_c(x_i)| <= 1 (c = r,z) at all panel midpoints x_i of the region,   w >= 0.
The LP value is a lower bound for the best constant restricted to measures carried by the region (up to discretization);
every optimum is re-checked on a refined point set with Euclidean norms (post_check).
"""
import os
for _v in ("OMP_NUM_THREADS", "OPENBLAS_NUM_THREADS", "MKL_NUM_THREADS"):
    os.environ.setdefault(_v, "1")
import sys, json, time
import numpy as np
from scipy.optimize import linprog
from ringfield import ring_field

GL_far = np.polynomial.legendre.leggauss(8)
GL_near = np.polynomial.legendre.leggauss(24)


class Arc:
    """circle arc in the meridian plane: centre (0,c), radius R, polar angle psi in [pa,pb] from the south pole."""
    def __init__(self, c, R, pa, pb):
        self.c, self.R, self.pa, self.pb = c, R, pa, pb
        self.L = R * (pb - pa)

    def pt(self, t):
        psi = self.pa + t / self.R
        return self.R * np.sin(psi), self.c - self.R * np.cos(psi)


class Circ:
    """full circle in the meridian half-plane: centre (cr,cz), radius R (cr > R), angle phi in [0, 2 pi)."""
    def __init__(self, cr, cz, R):
        self.cr, self.cz, self.R = cr, cz, R
        self.L = 2 * np.pi * R

    def pt(self, t):
        phi = np.asarray(t) / self.R
        return self.cr + self.R * np.cos(phi), self.cz + self.R * np.sin(phi)


class Seg:
    def __init__(self, p, q):
        self.p, self.q = np.array(p, float), np.array(q, float)
        self.L = float(np.linalg.norm(self.q - self.p))

    def pt(self, t):
        u = np.asarray(t) / self.L
        return self.p[0] + u * (self.q[0] - self.p[0]), self.p[1] + u * (self.q[1] - self.p[1])


def make_panels(curves, n_per_unit):
    P = []
    for ci, cv in enumerate(curves):
        n = max(4, int(np.ceil(cv.L * n_per_unit)))
        e = np.linspace(0, cv.L, n + 1)
        for a, b in zip(e[:-1], e[1:]):
            P.append((ci, a, b))
    return P


def closest_t(cv, a, b, r, z):
    tt = np.linspace(a, b, 41)
    rr, zz = cv.pt(tt)
    i = int(np.argmin((rr - r) ** 2 + (zz - z) ** 2))
    lo, hi = tt[max(i - 1, 0)], tt[min(i + 1, 40)]
    tt = np.linspace(lo, hi, 41)
    rr, zz = cv.pt(tt)
    i = int(np.argmin((rr - r) ** 2 + (zz - z) ** 2))
    return tt[i], np.sqrt((rr[i] - r) ** 2 + (zz[i] - z) ** 2)


def panel_field(cv, a, b, r, z, s, on=None):
    """field (Fr,Fz) at (r,z) of panel [a,b] of curve cv with unit surface density. on = t if the point lies on this curve."""
    h = b - a
    if on is not None:
        tc, dist = on, 0.0
        tc = min(max(tc, a), b)
        if on < a or on > b:
            rr, zz = cv.pt(np.array([tc]))
            dist = float(np.hypot(rr[0] - r, zz[0] - z))
    else:
        tc, dist = closest_t(cv, a, b, r, z)
    if dist > 3 * h:
        x, w = GL_far
        t = 0.5 * (a + b) + 0.5 * h * x
        wt = 0.5 * h * w
    else:
        q = max(2.0, 1.0 / (2.0 - s)) if dist < 1e-12 else 2.0
        x, w = GL_near
        u = 0.5 * (x + 1)
        wu = 0.5 * w
        ts, ws = [], []
        for lo, hi in ((a, tc), (tc, b)):
            ell = hi - lo
            if ell <= 1e-15:
                continue
            if lo == tc:
                t = tc + ell * u ** q
            else:
                t = tc - ell * u ** q
            ts.append(t)
            ws.append(ell * q * u ** (q - 1) * wu)
        t = np.concatenate(ts)
        wt = np.concatenate(ws)
    rr, zz = cv.pt(t)
    Fr, Fz = ring_field(rr, zz, r, z, s)
    g = 2 * np.pi * rr * wt
    return float(np.dot(g, Fr)), float(np.dot(g, Fz))


def field_matrix(curves, panels, pts, s, on_list=None):
    """pts: list of (r,z); on_list: list of (curve index, t) or None per point. returns array (npts, npanels, 2)."""
    M = np.zeros((len(pts), len(panels), 2))
    for i, (r, z) in enumerate(pts):
        on = on_list[i] if on_list is not None else None
        for j, (ci, a, b) in enumerate(panels):
            o = on[1] if (on is not None and on[0] == ci) else None
            M[i, j] = panel_field(curves[ci], a, b, r, z, s, on=o)
    return M


def dist_to_curves(curves, r, z):
    d = np.inf
    for cv in curves:
        tt = np.linspace(0, cv.L, 400)
        rr, zz = cv.pt(tt)
        d = min(d, float(np.min(np.hypot(rr - r, zz - z))))
    return d


def solve_lp(Msup, c):
    n = Msup.shape[1]
    A = np.concatenate([Msup[:, :, 0], Msup[:, :, 1], -Msup[:, :, 0], -Msup[:, :, 1]], 0)
    bub = np.ones(A.shape[0])
    res = linprog(-c, A_ub=A, b_ub=bub, bounds=[(0, None)] * n, method="highs")
    if res.status == 3:
        return np.inf, None
    if res.status != 0:
        return np.nan, None
    return -res.fun, res.x


def regions(name):
    if name == "sphere":
        return [Arc(0.0, 1.0, 0.0, np.pi)]
    if name == "two_caps":          # polar caps of angular radius 60 deg
        return [Arc(0.0, 1.0, 0.0, np.pi / 3), Arc(0.0, 1.0, 2 * np.pi / 3, np.pi)]
    if name == "band":              # equatorial band |psi - pi/2| < 30 deg
        return [Arc(0.0, 1.0, np.pi / 3, 2 * np.pi / 3)]
    if name == "hemisphere":
        return [Arc(0.0, 1.0, 0.0, np.pi / 2)]
    if name == "two_discs":
        return [Seg((0, -0.3), (1, -0.3)), Seg((0, 0.3), (1, 0.3))]
    if name == "cylinder":
        return [Seg((1, -1), (1, 1))]
    if name == "sphere_disc":
        return [Arc(0.0, 1.0, 0.0, np.pi), Seg((0, 0), (0.98, 0))]
    if name == "two_spheres":       # two unit spheres centred at z = +-1.3 (axisymmetric, non-concentric)
        return [Arc(-1.3, 1.0, 0.0, np.pi), Arc(1.3, 1.0, 0.0, np.pi)]
    if name == "cone":
        return [Seg((0, 1), (1, -0.5))]
    if name == "bowl_disc":          # lower hemisphere + small disc at the centre (cavity configuration)
        return [Arc(0.0, 1.0, 0.0, np.pi / 2), Seg((0, 0), (0.5, 0))]
    if name == "annulus_disc":       # planar annulus + parallel small disc above its hole
        return [Seg((0.5, 0), (1.5, 0)), Seg((0, 0.4), (0.3, 0.4))]
    if name == "nested_spheres":     # three concentric spheres (multi-scale, non-radial densities allowed)
        return [Arc(0.0, 1.0, 0.0, np.pi), Arc(0.0, 0.5, 0.0, np.pi), Arc(0.0, 0.25, 0.0, np.pi)]
    if name == "nested_hemis":       # three nested lower hemispheres
        return [Arc(0.0, 1.0, 0.0, np.pi / 2), Arc(0.0, 0.6, 0.0, np.pi / 2), Arc(0.0, 0.36, 0.0, np.pi / 2)]
    if name == "disc_stack":         # five coaxial unit discs
        return [Seg((0, z), (1, z)) for z in (-0.4, -0.2, 0.0, 0.2, 0.4)]
    if name == "double_cone":
        return [Seg((0, 0), (1, 1)), Seg((0, 0), (1, -1))]
    if name == "geometric_discs":    # discs of radii 2^-k at heights 2^-k (scale-invariant tower)
        return [Seg((0, 2.0 ** -k), (2.0 ** -k, 2.0 ** -k)) for k in range(0, 4)]
    if name == "thin_cyl":           # thin straight tube surface, radius 0.05, length 2 (line-like)
        return [Seg((0.05, -1), (0.05, 1))]
    if name == "thin_torus":         # thin torus surface, major radius 1, minor radius 0.05 (curved line-like)
        return [Circ(1.0, 0.0, 0.05)]
    if name == "two_thin_tori":      # two coaxial thin tori (line-like, non-parallel at the scale of their distance)
        return [Circ(1.0, -0.15, 0.04), Circ(1.0, 0.15, 0.04)]
    raise ValueError(name)


def x0_grid(curves, step=0.25, rmax=2.25, zmin=-2.0, zmax=2.0, mind=0.06):
    out = []
    for r in np.arange(0.0, rmax + 1e-9, step):
        for z in np.arange(zmin, zmax + 1e-9, step):
            if dist_to_curves(curves, r, z) > mind:
                out.append((float(r), float(z)))
    return out


def post_check(curves, panels, w, s, extra_off, n_sub=6):
    """Euclidean sup of |R| on the support (panels with w>0, refined) and off the support (grid + zero-weight panels)."""
    wmax = w.max()
    act = w > 1e-9 * wmax
    sup_pts, sup_on, off_pts, off_on = [], [], [], []
    for j, (ci, a, b) in enumerate(panels):
        ts = np.linspace(a, b, n_sub + 1)
        for t in ts:
            r, z = curves[ci].pt(np.array([t]))
            if act[j]:
                sup_pts.append((float(r[0]), float(z[0]))); sup_on.append((ci, float(t)))
            else:
                off_pts.append((float(r[0]), float(z[0]))); off_on.append((ci, float(t)))
    # zero-weight panel points adjacent to active panels are in the closure of the support: drop exact edge duplicates
    Ms = field_matrix(curves, panels, sup_pts, s, sup_on)
    Fs = np.einsum("ijc,j->ic", Ms, w)
    sup_supp = float(np.max(np.hypot(Fs[:, 0], Fs[:, 1])))
    all_off = [(p, o) for p, o in zip(off_pts, off_on)]
    # remove off points that coincide with support points (closure)
    sp = np.array(sup_pts)
    keep = []
    for p, o in all_off:
        if sp.size and np.min(np.hypot(sp[:, 0] - p[0], sp[:, 1] - p[1])) < 1e-12:
            continue
        keep.append((p, o))
    off_pts = [p for p, _ in keep] + list(extra_off)
    off_on = [o for _, o in keep] + [None] * len(extra_off)
    Mo = field_matrix(curves, panels, off_pts, s, off_on)
    Fo = np.einsum("ijc,j->ic", Mo, w)
    no = np.hypot(Fo[:, 0], Fo[:, 1])
    k = int(np.argmax(no))
    return sup_supp, float(no[k]), off_pts[k]


def run(name, s, n_per_unit=40, step=0.25, out=None):
    t0 = time.time()
    curves = regions(name)
    panels = make_panels(curves, n_per_unit)
    mids, mon = [], []
    for j, (ci, a, b) in enumerate(panels):
        ts = (a, 0.5 * (a + b)) if j == 0 or panels[j - 1][0] != ci else (0.5 * (a + b),)
        ts = ts + ((a + b) * 0.5 + 0.25 * (b - a), b)
        for t in ts:
            r, z = curves[ci].pt(np.array([t]))
            mids.append((float(r[0]), float(z[0]))); mon.append((ci, float(t)))
    Msup = field_matrix(curves, panels, mids, s, mon)
    X0 = x0_grid(curves, step=step)
    tube = [cv for cv in curves if isinstance(cv, Circ)]
    for cv in tube:                      # test points hugging thin tori
        for rad in (1.4, 2.0, 3.0, 5.0):
            for ang in np.linspace(0, 2 * np.pi, 12, endpoint=False):
                X0.append((cv.cr + rad * cv.R * np.cos(ang), cv.cz + rad * cv.R * np.sin(ang)))
    if name == "thin_cyl":
        X0 += [(0.05 * f, z) for f in (0.0, 0.5, 1.4, 2.0, 3.0, 5.0) for z in np.linspace(-1.2, 1.2, 13)]
    M0 = field_matrix(curves, panels, X0, s)
    dirs = [(1, 0), (-1, 0), (0, 1), (0, -1), (1, 1), (1, -1), (-1, 1), (-1, -1)]
    best = (-1, None, None, None)
    for i, (r, z) in enumerate(X0):
        for e in dirs:
            if r == 0 and e[0] != 0:
                continue
            ev = np.array(e, float) / np.hypot(*e)
            c = M0[i] @ ev
            val, w = solve_lp(Msup, c)
            if val == np.inf:
                print("UNBOUNDED LP at", (r, z), e, flush=True)
                continue
            if w is not None and val > best[0]:
                best = (val, (r, z), e, w)
    val, x0, e, w = best
    extra = x0_grid(curves, step=step / 2.5, mind=0.03) + list(X0)
    sup_supp, sup_off, where = post_check(curves, panels, w, s, extra)
    res = dict(region=name, s=s, panels=len(panels), lp_value=val, x0=x0, dir=e,
               post_sup_supp=sup_supp, post_sup_off=sup_off, post_argmax=where,
               post_ratio=sup_off / sup_supp, n_active=int((w > 1e-9 * w.max()).sum()),
               seconds=round(time.time() - t0, 1))
    print(json.dumps(res), flush=True)
    if out:
        with open(out, "a") as f:
            f.write(json.dumps(res) + "\n")
    return res, curves, panels, w


if __name__ == "__main__":
    s = float(sys.argv[1])
    names = sys.argv[2].split(",")
    npu = int(sys.argv[3]) if len(sys.argv) > 3 else 40
    for nm in names:
        run(nm, s, n_per_unit=npu, out="results_lp.jsonl")

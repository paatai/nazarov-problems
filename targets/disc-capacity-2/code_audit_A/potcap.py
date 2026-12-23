"""Tools for the numerical attack: potentials of charged segments/atoms, equilibrium problems, capacities of sublevel sets.

Conventions.  U_mu(z) = int log|z-w| dmu(w).  An "element" is a straight segment (centre p, unit direction tau,
half length h) with uniform unit charge; h = 0 is an atom; ring elements (circle of radius h, uniform charge) have
kind 1.  Capacities are computed from equilibrium measures with nonnegative weights (active-set iteration).
"""
import ctypes
import os
import subprocess
import tempfile

import numpy as np

_SO = os.environ.get("POTKERN_SO", os.path.join(tempfile.gettempdir(), "potkern_n147.so"))
if not os.path.exists(_SO):
    _src = os.path.join(os.path.dirname(os.path.abspath(__file__)), "potkern.c")
    subprocess.check_call(["gcc", "-O3", "-march=native", "-ffast-math", "-shared", "-fPIC", _src, "-o", _SO, "-lmvec", "-lm"])
_lib = ctypes.CDLL(_SO)
_dp = np.ctypeslib.ndpointer(dtype=np.float64, flags="C_CONTIGUOUS")
_ip = np.ctypeslib.ndpointer(dtype=np.int32, flags="C_CONTIGUOUS")
_lib.potsum.argtypes = [ctypes.c_long, _dp, _dp, ctypes.c_long, _dp, _dp, _dp, _dp, _dp, _ip, _dp, _dp]
_lib.potmat.argtypes = [ctypes.c_long, _dp, _dp, ctypes.c_long, _dp, _dp, _dp, _dp, _dp, _ip, _dp]


def _F(w):
    aw = np.abs(w)
    lw = np.where(aw > 0, np.log(np.where(aw > 0, aw, 1.0)), 0.0)
    return w.real * lw - w.imag * np.angle(w) - w.real


class Elements:
    def __init__(self, p, tau, h, kind):
        self.p = np.asarray(p, complex)
        self.tau = np.asarray(tau, complex)
        self.h = np.asarray(h, float)
        self.kind = np.asarray(kind, int)      # 0 segment, 1 ring, 2 atom

    def __len__(self):
        return len(self.p)

    @staticmethod
    def join(*els):
        return Elements(np.concatenate([e.p for e in els]), np.concatenate([e.tau for e in els]),
                        np.concatenate([e.h for e in els]), np.concatenate([e.kind for e in els]))

    def _args(self):
        if not hasattr(self, "_a"):
            c = lambda v: np.ascontiguousarray(v, dtype=np.float64)
            self._a = (c(self.p.real), c(self.p.imag), c(self.tau.real), c(self.tau.imag), c(self.h),
                       np.ascontiguousarray(self.kind, dtype=np.int32))
        return self._a

    def pot(self, x):
        """matrix (len(x), n): mean of log|x-.| over each element (compiled kernel)"""
        x = np.asarray(x, complex).ravel()
        out = np.empty((len(x), len(self.p)))
        _lib.potmat(len(x), np.ascontiguousarray(x.real), np.ascontiguousarray(x.imag), len(self.p), *self._args(), out.reshape(-1))
        return out

    def potsum(self, x, q):
        x = np.asarray(x, complex).ravel()
        out = np.empty(len(x))
        _lib.potsum(len(x), np.ascontiguousarray(x.real), np.ascontiguousarray(x.imag), len(self.p), *self._args(),
                    np.ascontiguousarray(q, dtype=np.float64), out)
        return out

    def pot_py(self, x, block=4000):
        """same as pot, pure numpy (used to test the compiled kernel)"""
        x = np.asarray(x, complex).ravel()
        out = np.empty((len(x), len(self.p)))
        for s in range(0, len(x), block):
            xx = x[s:s + block, None]
            d = xx - self.p[None, :]
            ad = np.abs(d)
            with np.errstate(divide='ignore', invalid='ignore'):
                base = np.log(ad)
            res = base.copy()
            ring = self.kind == 1
            if ring.any():
                res[:, ring] = np.log(np.maximum(ad[:, ring], self.h[ring][None, :]))
            seg = self.kind == 0
            if seg.any():
                h = self.h[seg][None, :]
                z = d[:, seg] / self.tau[seg][None, :]
                az = ad[:, seg]
                near = az < 200 * h
                far = ~near
                val = np.empty_like(az)
                if far.any():
                    zz = np.where(far, z, 1.0)
                    hh = np.broadcast_to(h, z.shape)
                    val = np.where(far, np.log(np.abs(zz)) - (hh / zz * (hh / zz)).real / 6.0, 0.0)
                if near.any():
                    ii, jj = np.nonzero(near)
                    hz = np.broadcast_to(h, z.shape)[ii, jj]
                    zn = z[ii, jj]
                    val[ii, jj] = (_F(zn + hz) - _F(zn - hz)) / (2 * hz)
                res[:, seg] = val
            out[s:s + block] = res
        return out


def arc_elements(edges):
    """elements on the unit circle between consecutive angles `edges` (chords pushed to the mean radius)"""
    edges = np.asarray(edges, float)
    mid = 0.5 * (edges[1:] + edges[:-1])
    half = 0.5 * (edges[1:] - edges[:-1])
    p = np.exp(1j * mid)
    return Elements(p, 1j * p, half, np.zeros(len(mid), int)), mid, half


def circle_elements(c, r, n):
    t = 2 * np.pi * (np.arange(n) + .5) / n
    p = c + r * np.exp(1j * t)
    return Elements(p, 1j * np.exp(1j * t), np.full(n, np.pi * r / n), np.zeros(n, int))


def graded_angles(centres, scales, hmax=0.12, growth=0.25, nmin=0.12):
    """angles on the circle, element length ~ max(nmin*scale_j, growth*dist to centre_j), at most hmax"""
    pts = [-np.pi]
    centres = np.asarray(centres, float)
    scales = np.asarray(scales, float)
    t = -np.pi
    while t < np.pi:
        dd = np.abs((t - centres + np.pi) % (2 * np.pi) - np.pi)
        step = min(hmax, np.min(np.maximum(nmin * scales, growth * dd)))
        # do not jump over a centre
        ahead = (centres - t) % (2 * np.pi)
        ahead = ahead[ahead > 1e-300]
        for a, s in zip((centres - t) % (2 * np.pi), scales):
            if 0 < a < step:
                step = min(step, max(a, nmin * s))
        t += step
        pts.append(min(t, np.pi))
    pts = np.array(pts)
    pts = pts[np.concatenate([[True], np.diff(pts) > 0])]
    return pts


def equilibrium(C, psi=None, tol=1e-9, maxit=200):
    """Find q >= 0, sum q = 1, M with C q - M <= psi, equality where q > 0 (psi = 0 : equilibrium measure).
    C[i,j] = potential (log|x_i-.|) of element j at node i.  Returns q, M  (capacity = exp(M) when psi=0)."""
    n = C.shape[0]
    if psi is None:
        psi = np.zeros(n)
    act = np.ones(n, bool)
    seen = {}
    for it in range(maxit):
        ia = np.nonzero(act)[0]
        k = len(ia)
        A = np.empty((k + 1, k + 1))
        A[:k, :k] = C[np.ix_(ia, ia)]
        A[:k, k] = -1.0
        A[k, :k] = 1.0
        A[k, k] = 0.0
        b = np.concatenate([psi[ia], [1.0]])
        s = np.linalg.solve(A, b)
        q = np.zeros(n)
        q[ia] = s[:k]
        M = s[k]
        neg = q < -1e-13
        if neg.any():
            act = act & ~neg
            continue
        viol = (C @ np.maximum(q, 0) - M - psi)
        bad = (~act) & (viol > tol)
        if not bad.any():
            return np.maximum(q, 0), M
        key = act.tobytes()
        if key in seen:
            # cycling: add only the worst one
            w = np.argmax(np.where(~act, viol, -np.inf))
            act = act.copy()
            act[w] = True
            if seen[key] > 5:
                return np.maximum(q, 0), M
            seen[key] += 1
            continue
        seen[key] = 1
        act = act | bad
    return np.maximum(q, 0), M


def cap_of_cells(centres, radii):
    """capacity of a union of small rings (disjoint discs): exp(M)"""
    e = Elements(centres, np.ones(len(centres)), radii, np.ones(len(centres), int))
    C = e.pot(centres)
    q, M = equilibrium(C)
    return np.exp(M), q


class Tree:
    """Adaptive quadtree for {z in D : f(z) <= 0}.  f must be vectorised; feats = feature points with sizes."""

    def __init__(self, f, feats, fsize, eps=0.12, base=16, maxlev=60, inside=lambda z: np.abs(z) < 1.0, box=(0.0, 1.0)):
        self.f, self.feats, self.fsize = f, np.asarray(feats, complex), np.asarray(fsize, float)
        self.eps, self.inside = eps, inside
        c0, H = box
        g = (np.arange(base) + .5) / base * 2 - 1
        X, Y = np.meshgrid(g, g)
        cen = (c0 + H * (X + 1j * Y)).ravel()
        siz = np.full(len(cen), H / base)          # half width
        self.bnd_c, self.bnd_h, self.in_c, self.in_h = [], [], [], []
        off = np.array([0, 1, -1, 1j, -1j, 1 + 1j, 1 - 1j, -1 + 1j, -1 - 1j])
        for lev in range(maxlev):
            if len(cen) == 0:
                break
            P = (cen[:, None] + siz[:, None] * off[None, :])
            ins = self.inside(P)
            val = np.full(P.shape, np.inf)
            if ins.any():
                val[ins] = self.f(P[ins])
            isin = val <= 0
            allin = isin.all(1)
            anyin = isin.any(1)
            # distance to nearest feature
            d = np.abs(cen[:, None] - self.feats[None, :])
            loc = np.maximum(d, self.fsize[None, :]).min(1)
            contains = (d <= 1.5 * siz[:, None]).any(1)
            fine = siz <= self.eps * loc
            mixed = anyin & ~allin
            done_in = allin & (fine | ~contains)
            # stop rules
            stop_mixed = mixed & fine
            stop_out = (~anyin) & fine
            self.bnd_c.append(cen[stop_mixed]); self.bnd_h.append(siz[stop_mixed])
            self.in_c.append(cen[done_in]); self.in_h.append(siz[done_in])
            go = ~(stop_mixed | stop_out | done_in)
            cc, hh = cen[go], siz[go]
            cen = (cc[:, None] + 0.5 * hh[:, None] * np.array([1 + 1j, 1 - 1j, -1 + 1j, -1 - 1j])[None, :]).ravel()
            siz = np.repeat(hh / 2, 4)
        self.leftover = len(cen)
        self.bc = np.concatenate(self.bnd_c) if self.bnd_c else np.zeros(0, complex)
        self.bh = np.concatenate(self.bnd_h) if self.bnd_h else np.zeros(0)
        self.ic = np.concatenate(self.in_c) if self.in_c else np.zeros(0, complex)
        self.ih = np.concatenate(self.in_h) if self.in_h else np.zeros(0)

    def refine_points(self, nb=12):
        """move each boundary cell to a point of the boundary, by bisection between an inside and an outside sample"""
        off = np.array([0, 1, -1, 1j, -1j, 1 + 1j, 1 - 1j, -1 + 1j, -1 - 1j])
        P = self.bc[:, None] + self.bh[:, None] * off[None, :]
        ins = self.inside(P)
        val = np.full(P.shape, np.inf)
        if ins.any():
            val[ins] = self.f(P[ins])
        isin = val <= 0
        n = len(self.bc)
        ii = np.argmax(isin, 1)
        # nearest outside sample to centre
        oo = np.argmax(~isin, 1)
        a = P[np.arange(n), ii]
        b = P[np.arange(n), oo]
        for _ in range(nb):
            m = .5 * (a + b)
            im = self.inside(m)
            v = np.full(n, np.inf)
            if im.any():
                v[im] = self.f(m[im])
            g = v <= 0
            a = np.where(g, m, a)
            b = np.where(g, b, m)
        return a


def cap_sublevel(f, feats, fsize, eps=0.12, base=16, box=(0.0, 1.0), nmax=3500, inside=None, info=False):
    """logarithmic capacity of {z in D: f(z) <= 0} (numerical, relative error of order eps)."""
    kw = {} if inside is None else {'inside': inside}
    while True:
        t = Tree(f, feats, fsize, eps=eps, base=base, box=box, **kw)
        n = len(t.bc)
        if n <= nmax:
            break
        eps *= 1.4
    if n == 0:
        if len(t.ic) == 0:
            return (0.0, t) if info else 0.0
    pts = t.refine_points() if n else np.zeros(0, complex)
    rad = 0.55 * t.bh
    # merge points that are too close: keep a maximal subset with mutual distance > 0.5*(sizes)
    order = np.argsort(-rad)
    if n > 0:
        keep = np.ones(n, bool)
        d = np.abs(pts[:, None] - pts[None, :])
        np.fill_diagonal(d, np.inf)
        for i in order[::-1]:            # small ones first removed if they collide with a larger one
            if keep[i]:
                j = np.nonzero(keep & (d[i] < 0.8 * np.maximum(rad, rad[i])))[0]
                if len(j) and (rad[j] >= rad[i]).any():
                    keep[i] = False
        pts, rad = pts[keep], rad[keep]
    c, q = cap_of_cells(pts, rad)
    return (c, t) if info else c


if __name__ == "__main__":
    # validation of the capacity routine on sets with known capacity
    np.set_printoptions(precision=4)
    inside_all = lambda z: np.ones(np.shape(z), bool)

    def test(name, f, exact, feats, fsize, box, inside=inside_all):
        for eps in (0.2, 0.1, 0.05):
            c = cap_sublevel(f, feats, fsize, eps=eps, box=box, inside=inside)
            print("%-34s eps=%.2f  cap=%.5g exact=%.5g ratio=%.4f" % (name, eps, c, exact, c / exact))

    r = 1e-7
    test("disc r=1e-7", lambda z: np.abs(z - 0.3) - r, r, [0.3], [r], (0.0, 1.0))
    test("half disc (cap 0.7698 r)", lambda z: np.abs(z - 1.0) - 0.1, None or 0.1 * 4 / 3 ** 1.5, [1.0], [0.1], (0.0, 1.0),
         inside=lambda z: z.real < 1.0)
    # two discs: compare with fine ring discretisation
    a, b, r1, r2 = 0.2, 0.2 + 3e-3, 1e-3, 5e-4
    e = Elements.join(circle_elements(a, r1, 200), circle_elements(b, r2, 200))
    q, M = equilibrium(e.pot(e.p))
    test("two discs", lambda z: np.minimum(np.abs(z - a) - r1, np.abs(z - b) - r2), np.exp(M), [a, b], [r1, r2], (0.0, 1.0))
    # lemniscate |z^2-1/4| <= s : capacity sqrt(s)
    for s in (0.24, 0.1, 1e-6):
        test("lemniscate s=%g" % s, lambda z: np.log(np.abs(z * z - .25)) - np.log(s), np.sqrt(s), [.5, -.5], [s, s], (0.0, 1.0))
    # ellipse semi axes A,B: (A+B)/2
    test("ellipse 0.5 x 0.05", lambda z: (z.real / .5) ** 2 + (z.imag / .05) ** 2 - 1, 0.275, [0, .45, -.45, .25, -.25], [.05, .02, .02, .05, .05], (0.0, 1.0))

"""Rigorous ball-arithmetic certificates for the gradient flow of
U_f = log|f| - |z|^2/2, valid simultaneously for every entire f in the family

    F_eps(g, R0) = { f entire : sup_{|z| <= R0 + 1} |f(z) - g(z)| <= eps },

g a polynomial with exact rational coefficients.  By Cauchy's estimate on the
unit disk, every f in F_eps satisfies |f^{(j)}(z) - g^{(j)}(z)| <= j! eps for
|z| <= R0; all enclosures below are of the form "g-enclosure + j! eps" and are
therefore uniform over the family.  Arithmetic: arb/acb balls (python-flint),
128-bit working precision.  Points used as centres are exact binary floats.

Notation (w in the paper is psi here):
  phi = f'/f,  psi = phi' = f''/f - (f'/f)^2,  G = phi - conj(z),
  V = -grad U = z - conj(phi)  (so |V| = |G|),
  Hess U ~ [[Re psi - 1, -Im psi], [-Im psi, -Re psi - 1]],  ||Hess U|| = 1 + |psi|.
"""
import math
import cmath
from fractions import Fraction

import numpy as np
from flint import arb, acb, acb_poly, fmpq, ctx

ctx.prec = 128
UNIT = arb(0, 1)  # the interval [-1, 1]
PI = arb.pi()


def A(x):
    if isinstance(x, arb):
        return x
    if isinstance(x, Fraction):
        return arb(fmpq(x.numerator, x.denominator))
    return arb(x)


def C(z):
    z = complex(z)
    return acb(arb(z.real), arb(z.imag))


def sq(rad):
    """complex square [-rad, rad]^2 (contains the closed disk of radius rad)."""
    R = UNIT * A(rad).upper()
    return acb(R, R)


def up(x):
    return float(A(x).upper()) * (1 + 1e-12) + 1e-300


class Fam:
    def __init__(self, coeffs, eps, R0, name='g'):
        self.name = name
        self.coeffs = [Fraction(c) for c in coeffs]
        self.n = len(coeffs) - 1
        P = acb_poly([acb(A(c)) for c in self.coeffs])
        self.P = [P]
        for _ in range(self.n):
            self.P.append(self.P[-1].derivative())
        self.eps = A(eps)
        self.R0 = A(R0)
        self.fact = [arb(math.factorial(k)) for k in range(self.n + 2)]
        self.calls = 0
        self.np_c = [np.array([float(c) for c in reversed(self.coeffs)])]
        for _ in range(3):
            self.np_c.append(np.polyder(self.np_c[-1]))

    # ---------------- uniform enclosures ----------------
    def enc(self, c, r, jmax=2):
        """[B_0..B_jmax] with f^{(j)}(z) in B_j for all z in closed D(c, r), all f in F_eps."""
        self.calls += 1
        r = A(r)
        if not (c.abs_upper() + r < self.R0):
            raise ValueError('point outside certified region')
        D = [self.P[k](c) for k in range(self.n + 1)]
        out = []
        for j in range(jmax + 1):
            rad = self.eps * self.fact[j]
            rp = arb(1)
            for k in range(j + 1, self.n + 1):
                rp = rp * r
                rad = rad + D[k].abs_upper() * rp / self.fact[k - j]
            out.append(D[j] + sq(rad))
        return out

    def psi(self, c, r):
        f0, f1, f2 = self.enc(c, r)
        if not (f0.abs_lower() > 0):
            return None
        ph = f1 / f0
        return f2 / f0 - ph * ph

    def point(self, c):
        f0, f1, f2 = self.enc(c, arb(0))
        if not (f0.abs_lower() > 0):
            return None
        return f0, f1, f2

    def G_point(self, c):
        f0, f1, _ = self.point(c)
        return f1 / f0 - c.conjugate()

    def V_point(self, c):
        f0, f1, _ = self.point(c)
        return c - (f1 / f0).conjugate()

    def U_point(self, c):
        f0, _, _ = self.point(c)
        return abs(f0).log() - (c * c.conjugate()).real / 2

    def cell(self, c, r):
        """(U-enclosure over D(c,r), clean) where clean => no critical point of U_f in D(c,r)
        (|G(c)| > (1 + sup|psi|) r, mean-value bound for G)."""
        r = A(r)
        f0, f1, f2 = self.enc(c, r)
        p0, p1, _ = self.enc(c, arb(0))
        if not (f0.abs_lower() > 0):
            hi = f0.abs_upper()
            zlo = c.abs_lower() - r
            zlo2 = zlo * zlo if zlo > 0 else arb(0)
            Ub = arb(-10**6).union(hi.log() - zlo2 / 2) if hi > 0 else arb(-10**6)
            return Ub, False
        ph = f1 / f0
        ps = f2 / f0 - ph * ph
        L = 1 + ps.abs_upper()
        G = p1 / p0 - c.conjugate()
        Uc = abs(p0).log() - (c * c.conjugate()).real / 2
        rad = G.abs_upper() * r + L * r * r / 2
        return Uc + UNIT * rad.upper(), bool(G.abs_lower() > L * r)

    def V_disk(self, c, r):
        """(V(c) ball, Lipschitz bound L = 1 + sup|psi|): V(D(c,r)) subset D(V(c), L r)."""
        ps = self.psi(c, r)
        if ps is None:
            return None, None
        return self.V_point(c), 1 + ps.abs_upper()

    def U_disk(self, c, r):
        """enclosure of U over D(c, r) (mean-value form; falls back to a crude upper bound near zeros)."""
        r = A(r)
        ps = self.psi(c, r)
        if ps is not None:
            G = self.G_point(c)
            rad = G.abs_upper() * r + (1 + ps.abs_upper()) * r * r / 2
            return self.U_point(c) + UNIT * rad.upper()
        f0 = self.enc(c, r, 0)[0]
        hi = f0.abs_upper()
        zlo = c.abs_lower() - r
        zlo2 = zlo * zlo if zlo > 0 else arb(0)
        return arb(-10**6).union(hi.log() - zlo2 / 2) if hi > 0 else arb(-10**6)

    # ---------------- float numerics for g (non-rigorous, used only to build candidates) ----------------
    def g_np(self, z, j=0):
        return np.polyval(self.np_c[j], z)

    def V_np(self, z):
        return z - np.conj(self.g_np(z, 1) / self.g_np(z, 0))

    def psi_np(self, z):
        g0, g1, g2 = self.g_np(z), self.g_np(z, 1), self.g_np(z, 2)
        return g2 / g0 - (g1 / g0) ** 2

    def U_np(self, z):
        return np.log(np.abs(self.g_np(z))) - np.abs(z) ** 2 / 2

    def newton_crit(self, z, it=60):
        for _ in range(it):
            G = self.g_np(z, 1) / self.g_np(z, 0) - np.conj(z)
            ps = self.psi_np(z)
            z = z - (np.conj(ps) * G + np.conj(G)) / (abs(ps) ** 2 - 1)
        return complex(z)


# ---------------- critical points ----------------
def krawczyk(F, zt, rho):
    """Krawczyk test for G = phi - conj z on the square X = zt + [-rho, rho]^2.
    Returns (ok, kind, psi-enclosure).  ok => unique critical point of U_f in X for every f;
    kind = 'saddle' if |psi| > 1 on X, 'max' if |psi| < 1 on X."""
    zc = C(zt)
    Gc = F.G_point(zc)
    ps = F.psi(zc, A(rho) * arb(2).sqrt())
    if ps is None:
        return False, None, None
    pm = complex(float(ps.real.mid()), float(ps.imag.mid()))
    Jm = np.array([[pm.real - 1, -pm.imag], [pm.imag, pm.real + 1]])
    Y = np.linalg.inv(Jm)
    Ya = [[arb(float(Y[i, j])) for j in range(2)] for i in range(2)]
    J = [[ps.real - 1, -ps.imag], [ps.imag, ps.real + 1]]
    Gv = [Gc.real, Gc.imag]
    box = UNIT * A(rho)
    ok = True
    for i in range(2):
        s = -(Ya[i][0] * Gv[0] + Ya[i][1] * Gv[1])
        for j in range(2):
            m = (1 if i == j else 0) - (Ya[i][0] * J[0][j] + Ya[i][1] * J[1][j])
            s = s + m * box
        ok = ok and bool(s.upper() < A(rho)) and bool(s.lower() > -A(rho))
    kind = 'saddle' if ps.abs_lower() > 1 else ('max' if ps.abs_upper() < 1 else None)
    return ok, kind, ps


def max_disk_unique(F, c, R, ncell=24):
    """|psi| < 1 on all of D(c, R) (cells covering the disk) => G injective on D(c,R)
    (averaged Jacobians have det |psi_bar|^2 - 1 < 0), so at most one critical point there."""
    worst = 0.0
    h = 2 * R / ncell
    for i in range(ncell):
        for j in range(ncell):
            q = complex(c) + complex(-R + (i + .5) * h, -R + (j + .5) * h)
            if abs(q - c) > R + h:
                continue
            ps = F.psi(C(q), h / math.sqrt(2) * (1 + 1e-9))
            if ps is None:
                return False, 9.9
            worst = max(worst, up(ps.abs_upper()))
            if not (ps.abs_upper() < 1):
                return False, worst
    return True, worst


# ---------------- rotations ----------------
class Frame:
    """z = s + rot * (u + i v), rot an exact unit complex number (rational parametrisation)."""

    def __init__(self, s, theta0):
        self.s = complex(s)
        a = -theta0 / 2.0
        t = Fraction(math.tan(a / 2)).limit_denominator(10**6)
        self.t = t
        num = acb(A(1 - t * t), A(2 * t))
        self.rot = num / A(1 + t * t)                 # exact unit complex up to ball radius ~2^-128
        self.rotf = complex((1 - float(t) ** 2) / (1 + float(t) ** 2), 2 * float(t) / (1 + float(t) ** 2))
        self.rot2 = self.rot * self.rot

    def z(self, u, v):
        return self.s + self.rotf * complex(u, v)


def rotation_exact(kind):
    """special exact frames: 'minus_i' gives rot = -i (theta0 = pi)."""
    return kind


def cone_block(F, fr, alpha, beta, kappa, ncu, ncv):
    """cone condition on block B = {|u| <= alpha, |v| <= beta} (frame fr) with slope kappa:
    for psi~ = psi * rot^2 on every cell: Re psi~ > 1 and 4 kappa^2 (Re^2 - 1) > (1-kappa^2)^2 Im^2.
    Returns (ok, min Re psi~ - 1, worst margin)."""
    hu, hv = 2 * alpha / ncu, 2 * beta / ncv
    rad = 0.5 * math.hypot(hu, hv) * (1 + 1e-9) + 1e-12
    k2 = A(kappa) ** 2
    minre, worst = 9.9, 9.9
    for i in range(ncu):
        for j in range(ncv):
            u = -alpha + (i + .5) * hu
            v = -beta + (j + .5) * hv
            q = fr.z(u, v)
            ps = F.psi(C(q), rad)
            if ps is None:
                return False, -1, -1
            pt = ps * fr.rot2
            x, y = pt.real, pt.imag
            cond = 4 * k2 * (x * x - 1) - (1 - k2) ** 2 * y * y
            minre = min(minre, float((x - 1).lower()))
            worst = min(worst, float(cond.lower()))
            if not (x > 1 and cond > 0):
                return False, minre, worst
    return True, minre, worst


# ---------------- zeros: Rouche + trapping disks ----------------
def rouche_disk(F, a, r):
    """exactly one zero of f in D(a, r) for all f in F_eps (Rouche vs. the linear Taylor term)."""
    c = C(a)
    D = [F.P[k](c) for k in range(F.n + 1)]
    r = A(r)
    err = D[0].abs_upper() + F.eps
    rp = r
    for k in range(2, F.n + 1):
        rp = rp * r
        err = err + D[k].abs_upper() * rp / F.fact[k]
    return bool(err < D[1].abs_lower() * r), float(err.upper()), float((D[1].abs_lower() * r).lower())


def circle_cover(a, r, K):
    a = complex(a)
    out = []
    for k in range(K):
        th = 2 * math.pi * (k + .5) / K
        out.append((a + r * cmath.exp(1j * th), r * math.pi / K * 1.0001 + 1e-12))
    return out


def trap_disk(F, a, r, K, inward=True):
    """flow points strictly inward (inward=True: V.(z-a) < 0) or outward on the circle |z - a| = r."""
    worst = 9.9
    for q, rho in circle_cover(a, r, K):
        f0, f1, _ = F.enc(C(q), rho)
        if not (f0.abs_lower() > 0):
            return False, -1
        Vb = (C(q) + sq(rho)) - (f1 / f0).conjugate()
        dz = C(q - a) + sq(rho)
        val = (dz.conjugate() * Vb).real
        s = -val if inward else val
        worst = min(worst, float(s.lower()))
        if not (s > 0):
            return False, worst
    return True, worst


def clean_disk(F, a, r, ncell=16):
    """no critical point of U_f in D(a, r): |G(c)| > (1 + sup|psi|) rho on every cell."""
    h = 2 * r / ncell
    for i in range(ncell):
        for j in range(ncell):
            q = complex(a) + complex(-r + (i + .5) * h, -r + (j + .5) * h)
            if abs(q - a) > r + h:
                continue
            rho = h / math.sqrt(2) * (1 + 1e-9)
            f0, f1, f2 = F.enc(C(q), rho)
            if not (f0.abs_lower() > 0):
                # cell may contain the zero: use F = f' - conj(z) f, nonzero near a simple zero
                Fz = f1 - (C(q) + sq(rho)).conjugate() * f0
                if not (Fz.abs_lower() > 0):
                    return False
                continue
            ps = F.psi(C(q), rho)
            G = F.G_point(C(q))
            if not (G.abs_lower() > (1 + ps.abs_upper()) * rho):
                Fz = f1 - (C(q) + sq(rho)).conjugate() * f0
                if not (Fz.abs_lower() > 0):
                    return False
    return True


# ---------------- exact planar geometry for polygons ----------------
def _fr(z):
    return Fraction(z.real), Fraction(z.imag)


def _orient(a, b, c):
    return (b[0] - a[0]) * (c[1] - a[1]) - (b[1] - a[1]) * (c[0] - a[0])


def _seg_inter(p1, p2, q1, q2):
    """exact closed-segment intersection test (Fractions)."""
    d1 = _orient(q1, q2, p1)
    d2 = _orient(q1, q2, p2)
    d3 = _orient(p1, p2, q1)
    d4 = _orient(p1, p2, q2)
    if ((d1 > 0 and d2 < 0) or (d1 < 0 and d2 > 0)) and ((d3 > 0 and d4 < 0) or (d3 < 0 and d4 > 0)):
        return True

    def on(a, b, c):
        return min(a[0], b[0]) <= c[0] <= max(a[0], b[0]) and min(a[1], b[1]) <= c[1] <= max(a[1], b[1])
    if d1 == 0 and on(q1, q2, p1):
        return True
    if d2 == 0 and on(q1, q2, p2):
        return True
    if d3 == 0 and on(p1, p2, q1):
        return True
    if d4 == 0 and on(p1, p2, q2):
        return True
    return False


def _bbox_disjoint(a, b, c, d):
    return (max(a.real, b.real) < min(c.real, d.real) or max(c.real, d.real) < min(a.real, b.real) or
            max(a.imag, b.imag) < min(c.imag, d.imag) or max(c.imag, d.imag) < min(a.imag, b.imag))


def polygon_simple(V):
    """exact check that the closed polygon with float vertices V (list of complex) is simple.
    Candidate pairs from a spatial hash; float bounding boxes are compared exactly (floats are
    exact rationals); remaining pairs are decided in exact rational arithmetic."""
    n = len(V)
    P = [None] * n

    def Pk(i):
        if P[i] is None:
            P[i] = _fr(V[i])
        return P[i]
    segs = [(i, (i + 1) % n) for i in range(n)]
    xs = np.array([z.real for z in V])
    ys = np.array([z.imag for z in V])
    L = max(np.max(np.abs(np.diff(np.append(xs, xs[0])))), np.max(np.abs(np.diff(np.append(ys, ys[0])))))
    cell = max(L, 1e-6) * 1.01
    grid = {}
    for k, (i, j) in enumerate(segs):
        x0, x1 = sorted((xs[i], xs[j]))
        y0, y1 = sorted((ys[i], ys[j]))
        for gx in range(int(math.floor(x0 / cell)) - 1, int(math.floor(x1 / cell)) + 2):
            for gy in range(int(math.floor(y0 / cell)) - 1, int(math.floor(y1 / cell)) + 2):
                grid.setdefault((gx, gy), []).append(k)
    checked = set()
    for lst in grid.values():
        for a_ in range(len(lst)):
            for b_ in range(a_ + 1, len(lst)):
                k1, k2 = lst[a_], lst[b_]
                if (k1, k2) in checked:
                    continue
                checked.add((k1, k2))
                i1, j1 = segs[k1]
                i2, j2 = segs[k2]
                adjacent = (j1 == i2) or (j2 == i1)
                if adjacent:
                    # consecutive segments: must meet only at the shared vertex (no fold-back)
                    if j1 == i2:
                        a, b, c = Pk(i1), Pk(j1), Pk(j2)
                    else:
                        a, b, c = Pk(i2), Pk(j2), Pk(j1)
                    if _orient(a, b, c) == 0:
                        dot = (b[0] - a[0]) * (c[0] - b[0]) + (b[1] - a[1]) * (c[1] - b[1])
                        if dot <= 0:
                            return False, (k1, k2)
                    continue
                if _bbox_disjoint(V[i1], V[j1], V[i2], V[j2]):
                    continue
                if _seg_inter(Pk(i1), Pk(j1), Pk(i2), Pk(j2)):
                    return False, (k1, k2)
    return True, len(checked)


def signed_area(V):
    s = Fraction(0)
    P = [_fr(z) for z in V]
    for i in range(len(P)):
        a, b = P[i], P[(i + 1) % len(P)]
        s += a[0] * b[1] - a[1] * b[0]
    return s / 2


# ---------------- winding number of f along a closed polygon ----------------
def winding_zero(F, V, maxdepth=12):
    """rigorous: f != 0 on the closed polygon V and its winding number about 0 is 0
    (=> f has no zero inside, for every f in F_eps).  Returns (ok, total arg change enclosure)."""
    total = arb(0)
    n = len(V)
    pieces = 0

    def piece(Pa, Qa, depth):
        # Pa, Qa: exact dyadic points of the true polygon edge (subdivision stays on the edge)
        nonlocal total, pieces
        c = (Pa + Qa) / 2
        rho = ((Qa - Pa) / 2).abs_upper()
        B = F.enc(c, rho, 0)[0]
        if not (B.abs_lower() > 0) or not _sector_ok(B):
            if depth >= maxdepth:
                return False
            return piece(Pa, c, depth + 1) and piece(c, Qa, depth + 1)
        fp = F.enc(Pa, arb(0), 0)[0]
        fq = F.enc(Qa, arb(0), 0)[0]
        d = (fq * fp.conjugate()).arg()
        if not d.is_finite():
            return False
        total = total + d
        pieces += 1
        return True

    for i in range(n):
        if not piece(C(V[i]), C(V[(i + 1) % n]), 0):
            return False, None, pieces
    ok = bool(total < PI) and bool(total > -PI)
    return ok, total, pieces


def _sector_ok(B):
    """the square ball B lies in an open half-plane through 0 and its argument spread is < pi/2."""
    lo = B.abs_lower()
    rad = max(float(B.real.rad()), float(B.imag.rad())) * math.sqrt(2)
    return float(lo.lower()) > 2 * rad


# ---------------- grid covers of polygonal regions ----------------
def _seg_meets_square(p, q, x0, x1, y0, y1):
    """exact: the closed segment [p, q] meets the closed square [x0, x1] x [y0, y1] (Fractions).
    Separating axes of a segment and a square: the two coordinate axes and the normal of pq."""
    if max(p[0], q[0]) < x0 or min(p[0], q[0]) > x1 or max(p[1], q[1]) < y0 or min(p[1], q[1]) > y1:
        return False
    s = [_orient(p, q, c) for c in ((x0, y0), (x1, y0), (x1, y1), (x0, y1))]
    return not (min(s) > 0 or max(s) < 0)


def polygon_cells(V, h):
    """exact selection of the grid squares [k h, (k+1) h] x [j h, (j+1) h] (h a power of 2) that meet the closed
    region bounded by the simple closed polygon V (float vertices).  These are the squares that meet an edge,
    and the squares whose centre has odd crossing number; a square that meets no edge lies in one component of
    the complement of V, so its parity is constant.  Crossings with the horizontal ray through the centre are
    computed in exact rational arithmetic (half-open rule).  Returns (edge squares, interior squares) as (k, j)."""
    n = len(V)
    P = [_fr(z) for z in V]
    H = Fraction(h)
    edge = set()
    for i in range(n):
        p, q = P[i], P[(i + 1) % n]
        for k in range(math.floor(min(p[0], q[0]) / H) - 1, math.floor(max(p[0], q[0]) / H) + 2):
            for j in range(math.floor(min(p[1], q[1]) / H) - 1, math.floor(max(p[1], q[1]) / H) + 2):
                if (k, j) not in edge and _seg_meets_square(p, q, k * H, (k + 1) * H, j * H, (j + 1) * H):
                    edge.add((k, j))
    k0 = math.floor(min(p[0] for p in P) / H) - 1
    k1 = math.floor(max(p[0] for p in P) / H) + 1
    j0 = math.floor(min(p[1] for p in P) / H) - 1
    j1 = math.floor(max(p[1] for p in P) / H) + 1
    inner = []
    for j in range(j0, j1 + 1):
        yc = (j + Fraction(1, 2)) * H
        xs = [p[0] + (yc - p[1]) * (q[0] - p[0]) / (q[1] - p[1])
              for p, q in ((P[i], P[(i + 1) % n]) for i in range(n)) if (p[1] > yc) != (q[1] > yc)]
        for k in range(k0, k1 + 1):
            if (k, j) in edge:
                continue
            xc = (k + Fraction(1, 2)) * H
            if sum(1 for x in xs if x > xc) % 2 == 1:
                inner.append((k, j))
    return sorted(edge), inner


def cover_cells(F, cells, h, maxdepth=4):
    """f != 0 and grad U_f != 0 on every grid square (k, j) of side h, for every f in F_eps.  A square is enclosed
    in its circumscribed disk D(c, rho) and certified by Fam.cell (f-enclosure bounded away from 0 and
    |G(c)| > (1 + sup|psi|) rho); otherwise it is split into four squares, up to maxdepth.
    Returns (ok, number of pieces evaluated, first failing square or None)."""
    npieces = 0

    def piece(x0, y0, s, depth):
        nonlocal npieces
        npieces += 1
        _, clean = F.cell(C(complex(x0 + s / 2, y0 + s / 2)), s / math.sqrt(2) * (1 + 1e-9))
        if clean:
            return True
        if depth >= maxdepth:
            return False
        t = s / 2
        return all(piece(x0 + a * t, y0 + b * t, t, depth + 1) for a in (0, 1) for b in (0, 1))

    for k, j in cells:
        if not piece(k * h, j * h, h, 0):
            return False, npieces, (k, j)
    return True, npieces, None


# ---------------- tubes for separatrices ----------------
def build_wall(F, p0, sign, side, alpha_w, target, rT, cstep=0.25, dsmax=0.01, maxsteps=200000):
    """float construction of a polygonal wall: integrate dz/ds = e^{i side alpha_w} W/|W|, W = sign V."""
    z = complex(p0)
    pts = [z]
    rot = cmath.exp(1j * side * alpha_w)
    for _ in range(maxsteps):
        W = sign * complex(F.V_np(z))
        ps = abs(complex(F.psi_np(z)))
        ds = min(dsmax, cstep * alpha_w * abs(W) / (1 + ps))
        d1 = rot * W / abs(W)
        zm = z + 0.5 * ds * d1
        Wm = sign * complex(F.V_np(zm))
        z = z + ds * rot * Wm / abs(Wm)
        pts.append(z)
        if abs(z - target) < 0.8 * rT:
            return pts, True
    return pts, False


def certify_wall(F, pts, sign, side, maxdepth=6):
    """V.n_in > 0 on every segment, n_in = -i side (q-p) (interior to the right of the left wall, side=+1,
    and to the left of the right wall, side=-1).  W = sign V.  Returns (ok, n_checks, worst margin)."""
    nchk = 0
    worst = 9.9

    def seg(Pa, Qa, N, Nabs, depth):
        # [Pa, Qa]: exact dyadic sub-segment of the true edge; N: normal of the true edge, |N| <= Nabs
        nonlocal nchk, worst
        c = (Pa + Qa) / 2
        rho = ((Qa - Pa) / 2).abs_upper()       # [Pa, Qa] subset D(c, rho)
        Vc, L = F.V_disk(c, rho)
        if Vc is None:
            return False
        val = (N.conjugate() * (sign * Vc)).real - L * rho * Nabs
        nchk += 1
        if val > 0:
            worst = min(worst, float(val.lower()) / float(Nabs.upper()))
            return True
        if depth >= maxdepth:
            return False
        return seg(Pa, c, N, Nabs, depth + 1) and seg(c, Qa, N, Nabs, depth + 1)

    for i in range(len(pts) - 1):
        Pa, Qa = C(pts[i]), C(pts[i + 1])
        N = acb(0, -side) * (Qa - Pa)           # exact inward normal of the true edge
        if not seg(Pa, Qa, N, N.abs_upper(), 0):
            return False, nchk, worst, i
    return True, nchk, worst, None


def certify_entrance(F, p, q, o, sign, npiece=64):
    """sign*V . o > 0 on the segment [p, q] (o exact unit complex given as acb)."""
    worst = 9.9
    Pa, Qa = C(p), C(q)
    for k in range(npiece):
        a = Pa + (Qa - Pa) * k / npiece
        b = Pa + (Qa - Pa) * (k + 1) / npiece
        c = (a + b) / 2
        rho = ((b - a) / 2).abs_upper() + A(1e-30)
        Vc, L = F.V_disk(c, rho)
        val = (o.conjugate() * (sign * Vc)).real - L * rho
        worst = min(worst, float(val.lower()))
        if not (val > 0):
            return False, worst
    return True, worst


# ---------------- superlevel floods ----------------
def flood(F, level, seeds, h, box, allowed, maxcells=400000, maxdepth=3, maxabs=2.9):
    """Over-approximate the connected component(s) of {U_f > level} that meet the seed points,
    by 8-connected flooding of grid squares of side h (grid origin 0) that are not certified low.
    Each flooded square must be certified free of critical points of U_f, or be contained in one of
    the `allowed` regions (dicts with 'kind' and 'contains(center, half)' ); squares are subdivided
    up to maxdepth.  Returns dict with status and the set of allowed regions met."""
    from collections import deque
    x0, x1, y0, y1 = box
    seen = {}
    met = set()
    q = deque()
    for s in seeds:
        key = (int(math.floor(s.real / h)), int(math.floor(s.imag / h)))
        if key not in seen:
            seen[key] = None
            q.append(key)
    nflood = 0

    def classify(cx, cy, hh, depth):
        """returns ('low'|'ok', set_of_allowed_met) or ('fail', None)"""
        c = complex(cx, cy)
        rho = hh / math.sqrt(2) * (1 + 1e-9) + 1e-15
        Ub, clean = F.cell(C(c), rho)
        if Ub.upper() < A(level):
            return 'low', set()
        if clean:
            return 'ok', set()
        for k, reg in enumerate(allowed):
            if reg['contains'](c, hh / 2):
                return 'ok', {k}
        if depth >= maxdepth:
            return 'fail', None
        res, mm = 'low', set()
        for dx in (-.25, .25):
            for dy in (-.25, .25):
                r2, m2 = classify(cx + dx * hh, cy + dy * hh, hh / 2, depth + 1)
                if r2 == 'fail':
                    return 'fail', None
                if r2 == 'ok':
                    res = 'ok'
                    mm |= m2
        return res, mm

    while q:
        i, j = q.popleft()
        cx, cy = (i + .5) * h, (j + .5) * h
        if not (x0 < cx - h and cx + h < x1 and y0 < cy - h and cy + h < y1) or abs(complex(cx, cy)) + h > maxabs:
            return {'status': 'escaped', 'cell': (cx, cy), 'nflood': nflood}
        res, mm = classify(cx, cy, h, 0)
        if res == 'fail':
            return {'status': 'unresolved', 'cell': (cx, cy), 'nflood': nflood}
        seen[(i, j)] = res
        if res == 'low':
            continue
        nflood += 1
        met |= mm
        if nflood > maxcells:
            return {'status': 'too-big', 'nflood': nflood}
        for di in (-1, 0, 1):
            for dj in (-1, 0, 1):
                k2 = (i + di, j + dj)
                if k2 not in seen:
                    seen[k2] = None
                    q.append(k2)
    return {'status': 'ok', 'nflood': nflood, 'met': met, 'ncells': len(seen), 'flooded':
            [k for k, v in seen.items() if v == 'ok']}

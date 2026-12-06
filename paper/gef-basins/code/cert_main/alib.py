"""Ball-arithmetic library for the certification of Propositions D and B (independent of ../cert_design/ivlib.py).

Enclosures: python-flint arb/acb at 128 bits.  For f = g + h with |h|<=e0, |h'|<=e1, |h''|<=e2 at a point z
with |g(z)| > e0, the following hold pointwise (L = f'/f, w = L'):
    |L_f - L_g| <= dL = e1/(|g|-e0) + e0 |g'| / (|g| (|g|-e0))
    |w_f - w_g| <= dW = e2/(|g|-e0) + e0 |g''| / (|g| (|g|-e0)) + dL (2|L_g| + dL)
(from L_f - L_g = (h'g - g'h)/(fg), f''/f - g''/g = (h''g - g''h)/(fg), L_f^2 - L_g^2 = (L_f-L_g)(2L_g + L_f-L_g)).
Over a box we use the lower bound of |g| and upper bounds of |g'|, |g''|, |L_g|; the bounds are monotone in these.
So every predicate below, when True, holds at every point of the box and for every admissible h.
grad U = conj(L) - z,  U_x = Re L - x,  U_y = -Im L - y,  Hess U = [[Re w - 1, -Im w], [-Im w, -Re w - 1]].

Geometry helpers use exact rational arithmetic (fractions.Fraction of the binary64 doubles)."""
from fractions import Fraction as Fr
import numpy as np
from flint import arb, acb, ctx

ctx.prec = 128


def ivl(x0, x1):
    """arb ball containing the real interval [x0, x1] (x0, x1 doubles or arbs)."""
    a, b = arb(x0), arb(x1)
    return a.union(b)


def box(x0, x1, y0, y1):
    return acb(ivl(x0, x1), ivl(y0, y1))


def up(x):
    """exact arb upper bound of a real ball"""
    return arb(x.upper())


def lo(x):
    return arb(x.lower())


class Pert:
    """g-quantities plus analytic perturbation radii.  gfun(z) -> (g, g', g'') as acb."""

    def __init__(self, gfun, eps, rmax):
        self.gfun = gfun
        self.e0 = arb(eps)
        self.e1 = arb(eps)
        self.e2 = 2 * arb(eps)
        self.rmax = arb(rmax)
        self.nevals = 0

    def q(self, z):
        """returns (Lg, wg, dL, dW) or None when |g| > e0 is not certified on the box."""
        if not (abs(z) < self.rmax):
            raise ValueError("box leaves the Cauchy disk")
        self.nevals += 1
        g, g1, g2 = self.gfun(z)
        glo = lo(abs(g))
        if not (glo > self.e0):
            return None
        g1u, g2u = up(abs(g1)), up(abs(g2))
        Lg = g1 / g
        Lgu = up(abs(Lg))
        den = glo - self.e0
        dL = up(self.e1 / den + self.e0 * g1u / (glo * den))
        wg = g2 / g - Lg * Lg
        dW = up(self.e2 / den + self.e0 * g2u / (glo * den) + dL * (2 * Lgu + dL))
        return Lg, wg, dL, dW

    # ---- predicates on a box z (acb) ----
    def Ux_pos(self, z):
        r = self.q(z)
        return r is not None and bool(r[0].real - z.real - r[2] > 0)

    def Ux_neg(self, z):
        r = self.q(z)
        return r is not None and bool(r[0].real - z.real + r[2] < 0)

    def Uy_pos(self, z):
        r = self.q(z)
        return r is not None and bool(-r[0].imag - z.imag - r[2] > 0)

    def Uy_neg(self, z):
        r = self.q(z)
        return r is not None and bool(-r[0].imag - z.imag + r[2] < 0)

    def Rew_lt_m1(self, z):
        r = self.q(z)
        return r is not None and bool(r[1].real + r[3] < -1)

    def absw_lt_1(self, z):
        r = self.q(z)
        return r is not None and bool(abs(r[1]) + r[3] < 1)

    def grad_nonzero(self, z):
        r = self.q(z)
        if r is None:
            return False
        G = r[0].conjugate() - z
        return bool(abs(G) - r[2] > 0)

    def flux(self, z, n, sign):
        """<sign * grad U_f, n> > 0 on the box, n an acb vector (not nec. unit)."""
        r = self.q(z)
        if r is None:
            return False
        G = r[0].conjugate() - z
        val = sign * (G.real * n.real + G.imag * n.imag) - r[2] * up(abs(n))
        return bool(val > 0)


# ---------------- coverings ----------------
def cover_box(pred, x0, x1, y0, y1, maxdepth=16, depth=0, st=None):
    if st is not None:
        st['n'] = st.get('n', 0) + 1
    if pred(box(x0, x1, y0, y1)):
        return True
    if depth >= maxdepth:
        if st is not None:
            st.setdefault('fail', []).append((x0, x1, y0, y1))
        return False
    if x1 - x0 >= y1 - y0:
        m = 0.5 * (x0 + x1)
        return (cover_box(pred, x0, m, y0, y1, maxdepth, depth + 1, st) and
                cover_box(pred, m, x1, y0, y1, maxdepth, depth + 1, st))
    m = 0.5 * (y0 + y1)
    return (cover_box(pred, x0, x1, y0, m, maxdepth, depth + 1, st) and
            cover_box(pred, x0, x1, m, y1, maxdepth, depth + 1, st))


def cover_segment(pred, a, b, maxdepth=24, st=None):
    """pred(zbox) on enclosures of {a + t(b-a): t in [t0,t1]} (exact parametrisation, dyadic t)."""
    A = acb(float(a.real), float(a.imag))
    D = acb(float(b.real), float(b.imag)) - A
    stack = [(0, 1, 0)]  # t0 = k/2^d, as (k, 2^d)
    ok = True
    while stack:
        k, den, d = stack.pop()
        T = ivl(arb(k) / den, arb(k + 1) / den)
        if st is not None:
            st['n'] = st.get('n', 0) + 1
        if pred(A + T * D):
            continue
        if d >= maxdepth:
            if st is not None:
                st.setdefault('fail', []).append((a, b, k, den))
            ok = False
            continue
        stack.append((2 * k, 2 * den, d + 1))
        stack.append((2 * k + 1, 2 * den, d + 1))
    return ok


def cover_circle(pred, c, r, maxdepth=22, st=None, nstart=64):
    """pred(zbox, ebox) on enclosures of c + r e^{i phi}, phi in [0, 2 pi] (exactly the full circle)."""
    C = acb(float(c.real), float(c.imag))
    R = arb(float(r))
    twopi = 2 * arb.pi()
    ok = True
    stack = [(k, nstart, 0) for k in range(nstart)]
    while stack:
        k, den, d = stack.pop()
        ph = ivl(twopi * k / den, twopi * (k + 1) / den)
        e = acb(ph.cos(), ph.sin())
        if st is not None:
            st['n'] = st.get('n', 0) + 1
        if pred(C + R * e, e):
            continue
        if d >= maxdepth:
            if st is not None:
                st.setdefault('fail', []).append(('arc', k, den))
            ok = False
            continue
        stack.append((2 * k, 2 * den, d + 1))
        stack.append((2 * k + 1, 2 * den, d + 1))
    return ok


# ---------------- exact geometry ----------------
def F(z):
    return (Fr(z.real), Fr(z.imag))


def cross(o, a, b):
    return (a[0] - o[0]) * (b[1] - o[1]) - (a[1] - o[1]) * (b[0] - o[0])


def on_seg(p, a, b):
    return min(a[0], b[0]) <= p[0] <= max(a[0], b[0]) and min(a[1], b[1]) <= p[1] <= max(a[1], b[1])


def seg_intersect(a, b, c, d):
    """exact: closed segments [a,b], [c,d] intersect (points as Fraction pairs)."""
    d1, d2, d3, d4 = cross(c, d, a), cross(c, d, b), cross(a, b, c), cross(a, b, d)
    if ((d1 > 0 and d2 < 0) or (d1 < 0 and d2 > 0)) and ((d3 > 0 and d4 < 0) or (d3 < 0 and d4 > 0)):
        return True
    if d1 == 0 and on_seg(a, c, d):
        return True
    if d2 == 0 and on_seg(b, c, d):
        return True
    if d3 == 0 and on_seg(c, a, b):
        return True
    if d4 == 0 and on_seg(d, a, b):
        return True
    return False


def dist2_point_seg(p, a, b):
    """exact squared distance from p to the closed segment [a,b]."""
    dx, dy = b[0] - a[0], b[1] - a[1]
    L2 = dx * dx + dy * dy
    t = ((p[0] - a[0]) * dx + (p[1] - a[1]) * dy) / L2
    t = min(Fr(1), max(Fr(0), t))
    qx, qy = a[0] + t * dx - p[0], a[1] + t * dy - p[1]
    return qx * qx + qy * qy


def polyline_simple(P, tol=1e-7):
    """exact check that the polyline P (list of complex) is simple: non-adjacent closed segments disjoint,
    adjacent ones meet only at the common vertex (no back-tracking)."""
    Q = [F(z) for z in P]
    n = len(P) - 1
    xa = np.minimum(P[:-1].real, P[1:].real) - tol
    xb = np.maximum(P[:-1].real, P[1:].real) + tol
    ya = np.minimum(P[:-1].imag, P[1:].imag) - tol
    yb = np.maximum(P[:-1].imag, P[1:].imag) + tol
    for i in range(n):
        # adjacent: i, i+1
        if i + 1 < n:
            u = (Q[i + 1][0] - Q[i][0], Q[i + 1][1] - Q[i][1])
            v = (Q[i + 2][0] - Q[i + 1][0], Q[i + 2][1] - Q[i + 1][1])
            if u[0] * v[1] - u[1] * v[0] == 0 and u[0] * v[0] + u[1] * v[1] < 0:
                return False, ('backtrack', i)
        cand = np.nonzero((xa[i + 2:] <= xb[i]) & (xb[i + 2:] >= xa[i]) & (ya[i + 2:] <= yb[i]) & (yb[i + 2:] >= ya[i]))[0] + i + 2
        for j in cand:
            if seg_intersect(Q[i], Q[i + 1], Q[j], Q[j + 1]):
                return False, ('cross', i, j)
    return True, None


def polylines_disjoint(P1, P2, tol=1e-7):
    Q1 = [F(z) for z in P1]
    Q2 = [F(z) for z in P2]
    xa2 = np.minimum(P2[:-1].real, P2[1:].real) - tol
    xb2 = np.maximum(P2[:-1].real, P2[1:].real) + tol
    ya2 = np.minimum(P2[:-1].imag, P2[1:].imag) - tol
    yb2 = np.maximum(P2[:-1].imag, P2[1:].imag) + tol
    for i in range(len(P1) - 1):
        xa, xb = min(P1[i].real, P1[i + 1].real) - tol, max(P1[i].real, P1[i + 1].real) + tol
        ya, yb = min(P1[i].imag, P1[i + 1].imag) - tol, max(P1[i].imag, P1[i + 1].imag) + tol
        cand = np.nonzero((xa2 <= xb) & (xb2 >= xa) & (ya2 <= yb) & (yb2 >= ya))[0]
        for j in cand:
            if seg_intersect(Q1[i], Q1[i + 1], Q2[j], Q2[j + 1]):
                return False, (i, j)
    return True, None


def seg_meets_rect(a, b, x0, x1, y0, y1):
    """exact: closed segment [a,b] meets closed rectangle [x0,x1]x[y0,y1] (Fractions). Liang-Barsky."""
    t0, t1 = Fr(0), Fr(1)
    dx, dy = b[0] - a[0], b[1] - a[1]
    for p, q in ((-dx, a[0] - x0), (dx, x1 - a[0]), (-dy, a[1] - y0), (dy, y1 - a[1])):
        if p == 0:
            if q < 0:
                return False
        else:
            t = q / p
            if p < 0:
                if t > t1:
                    return False
                if t > t0:
                    t0 = t
            else:
                if t < t0:
                    return False
                if t < t1:
                    t1 = t
    return t0 <= t1


def crossing_parity(px, py, poly):
    """float even-odd test (rightward ray), vectorised over points px, py; poly: closed vertex array (complex).
    Only used for points whose distance to every edge is >= 1e-3 (then float decisions are exact)."""
    a = poly
    b = np.roll(poly, -1)
    ay, by_ = a.imag[None, :], b.imag[None, :]
    ax, bx = a.real[None, :], b.real[None, :]
    Y = py[:, None]
    X = px[:, None]
    straddle = (ay > Y) != (by_ > Y)
    with np.errstate(divide='ignore', invalid='ignore'):
        xi = ax + (Y - ay) * (bx - ax) / (by_ - ay)
    hit = straddle & (xi > X)
    return (hit.sum(axis=1) % 2) == 1

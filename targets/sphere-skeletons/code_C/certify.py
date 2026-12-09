"""Rigorous verification (python-flint arb/acb ball arithmetic) of Lemma C1 for all parameters of a cell.

Cell: m' = w0 = r0 e^{i phi0}, r0 in [ra, rb], phi0 in [pa, pb] (radians), fr in [fa, fb] (0 < fa < fb < 1);
c = (1 - lam) W(w0) + lam W(1/w0^2), lam = fr/(1 + k(w0)), k(w) = 2|w|(1+|w|^2)/(1+|w|^4)  (paper, Lemma lem:chord);
(wc, rho^2) enclosed by ball arithmetic.  Polygon: vertices v_0 = P, ..., v_m = P' (exact binary floats), |P|, |P'| > 1
(the barrier is the polygon truncated to the closed unit disc).  Checked rigorously:
  (a),(b) of Lemma C1 by exact sign tests, (c) by G > 0 on every segment (adaptive bisection in the segment parameter).
"""
import flint
from flint import arb, acb

flint.ctx.prec = 80
SQ3 = arb(3).sqrt()
I = acb(0, 1)


def abs2(z):
    return z.real ** 2 + z.imag ** 2


def W_ball(w):
    n = abs2(w)
    return (2 * w.real / (n + 1), 2 * w.imag / (n + 1), (n - 1) / (n + 1))


def cell_params(ra, rb, pa, pb, fa, fb):
    """ball enclosures (wc: acb, rho2: arb) of the image of the cell (naive interval evaluation)."""
    r0 = arb((ra + rb) / 2, (rb - ra) / 2)
    ph = arb((pa + pb) / 2, (pb - pa) / 2)
    fr = arb((fa + fb) / 2, (fb - fa) / 2)
    r2 = r0 ** 2
    q1 = 1 + r2; q2 = 1 + r2 ** 2
    k = 2 * r0 * q1 / q2
    lam = fr / (1 + k)
    # W(w0) = (2 w0/(1+|w0|^2), 1 - 2/(1+|w0|^2)),  W(1/w0^2) = (2 conj(w0)^2/(1+|w0|^4), -1 + 2/(1+|w0|^4))
    a1 = 2 * r0 / q1; a2 = 2 * r2 / q2
    x = (a1 * ph.cos(), a1 * ph.sin(), 1 - 2 / q1)
    y = (a2 * (2 * ph).cos(), -a2 * (2 * ph).sin(), -1 + 2 / q2)
    c = [(1 - lam) * x[j] + lam * y[j] for j in range(3)]
    den = 1 - c[2]
    wc = acb(c[0] / den, c[1] / den)
    rho2 = (1 - c[0] ** 2 - c[1] ** 2 - c[2] ** 2) / den ** 2
    return wc, rho2


def G_seg(a, b, s, wc, rho2):
    """G on the segment point w = a + s (b - a); a, b: acb exact; s: arb ball."""
    d = b - a
    n = -I * d
    w = a + s * d
    rseg = (a * n.conjugate()).real
    w3 = w ** 3
    t1 = (rseg - (n.conjugate() * wc).real) * abs2(w3 - 1)
    D = abs2(w - wc) + rho2
    t2 = D * (n * w ** 2 * (w3.conjugate() - 1)).real
    return t1 - t2


def seg_positive(a, b, wc, rho2, n0=32, maxdepth=14):
    """True if G > 0 on the whole segment for all parameters in the balls (rigorous)."""
    stack = [(arb(j) / n0, arb(j + 1) / n0, 0) for j in range(n0)]
    evals = 0
    while stack:
        lo, hi, dep = stack.pop()
        s = (lo + hi) / 2 + (hi - lo) / 2 * arb(0, 1)
        g = G_seg(a, b, s, wc, rho2)
        evals += 1
        if g > 0:
            continue
        if dep >= maxdepth:
            return False, evals
        mid = (lo + hi) / 2
        stack.append((lo, mid, dep + 1)); stack.append((mid, hi, dep + 1))
    return True, evals


def topo_ok(verts):
    """Lemma C1 (a), (b) for the truncated polygon, by exact sign tests (verts: list of python complex = exact)."""
    V = [acb(v.real, v.imag) for v in verts]
    P, Pp, Q = V[0], V[-1], V[1:-1]
    # endpoints strictly outside the closed unit disc, interior vertices strictly inside
    if not (abs2(P) > 1 and abs2(Pp) > 1):
        return False
    if not all(abs2(q) < 1 for q in Q):
        return False
    # every vertex sequence step turns counterclockwise by less than 180 degrees: Im(v_{j+1} conj v_j) > 0
    if not all((V[j + 1] * V[j].conjugate()).imag > 0 for j in range(len(V) - 1)):
        return False
    # P in the open sector 300..360: Im P < 0 and Re P > 0 and sqrt3 Re P + Im P > 0  (arg > 300 <=> tan > -sqrt3)
    if not (P.imag < 0 and P.real > 0 and SQ3 * P.real + P.imag > 0):
        return False
    # P' in the open sector 120..180: Im P' > 0, Re P' < 0, sqrt3 Re P' + Im P' < 0
    if not (Pp.imag > 0 and Pp.real < 0 and SQ3 * Pp.real + Pp.imag < 0):
        return False
    # interior vertices: 0 < arg < 120 and not on the ray at 60 deg (Im(q e^{-i pi/3}) != 0)
    for q in Q:
        if not (q.imag > 0 and SQ3 * q.real + q.imag > 0):
            return False
        if not ((q.imag - SQ3 * q.real) > 0 or (q.imag - SQ3 * q.real) < 0):
            return False
    # truncation points: the first and last segments cross C0 exactly once (endpoints outside, other end inside the
    # convex disc), so the truncated endpoints lie on C0 close to P, P'; their sectors are certified by checking the
    # sector conditions on the part of the segment outside the disc: it suffices that the inner vertex lies in the
    # same half-planes or the chord P->Q1 stays in the sector near P.  We check the sector conditions at the truncation
    # points directly below (arb enclosure of the intersection with |w| = 1).
    for (u, v), lo_test in (((P, V[1]), 'P'), ((Pp, V[-2]), 'Pp')):
        # solve |u + s (v - u)| = 1 for s in (0, 1): quadratic A s^2 + B s + C = 0, C = |u|^2 - 1 > 0
        d = v - u
        A = abs2(d); B = 2 * (u * d.conjugate()).real; C = abs2(u) - 1
        disc = B * B - 4 * A * C
        if not disc > 0:
            return False
        s = (-B - disc.sqrt()) / (2 * A)
        x = u + s * d
        if lo_test == 'P':
            if not (x.imag < 0 and x.real > 0 and SQ3 * x.real + x.imag > 0):
                return False
        else:
            if not (x.imag > 0 and x.real < 0 and SQ3 * x.real + x.imag < 0):
                return False
    return True


def poly_certified(verts, wc, rho2, maxdepth=14):
    if not topo_ok(verts):
        return False, 0, 'topology'
    V = [acb(v.real, v.imag) for v in verts]
    tot = 0
    for j in range(len(V) - 1):
        ok, ev = seg_positive(V[j], V[j + 1], wc, rho2, maxdepth=maxdepth)
        tot += ev
        if not ok:
            return False, tot, f'segment {j}'
    return True, tot, 'ok'


def G_seg_aff(a, b, s, X, Y, Z):
    """G on w = a + s (b - a) written affinely in the parameters X + iY = wc, Z = R2 = |wc|^2 + rho^2:
    G = r M - |w|^2 H - (X Re q + Y Im q) - Z H,  M = |w^3 - 1|^2, H = Re(n w^2 (conj(w)^3 - 1)), q = n M - 2 w H.
    Each parameter occurs once, so the ball evaluation is exact in (X, Y, Z) up to rounding."""
    d = b - a
    n = -I * d
    w = a + s * d
    rseg = (a * n.conjugate()).real
    w3 = w ** 3
    M = abs2(w3 - 1)
    H = (n * w ** 2 * (w3.conjugate() - 1)).real
    q = n * M - 2 * w * H
    return rseg * M - abs2(w) * H - (X * q.real + Y * q.imag) - Z * H


def seg_positive_aff(a, b, X, Y, Z, n0=32, maxdepth=14):
    stack = [(arb(j) / n0, arb(j + 1) / n0, 0) for j in range(n0)]
    evals = 0
    while stack:
        lo, hi, dep = stack.pop()
        s = (lo + hi) / 2 + (hi - lo) / 2 * arb(0, 1)
        g = G_seg_aff(a, b, s, X, Y, Z)
        evals += 1
        if g > 0:
            continue
        if dep >= maxdepth:
            return False, evals
        mid = (lo + hi) / 2
        stack.append((lo, mid, dep + 1)); stack.append((mid, hi, dep + 1))
    return True, evals


def poly_certified_aff(verts, X, Y, Z, maxdepth=14):
    """Lemma C1 for all parameters with Re wc in X, Im wc in Y, |wc|^2 + rho^2 in Z (arb balls)."""
    if not topo_ok(verts):
        return False, 0, 'topology'
    V = [acb(v.real, v.imag) for v in verts]
    tot = 0
    for j in range(len(V) - 1):
        ok, ev = seg_positive_aff(V[j], V[j + 1], X, Y, Z, maxdepth=maxdepth)
        tot += ev
        if not ok:
            return False, tot, f'segment {j}'
    return True, tot, 'ok'


def in_Ch_certified(wc, rho2):
    """True if the whole enclosure lies in Ch (0 < arg wc < 60 deg, |wc|^2 + rho^2 > 1)."""
    return bool(wc.imag > 0 and SQ3 * wc.real - wc.imag > 0 and abs2(wc) + rho2 > 1)

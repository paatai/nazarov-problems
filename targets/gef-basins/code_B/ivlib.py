"""Ball-arithmetic helpers (python-flint arb/acb) for computer-assisted checks on U_f = log|f| - |z|^2/2,
where f = g + h, g = q(z) exp(P(z)) with explicit polynomials q, P, and h is an arbitrary holomorphic function
with |h| <= eps0, |h'| <= eps1, |h''| <= eps2 on the region where the checks are made.

Every predicate is evaluated on a box (acb rectangle); a predicate returning True certifies the inequality for
ALL points of the box and ALL admissible h.  Comparisons of arb balls in python-flint are True only if they hold
for every point of the balls (verified in selftest())."""
from flint import arb, acb, ctx

ctx.prec = 96


def rbox(x0, x1):
    """arb ball containing the real interval [x0, x1] (x0 <= x1 floats)."""
    a = arb(x0)
    b = arb(x1)
    return a + (b - a) * arb(0.5, 0.5)


def cbox(x0, x1, y0, y1):
    return acb(rbox(x0, x1), rbox(y0, y1))


def poly3(coeffs, z):
    """p(z), p'(z), p''(z) by Horner; coeffs low -> high."""
    p = acb(0)
    d1 = acb(0)
    d2 = acb(0)
    for c in reversed(coeffs):
        d2 = d2 * z + 2 * d1
        d1 = d1 * z + p
        p = p * z + c
    return p, d1, d2


class Model:
    def __init__(self, qc, pc, eps0, eps1, eps2, rmax):
        """rmax: radius of the disk on which |h|<=eps0, |h'|<=eps1, |h''|<=eps2 are known; f012 refuses
        (raises) any box not contained in the open disk |z| < rmax."""
        self.qc = [acb(c) for c in qc]
        self.pc = [acb(c) for c in pc]
        self.E0 = acb(arb(0, eps0), arb(0, eps0))
        self.E1 = acb(arb(0, eps1), arb(0, eps1))
        self.E2 = acb(arb(0, eps2), arb(0, eps2))
        self.rmax = arb(rmax)

    def g012(self, z):
        q, q1, q2 = poly3(self.qc, z)
        P, P1, P2 = poly3(self.pc, z)
        E = P.exp()
        g = q * E
        g1 = (q1 + q * P1) * E
        g2 = (q2 + 2 * q1 * P1 + q * P2 + q * P1 * P1) * E
        return g, g1, g2

    def f012(self, z):
        if not (abs(z) < self.rmax):
            raise ValueError("box outside the disk where the perturbation bounds hold")
        g, g1, g2 = self.g012(z)
        return g + self.E0, g1 + self.E1, g2 + self.E2

    def grad(self, z):
        """(U_x, U_y) enclosures; grad U = conj(f'/f) - z."""
        f, f1, f2 = self.f012(z)
        L = f1 / f
        return L.real - z.real, -L.imag - z.imag

    def w(self, z):
        """w = (f'/f)' ; Hess U = [[Re w - 1, -Im w], [-Im w, -Re w - 1]]."""
        f, f1, f2 = self.f012(z)
        L = f1 / f
        return f2 / f - L * L


def pos(x):
    return bool(x > 0)


def neg(x):
    return bool(x < 0)


def check_box_adaptive(pred, x0, x1, y0, y1, maxdepth=14, depth=0, stats=None):
    """Certify pred on the closed box [x0,x1]x[y0,y1] by bisection. Returns True/False; stats counts boxes."""
    if stats is not None:
        stats['n'] = stats.get('n', 0) + 1
    if pred(cbox(x0, x1, y0, y1)):
        return True
    if depth >= maxdepth:
        if stats is not None:
            stats.setdefault('fail', []).append((x0, x1, y0, y1))
        return False
    if (x1 - x0) >= (y1 - y0):
        xm = 0.5 * (x0 + x1)
        return (check_box_adaptive(pred, x0, xm, y0, y1, maxdepth, depth + 1, stats) and
                check_box_adaptive(pred, xm, x1, y0, y1, maxdepth, depth + 1, stats))
    ym = 0.5 * (y0 + y1)
    return (check_box_adaptive(pred, x0, x1, y0, ym, maxdepth, depth + 1, stats) and
            check_box_adaptive(pred, x0, x1, ym, y1, maxdepth, depth + 1, stats))


PAD = 1e-12


def check_segment(pred, p0, p1, maxdepth=22, stats=None):
    """Certify pred(box) on boxes covering the straight segment [p0, p1] (complex floats).
    The covering uses bounding boxes of sub-segments padded by PAD (covers rounding of the split points)."""
    stack = [(0.0, 1.0, 0)]
    ok = True
    while stack:
        t0, t1, d = stack.pop()
        a = p0 + t0 * (p1 - p0)
        b = p0 + t1 * (p1 - p0)
        if stats is not None:
            stats['n'] = stats.get('n', 0) + 1
        B = cbox(min(a.real, b.real) - PAD, max(a.real, b.real) + PAD,
                 min(a.imag, b.imag) - PAD, max(a.imag, b.imag) + PAD)
        if pred(B):
            continue
        if d >= maxdepth:
            if stats is not None:
                stats.setdefault('fail', []).append((a, b))
            ok = False
            continue
        tm = 0.5 * (t0 + t1)
        stack.append((t0, tm, d + 1))
        stack.append((tm, t1, d + 1))
    return ok


def check_arc(pred, c0, r, phi0, phi1, maxdepth=20, stats=None):
    """Certify pred(zball, ephi) on enclosures of the arc c0 + r e^{i phi}, phi in [phi0, phi1];
    ephi is an enclosure of e^{i phi} on the sub-arc."""
    stack = [(phi0, phi1, 0)]
    ok = True
    c0a = acb(c0)
    ra = arb(r)
    while stack:
        a, b, d = stack.pop()
        if stats is not None:
            stats['n'] = stats.get('n', 0) + 1
        ph = rbox(a, b)
        e = acb(ph.cos(), ph.sin())
        z = c0a + ra * e
        if pred(z, e):
            continue
        if d >= maxdepth:
            if stats is not None:
                stats.setdefault('fail', []).append((a, b))
            ok = False
            continue
        m = 0.5 * (a + b)
        stack.append((a, m, d + 1))
        stack.append((m, b, d + 1))
    return ok


def selftest():
    x = arb(0, 1)
    assert not (x > 0) and not (x < 0)
    assert arb(1, 0.5) > 0 and not (arb(1, 2) > 0)
    assert cbox(0.0, 1.0, 0.0, 1.0).real.contains(arb(0)) and cbox(0.0, 1.0, 0.0, 1.0).real.contains(arb(1))
    p, d1, d2 = poly3([acb(1), acb(2), acb(3)], acb(2))
    assert abs(float((p - 17).real.mid())) < 1e-20 and abs(float((d1 - 14).real.mid())) < 1e-20 and abs(float((d2 - 6).real.mid())) < 1e-20
    return True


if __name__ == "__main__":
    print("selftest", selftest())

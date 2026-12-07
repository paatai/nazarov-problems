"""Rigorous verification (Arb ball arithmetic via python-flint) for the tiling models of Section 6 of the paper:
square tiling (cross-check of the analytic proof), hexagonal tiling (cross-check of the analytic proof) and
triangular tiling (Proposition 6.8, the computer-assisted part of Theorem 1.6(c)).  Single-threaded.

Model: L = c (Z + tau Z); zeros p_j (sum p_j = 0, one or two per cell), covol(L) = pi * #zeros per cell.
f = prod_j sigma_L(z - p_j) is entire; U = log|f| - |z|^2/2 is L-periodic because the quasi-period map of
Z + tau Z is eta(omega) = (pi / covol) conj(omega) for tau = i and tau = e^{i pi/3} (Lemma 6.7 of the paper; a
numerical sanity check is printed below).  For tau = i, e^{i pi/3} with one zero per cell, U differs from the
theta-function potential of Section 6.4 by a constant.  G = f'/f - conj z = sum_j zeta_L(z - p_j) - conj z, and
w = (f'/f)' = -sum_j wp_L(z - p_j); critical points of U are the zeros of G; maximum iff |w| < 1, saddle iff |w| > 1.

Certificate over the closed fundamental triangle T enlarged by DELTA in every direction (T_delta):
  * boxes are closed rectangles with binary64 endpoints, enclosed rigorously by arb unions;
  * zero disc |z - p| <= r at the zero vertex p: |G| >= 1/r - M1 - M2 - (|p| + r) > 0, where
    M1 = sup_{|u| = r1} |zeta_L(u) - 1/u| (maximum principle, r1 >= r) and M2 = sup of the other zeta terms;
  * uniqueness boxes at the maximum and saddle vertices: sup |w - w(v)| < ||w(v)| - 1| from direct enclosures of w
    on sub-boxes, hence G is injective there (real derivative h -> w h - conj h stays invertible on averages);
  * every other box meeting T_delta: 0 not in G(box), or |G(centre)| > (sup_box |w| + 1) * halfdiag.
usage: cert_tilings.py [square|hex|tri|all]"""
import math
import sys
from flint import arb, acb, ctx

ctx.prec = 96
PI = arb.pi()
S3 = arb(3).sqrt()
I = acb(0, 1)
DELTA = 1e-6


def iv(a, b):
    return arb(a).union(arb(b))


def rect(x0, x1, y0, y1):
    return acb(iv(x0, x1), iv(y0, y1))


def certain_nonzero(g):
    return not (g.real.contains(0) and g.imag.contains(0))


def fdown(a):
    return math.nextafter(float(a.lower()), -math.inf)


def fup(a):
    return math.nextafter(float(a.upper()), math.inf)


class Model:
    def __init__(self, name):
        self.name = name
        if name == "square":
            self.tau = I
            self.c = PI.sqrt()
            self.P = [acb(0)]
            self.zero = acb(0)
            self.sad = self.c / 2
            self.mx = self.c * (1 + I) / 2
            self.rho = 0.12
        elif name == "hex":
            self.tau = acb(arb(0.5), S3 / 2)
            self.c = (2 * PI / S3).sqrt()
            self.P = [acb(0)]
            self.zero = acb(0)
            self.sad = self.c / 2
            self.mx = self.c * (1 + self.tau) / 3
            self.rho = 0.10
        elif name == "tri":
            self.tau = acb(arb(0.5), S3 / 2)
            self.c = (4 * PI / S3).sqrt()
            p2 = self.c * (1 + self.tau) / 6
            self.P = [-p2, p2]
            self.zero = p2
            self.sad = acb(0)
            self.mx = self.c * acb(arb(-0.25), S3 / 4)
            self.rho = 0.10
        else:
            raise ValueError(name)
        self.zero, self.sad, self.mx = acb(self.zero), acb(self.sad), acb(self.mx)
        self.V = [self.zero, self.sad, self.mx]

    def zetaL(self, u):
        return (u / self.c).elliptic_zeta(self.tau) / self.c

    def wpL(self, u):
        return (u / self.c).elliptic_p(self.tau) / (self.c * self.c)

    def G(self, z):
        return sum((self.zetaL(z - p) for p in self.P), acb(0)) - z.conjugate()

    def w(self, z):
        return -sum((self.wpL(z - p) for p in self.P), acb(0))


def check_quasiperiods():
    z = acb("0.31", "0.17")
    for tau in (I, acb(arb(0.5), S3 / 2)):
        covol = tau.imag
        for om in (acb(1), tau):
            eta = (z + om).elliptic_zeta(tau) - z.elliptic_zeta(tau)
            target = (PI / covol) * om.conjugate()
            assert (eta - target).abs_upper() < arb(1e-20), (tau, om, eta, target)
    print("quasi-periods: eta(omega) = (pi/covol) conj(omega) for tau = i, e^{i pi/3}  [ok]")


def halfplanes(V):
    """Outward unit normals n_k and offsets b_k with T = {Re(conj(n_k) z) <= b_k}."""
    out = []
    for a, b, cc in ((0, 1, 2), (1, 2, 0), (2, 0, 1)):
        Va, Vb, Vc = V[a], V[b], V[cc]
        n = I * (Vb - Va)
        if (n.conjugate() * (Vc - Va)).real > 0:
            n = -n
        n = n / abs(n)
        out.append((n, (n.conjugate() * Va).real))
    return out


def certify(m, verbose=True):
    print("== model %s" % m.name)
    for name, v in (("saddle", m.sad), ("max", m.mx)):
        g = m.G(v)
        assert g.real.contains(0) and g.imag.contains(0), (name, g)
        wv = m.w(v)
        print("  %s vertex %s: G = %s, w = %s, |w| = %s" % (name, v.str(8), g.str(3), wv.str(8), abs(wv).str(8)))
    # (1) zero disc
    p = m.zero
    others = m.P[:-1]
    r, r1, N = 0.1, 0.3, 256
    M1 = arb(0)
    for k in range(N):
        th = iv(2 * math.pi * k / N, 2 * math.pi * (k + 1) / N)
        u = r1 * acb(th.cos(), th.sin())
        M1 = max(M1, (m.zetaL(u) - 1 / u).abs_upper(), key=lambda t: float(t.upper()))
    # r1 is an exact binary64 radius; the arcs enclose the circle |u| = r1 because cos, sin are evaluated on intervals
    disc_box = rect(fdown(p.real - r), fup(p.real + r), fdown(p.imag - r), fup(p.imag + r))
    M2 = sum((m.zetaL(disc_box - q).abs_upper() for q in others), arb(0))
    rest = M1 + M2 + abs(p).upper() + r
    ok0 = bool(1 / arb(r) > rest)
    print("  zero disc |z - p| <= %.2f: 1/r = %.3f > M1 + M2 + |p| + r = %s  -> %s"
          % (r, 1 / r, arb(rest.upper()).str(5, radius=False), "no critical point" if ok0 else "FAILED"))
    if not ok0:
        return False
    # (2) uniqueness boxes
    UB = []
    for name, v in (("max", m.mx), ("saddle", m.sad)):
        cx, cy = float(v.real.mid()), float(v.imag.mid())
        B = (cx - m.rho, cx + m.rho, cy - m.rho, cy + m.rho)
        assert rect(*B).real.contains(v.real) and rect(*B).imag.contains(v.imag)
        assert iv(B[0], B[1]).lower() < v.real.lower() and v.real.upper() < iv(B[0], B[1]).upper()
        wv = m.w(v)
        if wv.abs_lower() > 1:
            gap = wv.abs_lower() - 1
        elif wv.abs_upper() < 1:
            gap = 1 - wv.abs_upper()
        else:
            print("  FAILED: |w| = 1 undecided at", name)
            return False
        n = 24
        xs = [B[0] + (B[1] - B[0]) * i / n for i in range(n + 1)]
        ys = [B[2] + (B[3] - B[2]) * j / n for j in range(n + 1)]
        xs[0], xs[-1], ys[0], ys[-1] = B[0], B[1], B[2], B[3]
        worst = arb(0)
        for i in range(n):
            for j in range(n):
                d = (m.w(rect(xs[i], xs[i + 1], ys[j], ys[j + 1])) - wv).abs_upper()
                worst = max(worst, d, key=lambda t: float(t.upper()))
        ok = bool(worst < gap)
        print("  uniqueness box (%s, half-width %.2f): sup|w - w(v)| <= %s < gap %s -> %s"
              % (name, m.rho, arb(worst.upper()).str(5, radius=False), gap.str(5, radius=False),
                 "unique and nondegenerate" if ok else "FAILED"))
        if not ok:
            return False
        UB.append(B)
    # (3) adaptive cover of T_delta
    HP = halfplanes(m.V)
    xs_ = [v.real for v in m.V]
    ys_ = [v.imag for v in m.V]
    X0 = min(fdown(a) for a in xs_) - 2 * DELTA
    X1 = max(fup(a) for a in xs_) + 2 * DELTA
    Y0 = min(fdown(a) for a in ys_) - 2 * DELTA
    Y1 = max(fup(a) for a in ys_) + 2 * DELTA

    def outside(x0, x1, y0, y1):
        cs = [acb(x0, y0), acb(x1, y0), acb(x0, y1), acb(x1, y1)]
        for n_, b_ in HP:
            if all(bool((n_.conjugate() * cz).real > b_ + DELTA) for cz in cs):
                return True
        return False

    def in_disc(x0, x1, y0, y1):
        cs = [acb(x0, y0), acb(x1, y0), acb(x0, y1), acb(x1, y1)]
        return all(bool(abs(cz - p) < r) for cz in cs)

    def may_contain_zero(x0, x1, y0, y1):
        R = rect(x0, x1, y0, y1)
        return any(R.real.overlaps(q.real) and R.imag.overlaps(q.imag) for q in m.P)

    stack = [(X0, X1, Y0, Y1, 0)]
    nG = nC = nskip = 0
    maxdep = 0
    while stack:
        x0, x1, y0, y1, dep = stack.pop()
        if outside(x0, x1, y0, y1):
            nskip += 1
            continue
        if any(B[0] <= x0 and x1 <= B[1] and B[2] <= y0 and y1 <= B[3] for B in UB):
            continue
        if in_disc(x0, x1, y0, y1):
            continue
        if not may_contain_zero(x0, x1, y0, y1):
            R = rect(x0, x1, y0, y1)
            if certain_nonzero(m.G(R)):
                nG += 1
                continue
            cz = acb((arb(x0) + arb(x1)) / 2, (arb(y0) + arb(y1)) / 2)
            hd = ((arb(x1) - arb(x0)) ** 2 + (arb(y1) - arb(y0)) ** 2).sqrt() / 2
            Wb = m.w(R).abs_upper()
            if bool(m.G(cz).abs_lower() > (Wb + 1) * hd):
                nC += 1
                continue
        if dep > 30:
            print("  FAILED at box", (x0, x1, y0, y1))
            return False
        xm = (x0 + x1) / 2
        ym = (y0 + y1) / 2
        maxdep = max(maxdep, dep + 1)
        stack += [(x0, xm, y0, ym, dep + 1), (xm, x1, y0, ym, dep + 1),
                  (x0, xm, ym, y1, dep + 1), (xm, x1, ym, y1, dep + 1)]
    print("  cover of T_delta (delta = %g) certified: %d boxes by enclosure, %d by mean value, %d outside, depth %d"
          % (DELTA, nG, nC, nskip, maxdep))
    print("  CERTIFIED (%s): in T_delta the only critical points are the saddle and the maximum vertex." % m.name)
    return True


if __name__ == "__main__":
    check_quasiperiods()
    which = sys.argv[1] if len(sys.argv) > 1 else "all"
    names = ["square", "hex", "tri"] if which == "all" else [which]
    res = {nm: certify(Model(nm)) for nm in names}
    print("SUMMARY:", res)

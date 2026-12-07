"""Ball-arithmetic certificate (python-flint): the periodic potential U = log|theta_1(sqrt(pi) z, q=e^{-pi})| - y^2 of
the square lattice sqrt(pi)(Z+iZ) has, in the closed fundamental triangle T = {0 <= y <= x <= sqrt(pi)/2}, no critical
points other than E = sqrt(pi)/2 (edge midpoint) and C = sqrt(pi)(1+i)/2 (cell centre).
U = log|f| - |z|^2/2 with f = theta_1(v) e^{z^2/2}, v = sqrt(pi) z; G = f'/f - conj(z) = sqrt(pi) theta_1'/theta_1(v) + 2iy;
w = (f'/f)' = pi (theta_1'' theta_1 - theta_1'^2)/theta_1^2 + 1.
- Boxes near 0: H = z G = theta_1'(v) / (theta_1(v)/v) + 2iyz, with H(0) = 1; certify 0 not in H(box).
- Boxes B_C, B_E (convex): |w - w0| < ||w0| - 1| on the box implies G injective there (real-linear derivative
  h -> w h - conj(h) stays invertible), so C resp. E is the only critical point in it.
- Other boxes meeting T: certify 0 not in G(box); subdivide on failure.
Theta series truncated at N terms with a rigorous tail bound for |Im v| <= pi/2 + 0.5."""
import sys
from flint import arb, acb, ctx

ctx.prec = 64
PI = arb.pi(); SP = PI.sqrt(); Q = (-PI).exp()
NT = 8
YMAX = PI / 2 + arb(0.5)


def tail(k):
    n = NT
    t = arb(2 * n + 1) ** k * (-PI * arb(n + 0.5) ** 2 + arb(2 * n + 1) * YMAX).exp()
    return 4 * t


TAIL = [tail(k) for k in range(4)]


def ball(c, r):
    return acb(c) + acb(arb(0, r), arb(0, r))


def thetas(v, sinc_form=False):
    t0 = acb(0); t1 = acb(0); t2 = acb(0); t3 = acb(0)
    for n in range(NT):
        k = 2 * n + 1
        c = 2 * (-1) ** n * Q ** (arb(n + 0.5) ** 2)
        s = (k * v).sin(); co = (k * v).cos()
        t0 += c * (k * (k * v).sinc() if sinc_form else s)
        t1 += c * k * co
        t2 += -c * k * k * s
        t3 += -c * k ** 3 * co
    e = [acb(arb(0, TAIL[j].upper()), arb(0, TAIL[j].upper())) for j in range(4)]
    if sinc_form:
        e[0] = acb(arb(0, TAIL[1].upper()), arb(0, TAIL[1].upper()))
    return t0 + e[0], t1 + e[1], t2 + e[2], t3 + e[3]


def box(x0, x1, y0, y1):
    return acb(arb((x0 + x1) / 2, (x1 - x0) / 2), arb((y0 + y1) / 2, (y1 - y0) / 2))


def nonzero(g):
    return not (g.real.contains(0) and g.imag.contains(0))


def G_box(z):
    v = SP * z
    t0, t1, _, _ = thetas(v)
    return SP * t1 / t0 + acb(0, 2) * acb(z.imag)


def H_box(z):
    v = SP * z
    t0s, t1, _, _ = thetas(v, sinc_form=True)
    return t1 / t0s + acb(0, 2) * acb(z.imag) * z


def w_box(z):
    v = SP * z
    t0, t1, t2, _ = thetas(v)
    L1 = t1 / t0
    return PI * (t2 / t0 - L1 * L1) + 1


def dw_box(z):
    """w' = pi^{3/2} (theta''' / theta - 3 theta'' theta' / theta^2 + 2 (theta'/theta)^3)."""
    v = SP * z
    t0, t1, t2, t3 = thetas(v)
    L1 = t1 / t0
    return PI * SP * (t3 / t0 - 3 * (t2 / t0) * L1 + 2 * L1 ** 3)


def G_nonzero_centred(x0, x1, y0, y1):
    """|G(z) - G(zb)| <= (sup_b |w| + 1) |z - zb| (real-linear derivative h -> w h - conj(h))."""
    zb = acb((x0 + x1) / 2, (y0 + y1) / 2)
    rad = arb(((x1 - x0) ** 2 + (y1 - y0) ** 2) ** 0.5 / 2) * arb(1 + 2.0 ** -40)
    W = w_box(box(x0, x1, y0, y1)).abs_upper()
    return bool(G_box(zb).abs_lower() > (W + 1) * rad)


def main():
    s = float(SP.mid()) / 2
    rho = float(sys.argv[1]) if len(sys.argv) > 1 else 0.12
    r0 = float(sys.argv[2]) if len(sys.argv) > 2 else 0.25
    BC = (s - rho, s + rho, s - rho, s + rho)
    BE = (s - rho, s + rho, -rho, rho)
    # (1) nondegeneracy + uniqueness boxes, subdivided for sharper enclosures
    for name, B, z0 in [("C", BC, acb(SP / 2, SP / 2)), ("E", BE, acb(SP / 2))]:
        w0 = w_box(z0)
        if w0.abs_lower() > 1:
            gap = w0.abs_lower() - 1
        elif w0.abs_upper() < 1:
            gap = 1 - w0.abs_upper()
        else:
            gap = arb(0)
        worst = arb(0)
        m = 16
        for i in range(m):
            for j in range(m):
                x0 = B[0] + (B[1] - B[0]) * i / m; x1 = B[0] + (B[1] - B[0]) * (i + 1) / m
                y0 = B[2] + (B[3] - B[2]) * j / m; y1 = B[2] + (B[3] - B[2]) * (j + 1) / m
                zb = acb((x0 + x1) / 2, (y0 + y1) / 2)
                rad = arb(((x1 - x0) ** 2 + (y1 - y0) ** 2) ** 0.5 / 2) * arb(1 + 2.0 ** -40)
                d = (w_box(zb) - w0).abs_upper() + dw_box(box(x0, x1, y0, y1)).abs_upper() * rad
                worst = max(worst, d, key=lambda a: float(a.upper()))
        ok = bool(worst < gap)
        print("box %s: w0 = %s, gap ||w0|-1| >= %s, max|w - w0| <= %s -> %s"
              % (name, w0.str(6, radius=False), gap.str(5, radius=False), arb(worst.upper()).str(5, radius=False),
                 "unique, nondegenerate" if ok else "FAILED"), flush=True)
        if not ok:
            return
    # (2) adaptive cover of T minus the two boxes
    stack = [(0.0, s, 0.0, s, 0)]
    nG = nH = 0; maxdepth = 0
    while stack:
        x0, x1, y0, y1, dep = stack.pop()
        if y0 > x1:
            continue
        if all(BB[0] <= x0 and x1 <= BB[1] and BB[2] <= y0 and y1 <= BB[3] for BB in [BC]) or \
                all(BB[0] <= x0 and x1 <= BB[1] and BB[2] <= y0 and y1 <= BB[3] for BB in [BE]):
            continue
        z = box(x0, x1, y0, y1)
        if x1 <= r0 and y1 <= r0:
            if nonzero(H_box(z)):
                nH += 1; continue
        elif x0 > 0 or y0 > 0:
            if nonzero(G_box(z)) or G_nonzero_centred(x0, x1, y0, y1):
                nG += 1; continue
        if dep > 22:
            print("FAILED at box", (x0, x1, y0, y1)); return
        xm = (x0 + x1) / 2; ym = (y0 + y1) / 2; maxdepth = max(maxdepth, dep + 1)
        stack += [(x0, xm, y0, ym, dep + 1), (xm, x1, y0, ym, dep + 1), (x0, xm, ym, y1, dep + 1),
                  (xm, x1, ym, y1, dep + 1)]
    print("cover of T certified: %d G-boxes, %d H-boxes near 0, max depth %d" % (nG, nH, maxdepth))
    print("CERTIFIED: in T the only critical points of U are E (saddle) and C (maximum).")


if __name__ == "__main__":
    main()

"""Ball-arithmetic certificate for the honeycomb potential (same method as cert_square.py).
Lattice Lambda = w1 (Z + tau Z), tau = e^{i pi/3}, covolume pi; a = pi/w1, a^2 = pi Im(tau);
U = log|theta_1(a z | tau)| - (Im a z)^2 / (pi Im tau) = log|f| - |z|^2/2, f = theta_1(a z) e^{z^2/2}.
G = a theta_1'/theta_1(a z) + 2iy, w = a^2 (theta_1''/theta_1 - (theta_1'/theta_1)^2) + 1.
p6m fundamental triangle T = conv{0, E = w1/2, C = w1 (1/2 + i/(2 sqrt 3))} = {0 <= x <= w1/2, 0 <= y <= x/sqrt 3}:
claim: the only critical points of U in T are E (edge midpoint, saddle) and C (triangle centre, maximum)."""
import sys
from flint import arb, acb, ctx

ctx.prec = 64
PI = arb.pi(); S3 = arb(3).sqrt()
W1 = (2 * PI / S3).sqrt(); A = PI / W1
TAU = acb(arb(0.5), S3 / 2)
NT = 8
YMAX = PI / (2 * S3) + arb(0.5)
CN = [2 * (-1) ** n * (acb(0, 1) * PI * TAU * arb(n + 0.5) ** 2).exp() for n in range(NT)]


def tail(k):
    n = NT
    return 4 * arb(2 * n + 1) ** k * (-PI * S3 / 2 * arb(n + 0.5) ** 2 + arb(2 * n + 1) * A * YMAX).exp()


TAIL = [tail(k) for k in range(4)]


def thetas(v, sinc_form=False):
    t0 = acb(0); t1 = acb(0); t2 = acb(0); t3 = acb(0)
    for n in range(NT):
        k = 2 * n + 1; c = CN[n]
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
    t0, t1, _, _ = thetas(A * z)
    return A * t1 / t0 + acb(0, 2) * acb(z.imag)


def H_box(z):
    t0s, t1, _, _ = thetas(A * z, sinc_form=True)
    return t1 / t0s + acb(0, 2) * acb(z.imag) * z


def w_box(z):
    t0, t1, t2, _ = thetas(A * z)
    L1 = t1 / t0
    return A * A * (t2 / t0 - L1 * L1) + 1


def dw_box(z):
    t0, t1, t2, t3 = thetas(A * z)
    L1 = t1 / t0
    return A ** 3 * (t3 / t0 - 3 * (t2 / t0) * L1 + 2 * L1 ** 3)


def halfdiag(x0, x1, y0, y1):
    return arb(((x1 - x0) ** 2 + (y1 - y0) ** 2) ** 0.5 / 2) * arb(1 + 2.0 ** -40)


def G_nonzero_centred(x0, x1, y0, y1):
    zb = acb((x0 + x1) / 2, (y0 + y1) / 2)
    W = w_box(box(x0, x1, y0, y1)).abs_upper()
    return bool(G_box(zb).abs_lower() > (W + 1) * halfdiag(x0, x1, y0, y1))


def main():
    rho = float(sys.argv[1]) if len(sys.argv) > 1 else 0.1
    r0 = float(sys.argv[2]) if len(sys.argv) > 2 else 0.25
    e = float(W1.mid()) / 2; cy = float((W1 / (2 * S3)).mid()); s3 = float(S3.mid())
    zC = acb(W1 / 2, W1 / (2 * S3)); zE = acb(W1 / 2)
    print("check: G(E) = %s, G(C) = %s" % (G_box(zE).str(5), G_box(zC).str(5)))
    BC = (e - rho, e + rho, cy - rho, cy + rho)
    BE = (e - rho, e + rho, -rho, rho)
    for name, B, z0 in [("C", BC, zC), ("E", BE, zE)]:
        w0 = w_box(z0)
        if w0.abs_lower() > 1:
            gap = w0.abs_lower() - 1
        elif w0.abs_upper() < 1:
            gap = 1 - w0.abs_upper()
        else:
            gap = arb(0)
        worst = arb(0); m = 16
        for i in range(m):
            for j in range(m):
                x0 = B[0] + (B[1] - B[0]) * i / m; x1 = B[0] + (B[1] - B[0]) * (i + 1) / m
                y0 = B[2] + (B[3] - B[2]) * j / m; y1 = B[2] + (B[3] - B[2]) * (j + 1) / m
                zb = acb((x0 + x1) / 2, (y0 + y1) / 2)
                d = (w_box(zb) - w0).abs_upper() + dw_box(box(x0, x1, y0, y1)).abs_upper() * halfdiag(x0, x1, y0, y1)
                worst = max(worst, d, key=lambda t: float(t.upper()))
        ok = bool(worst < gap)
        print("box %s: w0 = %s, gap >= %s, max|w - w0| <= %s -> %s" % (
            name, w0.str(6, radius=False), gap.str(5, radius=False), arb(worst.upper()).str(5, radius=False),
            "unique, nondegenerate" if ok else "FAILED"), flush=True)
        if not ok:
            return
    stack = [(0.0, e, 0.0, cy, 0)]
    nG = nH = 0; maxdepth = 0
    while stack:
        x0, x1, y0, y1, dep = stack.pop()
        if y0 > x1 / s3 + 1e-12:
            continue
        if any(BB[0] <= x0 and x1 <= BB[1] and BB[2] <= y0 and y1 <= BB[3] for BB in (BC, BE)):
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

"""Ball-arithmetic certificate for the triangular tiling: zeros on the honeycomb vertex set (two per cell).
Bravais lattice L = w (Z + tau Z), tau = e^{i pi/3}, covolume w^2 Im(tau) = 2 pi; a = pi/w (a^2 = pi Im(tau)/2);
zeros p_{1,2} = -/+ w (1 + tau)/6 + L (sum zero, so U is L-periodic);
U = sum_j log|theta_1(a (z - p_j) | tau)| - 2 (a y)^2 / (pi Im tau) = log|f| - |z|^2/2, f = prod theta_1(a(z-p_j)) e^{z^2/2}.
G = a sum_j theta_1'/theta_1(a (z - p_j)) + 2iy; w = a^2 sum_j (theta_1''/theta_1 - (theta_1'/theta_1)^2) + 1.
Edge midpoint M = 0 (2-fold centre), zero Z = p_2 (3-fold centre), hexagon centre X = e^{i pi/6} i sqrt(3)|Z| (6-fold).
p6m fundamental triangle T = conv{M, Z, X}; in coordinates zeta = e^{-i pi/6} z it is axis-aligned.
Claim: the only critical points of U in T are M (saddle) and X (maximum).
usage: cert_tri.py RHO R0   (uniqueness-box half-width, radius of the zG region at Z); no arguments: print M, X data."""
import sys
from flint import arb, acb, ctx

ctx.prec = 64
PI = arb.pi(); S3 = arb(3).sqrt()
TAU = acb(arb(0.5), S3 / 2)
W = (4 * PI / S3).sqrt(); A = PI / W
P = [-W * (1 + TAU) / 6, W * (1 + TAU) / 6]
NT = 8
VMAX = arb(4.0)
CN = [2 * (-1) ** n * (acb(0, 1) * PI * TAU * arb(n + 0.5) ** 2).exp() for n in range(NT)]


def tail(k):
    n = NT
    return 4 * arb(2 * n + 1) ** k * (-PI * S3 / 2 * arb(n + 0.5) ** 2 + arb(2 * n + 1) * VMAX).exp()


TAIL = [tail(k) for k in range(4)]


def thetas(v, sinc_form=False):
    if not (abs(v.imag).upper() < VMAX):
        raise ValueError("Im v outside the tail-bound range")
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


def logders(z):
    out = []
    for p in P:
        t0, t1, t2, t3 = thetas(A * (z - p))
        out.append((t1 / t0, t2 / t0, t3 / t0))
    return out


def G_box(z):
    return A * sum(L1 for L1, _, _ in logders(z)) + acb(0, 2) * acb(z.imag)


def H_box(z, j):
    """(z - p_j) G, analytic near p_j: the j-th term uses theta_1(v)/v."""
    p = P[j]; v = A * (z - p)
    t0s, t1, _, _ = thetas(v, sinc_form=True)
    other = P[1 - j]
    u0, u1, _, _ = thetas(A * (z - other))
    return t1 / t0s + (z - p) * (A * u1 / u0 + acb(0, 2) * acb(z.imag))


def w_box(z):
    return A * A * sum(L2 - L1 * L1 for L1, L2, _ in logders(z)) + 1


def dw_box(z):
    return A ** 3 * sum(L3 - 3 * L2 * L1 + 2 * L1 ** 3 for L1, L2, L3 in logders(z))


def halfdiag(x0, x1, y0, y1):
    return arb(((x1 - x0) ** 2 + (y1 - y0) ** 2) ** 0.5 / 2) * arb(1 + 2.0 ** -40)


def G_nonzero_centred(x0, x1, y0, y1):
    zb = acb((x0 + x1) / 2, (y0 + y1) / 2)
    Wb = w_box(box(x0, x1, y0, y1)).abs_upper()
    return bool(G_box(zb).abs_lower() > (Wb + 1) * halfdiag(x0, x1, y0, y1))


ROT = acb(S3 / 2, arb(0.5))


def zbox(x0, x1, y0, y1):
    return ROT * box(x0, x1, y0, y1)


def certify(rho, r0):
    """Coordinates zeta = e^{-i pi/6} z: T = {xi, eta >= 0, xi/lz + eta/lx <= 1}, M = 0, Z = lz, X = i lx."""
    lz = float(abs(P[1]).mid())
    lx = float((S3 * abs(P[1])).mid())
    zM = acb(0); zX = ROT * acb(0, lx)
    print("check: G(M) = %s, G(X) = %s" % (G_box(zM).str(5), G_box(zX).str(5)))
    BM = (-rho, rho, -rho, rho); BX = (-rho, rho, lx - rho, lx + rho)
    for name, B, z0 in [("X (max)", BX, zX), ("M (saddle)", BM, zM)]:
        w0 = w_box(z0)
        gap = w0.abs_lower() - 1 if w0.abs_lower() > 1 else (1 - w0.abs_upper() if w0.abs_upper() < 1 else arb(0))
        worst = arb(0); m = 16
        for i in range(m):
            for j in range(m):
                x0 = B[0] + (B[1] - B[0]) * i / m; x1 = B[0] + (B[1] - B[0]) * (i + 1) / m
                y0 = B[2] + (B[3] - B[2]) * j / m; y1 = B[2] + (B[3] - B[2]) * (j + 1) / m
                zb = ROT * acb((x0 + x1) / 2, (y0 + y1) / 2)
                d = (w_box(zb) - w0).abs_upper() + dw_box(zbox(x0, x1, y0, y1)).abs_upper() * halfdiag(x0, x1, y0, y1)
                worst = max(worst, d, key=lambda t: float(t.upper()))
        ok = bool(worst < gap)
        print("box %s: |w0| = %s, gap >= %s, max|w - w0| <= %s -> %s" % (
            name, w0.abs_upper().str(6, radius=False), gap.str(5, radius=False),
            arb(worst.upper()).str(5, radius=False), "unique, nondegenerate" if ok else "FAILED"), flush=True)
        if not ok:
            return False
    stack = [(0.0, lz, 0.0, lx, 0)]
    nG = nH = 0; maxdepth = 0
    while stack:
        x0, x1, y0, y1, dep = stack.pop()
        if x0 / lz + y0 / lx > 1 + 1e-12:
            continue
        if any(BB[0] <= x0 and x1 <= BB[1] and BB[2] <= y0 and y1 <= BB[3] for BB in (BM, BX)):
            continue
        z = zbox(x0, x1, y0, y1)
        if x0 >= lz - r0 and y1 <= r0:
            if nonzero(H_box(z, 1)):
                nH += 1; continue
        elif x1 < lz - 1e-12 or y0 > 0:
            zb = ROT * acb((x0 + x1) / 2, (y0 + y1) / 2)
            Wb = w_box(z).abs_upper()
            if nonzero(G_box(z)) or bool(G_box(zb).abs_lower() > (Wb + 1) * halfdiag(x0, x1, y0, y1)):
                nG += 1; continue
        if dep > 22:
            print("FAILED at box", (x0, x1, y0, y1)); return False
        xm = (x0 + x1) / 2; ym = (y0 + y1) / 2; maxdepth = max(maxdepth, dep + 1)
        stack += [(x0, xm, y0, ym, dep + 1), (xm, x1, y0, ym, dep + 1), (x0, xm, ym, y1, dep + 1),
                  (xm, x1, ym, y1, dep + 1)]
    print("cover of T certified: %d G-boxes, %d H-boxes near the zero Z, max depth %d" % (nG, nH, maxdepth))
    print("CERTIFIED: in T the only critical points of U are M (saddle) and X (maximum).")
    return True


if __name__ == "__main__" and len(sys.argv) > 1:
    certify(float(sys.argv[1]), float(sys.argv[2]))
elif __name__ == "__main__":
    w = float(W.mid())
    Z = complex(P[1].real.mid(), P[1].imag.mid())
    # hexagon centres are the Bravais points shifted by -(1+tau)/2 w; the one adjacent to edge [p1,p2] on the right:
    cands = [w * (m + n * complex(0.5, 3 ** 0.5 / 2)) - w * complex(1.5, 3 ** 0.5 / 2) / 2 for m in range(-2, 3)
             for n in range(-2, 3)]
    X = min(cands, key=lambda c: abs(c - Z) + abs(c) if (c.real * Z.imag - c.imag * Z.real) < 0 else 1e9)
    print("Z =", Z, " X =", X, " |X - Z| =", abs(X - Z), " |X| =", abs(X), " |Z| =", abs(Z))
    for name, z0 in [("M", acb(0)), ("X", acb(X.real, X.imag))]:
        print(name, "G =", G_box(z0).str(5), " w =", w_box(z0).str(6))

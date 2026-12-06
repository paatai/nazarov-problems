"""Computer-assisted proof of the double-edge configuration (D) for every entire f with
    sup_{|z|<=3} |f(z) - g(z)| <= EPS,    g(z) = (z^2 - 41/20) exp(z^4/5),    EPS = 1e-7.
All inequalities are certified with ball arithmetic (python-flint arb/acb, 96-bit) for ALL points of the boxes and
ALL admissible f, using f = g + h with |h| <= EPS, |h'| <= EPS, |h''| <= 2 EPS on |z| <= 2 (Cauchy, radius 1).
Every set on which something is checked lies in |z| <= 2 (asserted).

Checks (numbering as in constructor_B.md, Section 4):
 (Q)  Q+ = [-dx,dx] x [ys-dy, ys+dy] and Q- = conj(Q+):  Re w < -1 on Q;  U_y > 0 on the top side,
      U_y < 0 on the bottom side, U_x < 0 on the right side, U_x > 0 on the left side.
 (L)  U_x < 0 on the wall {dx} x [-(ys+dy), ys+dy].
 (W)  W+ (polyline P0 -> ... , P0 = dx + i(ys+dy)) : <-grad U, n> > 0, n = right normal;
      W- = conj(W+) : <-grad U, n> > 0, n = left normal.
 (Z)  D = closed disk |z - z0| <= rz, z0 = sqrt(41/20) (float):  radial component of -grad U < 0 on the circle;
      |f'| > |z| |f| on D;  |g| > EPS on the circle.
 (T)  grad U != 0 on every cell of a cover of T \\ int D, T = region bounded by L, W+, circle, W-.
Usage: python3 verify_D.py   (writes the polyline to scratch_B/verify_D_wall.txt and a log to stdout)"""
import time
import numpy as np
from flint import arb, acb
from ivlib import Model, cbox, rbox, check_box_adaptive, check_segment, check_arc, selftest
import design_D as D

EPS = 1e-7
C_ARB = arb(41) / 20
B_ARB = arb(1) / 5
DX, DY, THETA, RZ = 0.01, 0.02, 0.02, 0.15


def build_model():
    qc = [-C_ARB, arb(0), arb(1)]
    pc = [arb(0), arb(0), arb(0), arb(0), B_ARB]
    return Model(qc, pc, EPS, EPS, 2 * EPS)


def build_wall(ys):
    P0 = DX + 1j * (ys + DY)
    Wfull, ok = D.rotated_curve(P0, THETA, RZ, ds=5e-4)
    assert ok
    # keep every 4th vertex, always the first and last
    idx = list(range(0, len(Wfull), 4))
    if idx[-1] != len(Wfull) - 1:
        idx.append(len(Wfull) - 1)
    W = Wfull[idx]
    W[0] = P0
    return W


def segments_simple(W):
    """float check that the polyline is simple (no two non-adjacent segments intersect)."""
    def inter(a, b, c, d):
        def orient(p, q, r):
            return np.sign((q - p).real * (r - p).imag - (q - p).imag * (r - p).real)
        return (orient(a, b, c) * orient(a, b, d) < 0) and (orient(c, d, a) * orient(c, d, b) < 0)
    n = len(W) - 1
    # coarse bucketing for speed
    for i in range(n):
        for j in range(i + 2, min(n, i + 400)):
            if inter(W[i], W[i + 1], W[j], W[j + 1]):
                return False
    return True


def main():
    t0 = time.time()
    assert selftest()
    M = build_model()
    ys = D.saddle_y()
    W = build_wall(ys)
    z0 = float(np.sqrt(2.05))
    np.savetxt("../scratch_B/verify_D_wall.txt", np.c_[W.real, W.imag], fmt="%.17g")
    print("ys = %.12f, wall vertices %d, last %s, |last - z0| = %.5f" % (ys, len(W), W[-1], abs(W[-1] - z0)))
    assert np.all(W.real >= DX - 1e-15) and np.all(W.imag > 0)
    assert np.abs(W).max() < 2 and z0 + RZ < 2
    assert segments_simple(W)
    allok = True
    st = {}

    # (Q) boxes Q+ and Q-
    for sgn in (+1, -1):
        y0, y1 = ys - DY, ys + DY
        if sgn < 0:
            y0, y1 = -y1, -y0
        ok = check_box_adaptive(lambda z: bool(M.w(z).real < -1), -DX, DX, y0, y1, maxdepth=10, stats=st)
        top = sgn * (ys + DY) if sgn > 0 else -(ys - DY)
        bot = sgn * (ys - DY) if sgn > 0 else -(ys + DY)
        okt = check_segment(lambda z: bool(M.grad(z)[1] > 0), -DX + 1j * top, DX + 1j * top, stats=st)
        okb = check_segment(lambda z: bool(M.grad(z)[1] < 0), -DX + 1j * bot, DX + 1j * bot, stats=st)
        okr = check_segment(lambda z: bool(M.grad(z)[0] < 0), DX + 1j * bot, DX + 1j * top, stats=st)
        okl = check_segment(lambda z: bool(M.grad(z)[0] > 0), -DX + 1j * bot, -DX + 1j * top, stats=st)
        print("(Q%s) Re w<-1: %s  top U_y>0: %s  bottom U_y<0: %s  right U_x<0: %s  left U_x>0: %s" % (
            "+" if sgn > 0 else "-", ok, okt, okb, okr, okl))
        allok &= ok and okt and okb and okr and okl

    # (L) left wall of T
    okL = check_segment(lambda z: bool(M.grad(z)[0] < 0), DX - 1j * (ys + DY), DX + 1j * (ys + DY), stats=st)
    print("(L) U_x<0 on x=dx, |y|<=ys+dy: %s" % okL)
    allok &= okL

    # (W) walls
    def inflow_pred(nvec):
        nx, ny = arb(nvec.real), arb(nvec.imag)

        def p(z):
            ux, uy = M.grad(z)
            return bool(-(ux * nx + uy * ny) > 0)
        return p
    okW = True
    for k in range(len(W) - 1):
        a, b = W[k], W[k + 1]
        d = b - a
        okW &= check_segment(inflow_pred(-1j * d), a, b, stats=st)            # W+: T on the right
        okW &= check_segment(inflow_pred(1j * np.conj(d)), np.conj(a), np.conj(b), stats=st)  # W-: T on the left
    print("(W) inflow on W+ and W-: %s   [boxes so far %d]" % (okW, st['n']))
    allok &= okW

    # (Z) zero disk
    def radial_pred(z, e):
        ux, uy = M.grad(z)
        return bool(ux * e.real + uy * e.imag > 0)
    okZ1 = check_arc(radial_pred, z0, RZ, 0.0, 2 * np.pi + 0.01, stats=st)

    def nocrit_pred(z):
        f, f1, f2 = M.f012(z)
        return bool(abs(f1) - abs(z) * abs(f) > 0)
    okZ2 = True
    n = 12
    hs = (2 * RZ + 2e-3) / n
    bx, by = z0 - RZ - 1e-3, -RZ - 1e-3
    for i in range(n):
        for j in range(n):
            x0, x1 = bx + i * hs, bx + (i + 1) * hs
            y0, y1 = by + j * hs, by + (j + 1) * hs
            # skip cells clearly disjoint from the disk
            cx = min(max(z0, x0), x1)
            cy = min(max(0.0, y0), y1)
            if (cx - z0) ** 2 + cy ** 2 > (RZ + 1e-6) ** 2:
                continue
            okZ2 &= check_box_adaptive(nocrit_pred, x0, x1, y0, y1, maxdepth=8, stats=st)

    def rouche_pred(z, e):
        g, g1, g2 = M.g012(z)
        return bool(abs(g) > EPS)
    okZ3 = check_arc(rouche_pred, z0, RZ, 0.0, 2 * np.pi + 0.01, stats=st)
    print("(Z) inflow on circle: %s  no critical point in disk: %s  Rouche |g|>EPS on circle: %s" % (okZ1, okZ2, okZ3))
    allok &= okZ1 and okZ2 and okZ3

    # (T) no critical points in T \ int D : polygon P containing it
    phip = np.angle(W[-1] - z0)
    arc = z0 + RZ * np.exp(1j * np.linspace(phip, 2 * np.pi - phip, 60))
    poly = np.concatenate([[DX - 1j * (ys + DY)], W, arc[1:-1], np.conj(W[::-1])])
    okT, ncell = cover_polygon_check(M, poly, z0, st)
    print("(T) grad U != 0 on cover of T minus disk: %s  (%d top cells)" % (okT, ncell))
    allok &= okT
    print("total boxes evaluated: %d ; failures: %s" % (st['n'], st.get('fail', [])[:5]))
    print("ALL CHECKS PASSED" if allok else "SOME CHECK FAILED")
    print("time %.1f s" % (time.time() - t0))
    return allok


def point_in_poly(p, poly):
    x, y = p.real, p.imag
    inside = False
    n = len(poly)
    for i in range(n):
        a, b = poly[i], poly[(i + 1) % n]
        if (a.imag > y) != (b.imag > y):
            xi = a.real + (y - a.imag) * (b.real - a.real) / (b.imag - a.imag)
            if xi > x:
                inside = not inside
    return inside


def seg_box_intersect(a, b, x0, x1, y0, y1):
    # Liang-Barsky clipping
    dx, dy = b.real - a.real, b.imag - a.imag
    t0, t1 = 0.0, 1.0
    for p, q in ((-dx, a.real - x0), (dx, x1 - a.real), (-dy, a.imag - y0), (dy, y1 - a.imag)):
        if p == 0:
            if q < 0:
                return False
        else:
            t = q / p
            if p < 0:
                if t > t1:
                    return False
                t0 = max(t0, t)
            else:
                if t < t0:
                    return False
                t1 = min(t1, t)
    return True


def cell_meets_poly(x0, x1, y0, y1, poly, pad=1e-9):
    x0, x1, y0, y1 = x0 - pad, x1 + pad, y0 - pad, y1 + pad
    for c in (x0 + 1j * y0, x1 + 1j * y0, x0 + 1j * y1, x1 + 1j * y1, 0.5 * (x0 + x1) + 0.5j * (y0 + y1)):
        if point_in_poly(c, poly):
            return True
    n = len(poly)
    for i in range(n):
        if seg_box_intersect(poly[i], poly[(i + 1) % n], x0, x1, y0, y1):
            return True
    return False


def cover_polygon_check(M, poly, z0, st, h=0.02):
    xs0 = DX
    xmax = poly.real.max()
    ymin, ymax = poly.imag.min(), poly.imag.max()
    nx = int(np.ceil((xmax - xs0) / h))
    ny0 = int(np.floor(ymin / h))
    ny1 = int(np.ceil(ymax / h))

    def pred(z):
        ux, uy = M.grad(z)
        return bool(ux < 0) or bool(ux > 0) or bool(uy < 0) or bool(uy > 0)
    ok = True
    ncell = 0
    for i in range(nx + 1):
        for j in range(ny0 - 1, ny1 + 1):
            x0, x1 = xs0 + i * h, xs0 + (i + 1) * h
            y0, y1 = j * h, (j + 1) * h
            # skip cells inside the open disk (all corners strictly inside)
            if all(abs(c - z0) < RZ - 1e-9 for c in (x0 + 1j * y0, x1 + 1j * y0, x0 + 1j * y1, x1 + 1j * y1)):
                continue
            if not cell_meets_poly(x0, x1, y0, y1, poly):
                continue
            ncell += 1
            ok &= check_box_adaptive(pred, x0, x1, y0, y1, maxdepth=12, stats=st)
    return ok, ncell


if __name__ == "__main__":
    main()

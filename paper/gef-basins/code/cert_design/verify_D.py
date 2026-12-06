"""Computer-assisted proof of the double-edge configuration (D) for every entire f with
    sup_{|z|<=3} |f(z) - g(z)| <= EPS,    g(z) = (z^2 - 41/20) exp(z^4/5),    EPS = 1e-7.
All inequalities are certified with ball arithmetic (python-flint arb/acb, 96-bit) for ALL points of the boxes and
ALL admissible f, using f = g + h with |h| <= EPS, |h'| <= EPS, |h''| <= 2 EPS on |z| <= 2 (Cauchy, radius 1);
the balls use the radius EPSR >= 10^-7.  Every evaluated box lies in |z| < 2 (Model raises otherwise).
Decimal data (Z0, YS, ...) denote the binary64 doubles used here; the walls are the doubles in WALLFILE.

Checks (numbering as in Proposition D of the paper: Q = D1, L = D2, W = D3, Z = D4, T = D5; the asserts are
floating-point versions of the exact geometric checks G0-G7 made in ../cert_main/cert_D.py):
 (Q)  Q+ = [-dx,dx] x [ys-dy, ys+dy] and Q- = conj(Q+):  Re w < -1 on Q;  U_y > 0 on the top side,
      U_y < 0 on the bottom side, U_x < 0 on the right side, U_x > 0 on the left side.
 (L)  U_x < 0 on the wall {dx} x [-(ys+dy), ys+dy].
 (W)  W+ (polyline P0 -> ... , P0 = dx + i(ys+dy)) : <-grad U, n> > 0, n = right normal;
      W- = conj(W+) : <-grad U, n> > 0, n = left normal.
 (Z)  D = closed disk |z - z0| <= rz, z0 = sqrt(41/20) (float):  radial component of -grad U < 0 on the circle;
      |f'| > |z| |f| on D;  |g| > EPSR on the circle.
 (T)  grad U != 0 on every cell of a cover of T \\ int D, T = region bounded by L, W+, circle, W-.
Usage: python3 verify_D.py --load   (certifies the stored wall ../walls/wall_D.txt)
       python3 verify_D.py          (regenerates the wall with design_D.py, overwrites ../walls/wall_D.txt, certifies)"""
import os
import sys
import time
import numpy as np
from flint import arb, acb
from ivlib import Model, cbox, rbox, check_box_adaptive, check_segment, check_arc, selftest
import design_D as D

EPS = 1e-7           # nominal class parameter epsilon = 10^-7
EPSR = 1.0000001e-7  # double >= 10^-7, used for all perturbation balls (the double 1e-7 is slightly below 10^-7)
C_ARB = arb(41) / 20
B_ARB = arb(1) / 5
DX, DY, THETA, RZ = 0.01, 0.02, 0.02, 0.15
YS = 0.26777          # Q+ = [-DX, DX] x [YS-DY, YS+DY]
Z0 = 1.43178          # D+ = closed disk |z - Z0| <= RZ
WALLFILE = "../walls/wall_D.txt"


def build_model():
    qc = [-C_ARB, arb(0), arb(1)]
    pc = [arb(0), arb(0), arb(0), arb(0), B_ARB]
    return Model(qc, pc, EPSR, EPSR, 2 * EPSR, rmax=2.0)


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


def _orient(p, q, r):
    return np.sign((q - p).real * (r - p).imag - (q - p).imag * (r - p).real)


def segseg_dist(a, b, c, d):
    """distance between closed segments [a,b], [c,d] (complex floats); assumes they do not cross,
    which is guaranteed when the returned value is >= the padding used by the caller (crossing segments
    have distance 0 and are caught by the orientation test below)."""
    if _orient(a, b, c) * _orient(a, b, d) < 0 and _orient(c, d, a) * _orient(c, d, b) < 0:
        return 0.0
    return min(seg_dist(c, a, b), seg_dist(d, a, b), seg_dist(a, c, d), seg_dist(b, c, d))


def segments_simple(W, tol=1e-9):
    """all pairs of non-adjacent segments are at distance > tol (float, tol >> rounding error)."""
    n = len(W) - 1
    xa = np.minimum(W[:-1].real, W[1:].real) - 10 * tol
    xb = np.maximum(W[:-1].real, W[1:].real) + 10 * tol
    ya = np.minimum(W[:-1].imag, W[1:].imag) - 10 * tol
    yb = np.maximum(W[:-1].imag, W[1:].imag) + 10 * tol
    for i in range(n):
        cand = np.nonzero((xa[i + 2:] <= xb[i]) & (xb[i + 2:] >= xa[i]) & (ya[i + 2:] <= yb[i]) & (yb[i + 2:] >= ya[i]))[0] + i + 2
        for j in cand:
            if segseg_dist(W[i], W[i + 1], W[j], W[j + 1]) <= tol:
                return False
    return True


def seg_dist(c, a, b):
    d = b - a
    t = ((c - a) * np.conj(d)).real / abs(d) ** 2
    t = min(1.0, max(0.0, t))
    return abs(a + t * d - c)


def meets_disk_only_last(W, c, r, margin=1e-6):
    """all segments except the last stay at distance > r + margin from c; the last ends inside the disk."""
    ok = all(seg_dist(c, W[k], W[k + 1]) > r + margin for k in range(len(W) - 2))
    return ok and abs(W[-1] - c) < r - margin and abs(W[-2] - c) > r + margin


def main():
    t0 = time.time()
    assert selftest()
    M = build_model()
    ys = YS
    z0 = Z0
    if "--load" in sys.argv and os.path.exists(WALLFILE):
        A = np.loadtxt(WALLFILE)
        W = A[:, 0] + 1j * A[:, 1]
        print("loaded wall certificate", WALLFILE)
    else:
        W = build_wall(ys)
        np.savetxt(WALLFILE, np.c_[W.real, W.imag], fmt="%.17g")
    assert W[0] == DX + 1j * (ys + DY)
    assert abs(W[-1] - z0) < RZ and all(abs(W[k] - z0) > RZ for k in range(len(W) - 1))
    print("ys = %.12f, wall vertices %d, last %s, |last - z0| = %.5f" % (ys, len(W), W[-1], abs(W[-1] - z0)))
    assert np.all(W.real >= DX - 1e-15) and np.all(W.imag > 0) and np.all(W[1:].real > DX + 1e-9)
    assert meets_disk_only_last(W, z0, RZ)
    assert np.abs(W).max() < 2 and z0 + RZ < 2
    # the ray {z0 + RZ + t : t > 0} misses W+, W- and L (used to identify the region T' = T u D+)
    assert W.real.max() < z0 + RZ - 1e-6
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
        return bool(abs(g) > EPSR)
    okZ3 = check_arc(rouche_pred, z0, RZ, 0.0, 2 * np.pi + 0.01, stats=st)
    print("(Z) inflow on circle: %s  no critical point in disk: %s  Rouche |g|>EPS on circle: %s" % (okZ1, okZ2, okZ3))
    allok &= okZ1 and okZ2 and okZ3

    # (T) no critical points in T \ int D : polygon P containing it
    phip = np.angle(W[-1] - z0)
    arc = z0 + RZ * np.exp(1j * np.linspace(phip, 2 * np.pi - phip, 60))
    poly = np.concatenate([[DX - 1j * (ys + DY)], W, arc[1:-1], np.conj(W[::-1])])
    # the centre of D+ is not enclosed by the polygon, i.e. T lies on the side of the arc facing the origin
    assert not point_in_poly(z0 + 0j, poly)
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

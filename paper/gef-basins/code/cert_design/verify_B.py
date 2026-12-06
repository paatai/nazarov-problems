"""Computer-assisted proof of the bridge ("skeleton loop") configuration for every entire f with
    sup_{|z|<=3.5} |f(z) - g(z)| <= EPS,    g(z) = z e^z,    EPS = 1e-7.
f = g + h with |h| <= EPS, |h'| <= EPS, |h''| <= 2 EPS on |z| <= 2.5 (Cauchy, radius 1); the balls use the radius
EPSR >= 10^-7, and every evaluated box lies in |z| < 2.5 (Model raises otherwise).
Checks (numbering as in Proposition B of the paper: Q = B1, W = B2, M = B3, T = B4; the asserts are
floating-point versions of the exact geometric checks G0-G5 made in ../cert_main/cert_B.py):
 (Q)  Q_s = [s-dx, s+dx] x [-dy, dy], s = (1-sqrt5)/2:  Re w < -1 on Q_s;  U_y > 0 on top, U_y < 0 on bottom,
      U_x > 0 on left, U_x < 0 on right.
 (W)  W1 (from top-left corner): <grad U, n_right> > 0;  W2 (from top-right corner): <grad U, n_left> > 0.
 (M)  D_m = closed disk |z - m0| <= rm, m0 = (1+sqrt5)/2 (float):  |w| < 1 on D_m;  <grad U, e^{i phi}> < 0 on the circle.
 (T)  grad U != 0 on a cover of T_a \\ int D_m, T_a bounded by the top side of Q_s, W2, the circle, W1.
Usage: python3 verify_B.py --load   (certifies the stored walls ../walls/wall_B1.txt, ../walls/wall_B2.txt)
       python3 verify_B.py          (regenerates the walls with design_B.py, overwrites them, certifies)"""
import os
import sys
import time
import numpy as np
from flint import arb, acb
from ivlib import Model, cbox, check_box_adaptive, check_segment, check_arc, selftest
from verify_D import cell_meets_poly, segments_simple, meets_disk_only_last
import design_B as DB

EPS = 1e-7           # nominal class parameter epsilon = 10^-7
EPSR = 1.0000001e-7  # double >= 10^-7, used for all perturbation balls
DX, DY, TH, RM = 0.05, 0.05, 0.3, 0.4
S0, M0 = -0.61803, 1.61803     # Q_s = [S0-DX, S0+DX] x [-DY, DY],  D_m = closed disk |z - M0| <= RM
F1, F2 = "../walls/wall_B1.txt", "../walls/wall_B2.txt"


def decimate(W, k=4):
    idx = list(range(0, len(W), k))
    if idx[-1] != len(W) - 1:
        idx.append(len(W) - 1)
    return W[idx].copy()


def main():
    t0 = time.time()
    assert selftest()
    M = Model([arb(0), arb(1)], [arb(0), arb(1)], EPSR, EPSR, 2 * EPSR, rmax=2.5)
    s0, m0 = S0, M0
    if "--load" in sys.argv and os.path.exists(F1) and os.path.exists(F2):
        A1, A2 = np.loadtxt(F1), np.loadtxt(F2)
        W1, W2 = A1[:, 0] + 1j * A1[:, 1], A2[:, 0] + 1j * A2[:, 1]
        print("loaded wall certificates")
    else:
        DB.S, DB.MX = s0, m0
        W1f, ok1, W2f, ok2 = DB.walls(TH, DX, DY, RM)
        assert ok1 and ok2
        W1, W2 = decimate(W1f), decimate(W2f)
        W1[0] = s0 - DX + 1j * DY
        W2[0] = s0 + DX + 1j * DY
        np.savetxt(F1, np.c_[W1.real, W1.imag], fmt="%.17g")
        np.savetxt(F2, np.c_[W2.real, W2.imag], fmt="%.17g")
    assert W1[0] == s0 - DX + 1j * DY and W2[0] == s0 + DX + 1j * DY
    for W in (W1, W2):
        assert abs(W[-1] - m0) < RM and all(abs(W[k] - m0) > RM for k in range(len(W) - 1))
    assert np.abs(W1).max() < 2.5 and np.abs(W2).max() < 2.5 and m0 + RM < 2.5
    assert W1.imag.min() >= DY - 1e-15 and W2.imag.min() >= DY - 1e-15
    assert np.all(W1[1:].imag > DY + 1e-9) and np.all(W2[1:].imag > DY + 1e-9)
    assert meets_disk_only_last(W1, m0, RM) and meets_disk_only_last(W2, m0, RM)
    assert segments_simple(W1) and segments_simple(W2)
    assert walls_disjoint(W1, W2)
    print("s0=%.12f m0=%.12f  W1: %d vertices end %s ; W2: %d vertices end %s" % (s0, m0, len(W1), W1[-1], len(W2), W2[-1]))
    st = {}
    allok = True

    # (Q)
    ok = check_box_adaptive(lambda z: bool(M.w(z).real < -1), s0 - DX, s0 + DX, -DY, DY, maxdepth=10, stats=st)
    okt = check_segment(lambda z: bool(M.grad(z)[1] > 0), s0 - DX + 1j * DY, s0 + DX + 1j * DY, stats=st)
    okb = check_segment(lambda z: bool(M.grad(z)[1] < 0), s0 - DX - 1j * DY, s0 + DX - 1j * DY, stats=st)
    okl = check_segment(lambda z: bool(M.grad(z)[0] > 0), s0 - DX - 1j * DY, s0 - DX + 1j * DY, stats=st)
    okr = check_segment(lambda z: bool(M.grad(z)[0] < 0), s0 + DX - 1j * DY, s0 + DX + 1j * DY, stats=st)
    print("(Q) Re w<-1: %s top U_y>0: %s bottom U_y<0: %s left U_x>0: %s right U_x<0: %s" % (ok, okt, okb, okl, okr))
    allok &= ok and okt and okb and okl and okr

    # (W) ascending inflow
    def pred(nvec):
        nx, ny = arb(nvec.real), arb(nvec.imag)

        def p(z):
            ux, uy = M.grad(z)
            return bool(ux * nx + uy * ny > 0)
        return p
    okW = True
    for k in range(len(W1) - 1):
        d = W1[k + 1] - W1[k]
        okW &= check_segment(pred(-1j * d), W1[k], W1[k + 1], stats=st)
    for k in range(len(W2) - 1):
        d = W2[k + 1] - W2[k]
        okW &= check_segment(pred(1j * d), W2[k], W2[k + 1], stats=st)
    print("(W) ascending inflow on W1, W2: %s" % okW)
    allok &= okW

    # (M) max disk
    okM1 = check_arc(lambda z, e: bool(M.grad(z)[0] * e.real + M.grad(z)[1] * e.imag < 0), m0, RM, 0.0, 2 * np.pi + 0.01, stats=st)
    okM2 = True
    n = 16
    hs = (2 * RM + 2e-3) / n
    bx, by = m0 - RM - 1e-3, -RM - 1e-3
    for i in range(n):
        for j in range(n):
            x0, x1 = bx + i * hs, bx + (i + 1) * hs
            y0, y1 = by + j * hs, by + (j + 1) * hs
            cx = min(max(m0, x0), x1)
            cy = min(max(0.0, y0), y1)
            if (cx - m0) ** 2 + cy ** 2 > (RM + 1e-6) ** 2:
                continue
            okM2 &= check_box_adaptive(lambda z: bool(abs(M.w(z)) < 1), x0, x1, y0, y1, maxdepth=8, stats=st)
    print("(M) inward grad on circle: %s   |w|<1 on disk: %s" % (okM1, okM2))
    allok &= okM1 and okM2

    # (T) cover of T_a minus int D_m
    ph2 = np.angle(W2[-1] - m0)
    ph1 = np.angle(W1[-1] - m0)
    assert ph2 > ph1
    arc = m0 + RM * np.exp(1j * np.linspace(ph2, ph1, 30))
    poly = np.concatenate([W2, arc[1:-1], W1[::-1]])
    from verify_D import point_in_poly
    assert not point_in_poly(m0 + 0j, poly)
    okT, nc = cover(M, poly, m0, st)
    print("(T) grad U != 0 on cover of T_a minus disk: %s (%d top cells)" % (okT, nc))
    allok &= okT
    print("total boxes %d ; failures %s" % (st['n'], st.get('fail', [])[:5]))
    print("ALL CHECKS PASSED" if allok else "SOME CHECK FAILED")
    print("time %.1f s" % (time.time() - t0))
    return allok


def walls_disjoint(A, B, tol=1e-9):
    """every segment of A is at distance > tol from every segment of B (float, tol >> rounding)."""
    from verify_D import segseg_dist
    for i in range(len(A) - 1):
        a, b = A[i], A[i + 1]
        for j in range(len(B) - 1):
            c, d = B[j], B[j + 1]
            if max(a.real, b.real) + 10 * tol < min(c.real, d.real) or max(c.real, d.real) + 10 * tol < min(a.real, b.real):
                continue
            if max(a.imag, b.imag) + 10 * tol < min(c.imag, d.imag) or max(c.imag, d.imag) + 10 * tol < min(a.imag, b.imag):
                continue
            if segseg_dist(a, b, c, d) <= tol:
                return False
    return True


def cover(M, poly, m0, st, h=0.02):
    y00 = DY
    xmin, xmax = poly.real.min(), poly.real.max()
    ymax = poly.imag.max()
    i0 = int(np.floor(xmin / h))
    i1 = int(np.ceil(xmax / h))
    nyc = int(np.ceil((ymax - y00) / h))

    def pr(z):
        ux, uy = M.grad(z)
        return bool(ux < 0) or bool(ux > 0) or bool(uy < 0) or bool(uy > 0)
    ok = True
    nc = 0
    for i in range(i0 - 1, i1 + 1):
        for j in range(nyc + 1):
            x0, x1 = i * h, (i + 1) * h
            y0, y1 = y00 + j * h, y00 + (j + 1) * h
            if all(abs(c - m0) < RM - 1e-9 for c in (x0 + 1j * y0, x1 + 1j * y0, x0 + 1j * y1, x1 + 1j * y1)):
                continue
            if not cell_meets_poly(x0, x1, y0, y1, poly):
                continue
            nc += 1
            ok &= check_box_adaptive(pr, x0, x1, y0, y1, maxdepth=12, stats=st)
    return ok, nc


if __name__ == "__main__":
    main()

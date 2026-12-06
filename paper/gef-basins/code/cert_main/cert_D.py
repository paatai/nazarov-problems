"""Certification of Proposition D (double edge) of the paper, checks (G0)-(G7), (D1)-(D5).
    g_D(z) = (z^2 - 41/20) exp(z^4/5);  class F_D = {f entire: sup_{|z|<=3}|f - g_D| <= EPS}.
Cauchy on |z| <= 2: |h| <= EPS, |h'| <= EPS, |h''| <= 2 EPS.  Every evaluated box must lie in |z| < 2.
Usage: python3 cert_D.py [EPS-string, default 1e-7] [grid h, default 1/128]
The wall polyline is read from the certificate file ../walls/wall_D.txt (it is part of the proof).
Writes cells_D.npy (the cover cells of (D5)), which ivcheck.py re-checks."""
import sys
import time
from fractions import Fraction as Fr
import numpy as np
from flint import arb, acb
import alib
from alib import Pert, box, cover_box, cover_segment, cover_circle, F, up

EPS = up(arb(sys.argv[1] if len(sys.argv) > 1 else "1e-7"))
H = float(sys.argv[2]) if len(sys.argv) > 2 else 1.0 / 128
C = arb(41) / 20
B5 = arb(1) / 5
DX, DY, YS, Z0, RZ = 0.01, 0.02, 0.26777, 1.43178, 0.15
YT, YB = YS + DY, YS - DY          # the doubles used for the box sides (and for w_0)
WALL = "../walls/wall_D.txt"
NPIECES = [0]


def gD(z):
    z2 = z * z
    z3 = z2 * z
    E = (B5 * z2 * z2).exp()
    q = z2 - C
    P1 = 4 * B5 * z3
    P2 = 12 * B5 * z2
    return q * E, (2 * z + q * P1) * E, (2 + 4 * z * P1 + q * P2 + q * P1 * P1) * E


def report(name, ok, st=None):
    s = "%-62s %s" % (name, "PASS" if ok else "FAIL")
    if st is not None:
        NPIECES[0] += st.get('n', 0)
        s += "   [%d boxes%s]" % (st.get('n', 0), (", fails %s" % st['fail'][:3]) if st.get('fail') else "")
    print(s, flush=True)
    return ok


def main():
    t0 = time.time()
    A = np.loadtxt(WALL)
    W = A[:, 0] + 1j * A[:, 1]
    n = len(W)
    M = Pert(gD, EPS, 2.0)
    allok = True
    print("EPS upper bound used:", EPS, "  grid h =", H, "  wall vertices:", n)

    # ---------------- exact geometry ----------------
    allok &= report("G0 w_0 = dx + i(ys+dy) (top-right corner of Q+)", W[0] == complex(DX, YT))
    allok &= report("G1 Im w_k > 0 for all k (W+ in open upper half-plane)", bool(np.all(W.imag > 0)))
    allok &= report("G2 Re w_k > dx for k >= 1 (W+ meets L only at w_0)", bool(np.all(W[1:].real > DX)))
    ok, info = alib.polyline_simple(W)
    allok &= report("G3 W+ simple (exact, incl. no back-tracking) %s" % (info,), ok)
    z0F, r2 = (Fr(Z0), Fr(0)), Fr(RZ) ** 2
    Q = [F(z) for z in W]
    far = all(alib.dist2_point_seg(z0F, Q[k], Q[k + 1]) > r2 for k in range(n - 2))
    inside_last = (Q[-1][0] - z0F[0]) ** 2 + Q[-1][1] ** 2 < r2
    outside_prev = (Q[-2][0] - z0F[0]) ** 2 + Q[-2][1] ** 2 > r2
    allok &= report("G4 only the last segment meets D+, w_last in int D+ (exact)", far and inside_last and outside_prev)
    allok &= report("G5 max Re w_k < Z0 + r (rightward ray from Z0+r misses alpha)", bool(W.real.max() < Fr(Z0) + Fr(RZ)))
    # orientation: point (dx+1e-3, 0) is inside J_r: rightward ray at y=0 meets J_r exactly once (at Z0+r on A_r),
    # because W+ (Im>0), W- (Im<0) and L (x=dx) are not met; the point (dx-1e-3, 0) is outside (leftward ray misses).
    allok &= report("G6 orientation premises (Im W+ > 0, Re J_r >= dx)", bool(np.all(W.imag > 0) and np.all(W.real >= DX)))
    sq = (arb(41) / 20).sqrt()
    allok &= report("G7 g_D has exactly one zero (sqrt(41/20)) in D+", bool(abs(sq - Z0) < RZ) and bool(abs(-sq - Z0) > RZ))
    print("geometry time %.1f s" % (time.time() - t0), flush=True)

    # ---------------- (D1) saddle boxes ----------------
    for sgn in (+1, -1):
        y0, y1 = (YB, YT) if sgn > 0 else (-YT, -YB)
        st = {}
        ok = cover_box(M.Rew_lt_m1, -DX, DX, y0, y1, st=st)
        allok &= report("D1%s Re w < -1 on Q (all f)" % ("+" if sgn > 0 else "-"), ok, st)
        st = {}
        ok = (cover_segment(M.Uy_pos, complex(-DX, y1), complex(DX, y1), st=st) and
              cover_segment(M.Uy_neg, complex(-DX, y0), complex(DX, y0), st=st) and
              cover_segment(M.Ux_pos, complex(-DX, y0), complex(-DX, y1), st=st) and
              cover_segment(M.Ux_neg, complex(DX, y0), complex(DX, y1), st=st))
        allok &= report("D1%s sides: U_y>0 top, U_y<0 bottom, U_x>0 left, U_x<0 right" % ("+" if sgn > 0 else "-"), ok, st)

    # ---------------- (D2) L ----------------
    st = {}
    ok = cover_segment(M.Ux_neg, complex(DX, -YT), complex(DX, YT), st=st)
    allok &= report("D2 U_x < 0 on L = {dx} x [-(ys+dy), ys+dy]", ok, st)

    # ---------------- (D3) walls: inward normal = right normal of W+ (traversal w_0 -> c_+),
    #                  and right normal of W- traversed backwards = i*conj(d) for W- in natural direction
    st = {}
    okW = True
    for k in range(n - 1):
        a, b = W[k], W[k + 1]
        d = acb(float(b.real), float(b.imag)) - acb(float(a.real), float(a.imag))
        nplus = acb(0, -1) * d
        nminus = acb(0, 1) * d.conjugate()
        okW &= cover_segment(lambda z, nv=nplus: M.flux(z, nv, -1), a, b, st=st)
        okW &= cover_segment(lambda z, nv=nminus: M.flux(z, nv, -1), np.conj(a), np.conj(b), st=st)
    allok &= report("D3 descending inflow across W+ and W- (exact normals)", okW, st)

    # ---------------- (D4) zero disk ----------------
    st = {}
    ok1 = cover_circle(lambda z, e: M.flux(z, e, +1), complex(Z0, 0), RZ, st=st)
    allok &= report("D4a <grad U, e^{i phi}> > 0 on the full circle dD+", ok1, st)

    def guard(z):
        # (D4b) and (D4c) do not go through Pert.q; they apply the same radius test
        if not (abs(z) < M.rmax):
            raise ValueError("box leaves the Cauchy disk")

    def nocrit(z):
        guard(z)
        g, g1, g2 = gD(z)
        az = up(abs(z))
        return bool(abs(g1) - abs(z) * abs(g) - M.e1 - az * M.e0 > 0)
    st = {}
    ok2 = True
    m = 24
    pad = 1e-9
    hs = (2 * RZ + 2 * pad) / m
    for i in range(m):
        for j in range(m):
            x0, x1 = Z0 - RZ - pad + i * hs, Z0 - RZ - pad + (i + 1) * hs
            y0, y1 = -RZ - pad + j * hs, -RZ - pad + (j + 1) * hs
            if i == m - 1:
                x1 = Z0 + RZ + pad
            if j == m - 1:
                y1 = RZ + pad
            # skip cells disjoint from the closed disk (exact)
            cx = min(max(Fr(Z0), Fr(x0)), Fr(x1))
            cy = min(max(Fr(0), Fr(y0)), Fr(y1))
            if (cx - Fr(Z0)) ** 2 + cy ** 2 > Fr(RZ) ** 2:
                continue
            ok2 &= cover_box(nocrit, x0, x1, y0, y1, st=st)
    # the cells cover [Z0-RZ, Z0+RZ] x [-RZ, RZ] with a 1e-9 pad (pad >> rounding of Z0-RZ)
    allok &= report("D4b |f'| > |z||f| on D+ (no critical point, zero simple)", ok2, st)

    def rouche(z, e):
        guard(z)
        return bool(abs(gD(z)[0]) > EPS)
    st = {}
    ok3 = cover_circle(rouche, complex(Z0, 0), RZ, st=st)
    allok &= report("D4c |g_D| > EPS on dD+ (Rouche)", ok3, st)

    # ---------------- (D5) cover of T' \ int D+ ----------------
    # T \ D+ lies in the even-odd region of the polygon alpha u beta with beta = [c+, w_last, conj(w_last), c-] in D+
    poly = np.concatenate([[np.conj(W[0])], W, np.conj(W[::-1][:-1])])
    PF = [F(z) for z in poly]
    ne = len(poly)
    ex0 = np.minimum(poly.real, np.roll(poly, -1).real)
    ex1 = np.maximum(poly.real, np.roll(poly, -1).real)
    ey0 = np.minimum(poly.imag, np.roll(poly, -1).imag)
    ey1 = np.maximum(poly.imag, np.roll(poly, -1).imag)
    xmax, ymin, ymax = poly.real.max(), poly.imag.min(), poly.imag.max()
    kx = int(np.ceil((xmax - DX) / H)) + 1
    jy0, jy1 = int(np.floor(ymin / H)) - 1, int(np.ceil(ymax / H)) + 1
    cells_boundary, cells_inside = [], []
    cand_centers = []
    for k in range(kx):
        x0, x1 = DX + k * H, DX + (k + 1) * H
        for j in range(jy0, jy1):
            y0, y1 = j * H, (j + 1) * H
            corners = [(Fr(x0), Fr(y0)), (Fr(x1), Fr(y0)), (Fr(x0), Fr(y1)), (Fr(x1), Fr(y1))]
            if all((c[0] - Fr(Z0)) ** 2 + c[1] ** 2 < Fr(RZ) ** 2 for c in corners):
                continue  # cell inside the open disk
            mar = 1e-9
            cand = np.nonzero((ex0 <= x1 + mar) & (ex1 >= x0 - mar) & (ey0 <= y1 + mar) & (ey1 >= y0 - mar))[0]
            hit = False
            for e in cand:
                if alib.seg_meets_rect(PF[e], PF[(e + 1) % ne], Fr(x0), Fr(x1), Fr(y0), Fr(y1)):
                    hit = True
                    break
            if hit:
                cells_boundary.append((x0, x1, y0, y1))
            else:
                cand_centers.append((x0, x1, y0, y1))
    cc = np.array(cand_centers)
    inside = alib.crossing_parity(0.5 * (cc[:, 0] + cc[:, 1]), 0.5 * (cc[:, 2] + cc[:, 3]), poly)
    cells_inside = [tuple(c) for c, f in zip(cc, inside) if f]
    print("cover: %d boundary cells, %d interior cells (of %d non-boundary candidates)" % (
        len(cells_boundary), len(cells_inside), len(cand_centers)), flush=True)
    np.save("cells_D.npy", np.array(cells_boundary + cells_inside))
    st = {}
    okT = True
    for c in cells_boundary + cells_inside:
        okT &= cover_box(M.grad_nonzero, *c, maxdepth=12, st=st)
    allok &= report("D5 grad U != 0 and f != 0 on every cell meeting P minus int D+", okT, st)
    # sanity: interior test agrees with an independent point (0.5,0) inside and (0.5, 0.5) outside
    print("sanity parity: (0.5,0) in P:", alib.crossing_parity(np.array([0.5]), np.array([0.0]), poly)[0],
          " (0.5,0.5) in P:", alib.crossing_parity(np.array([0.5]), np.array([0.5]), poly)[0])
    print("total Pert evaluations %d, time %.1f s" % (M.nevals, time.time() - t0))
    print("pieces evaluated %d (the %d Pert evaluations and the %d pieces of D4b and D4c)" % (
        NPIECES[0], M.nevals, NPIECES[0] - M.nevals))
    print("ALL CHECKS PASSED" if allok else "SOME CHECK FAILED")
    return allok


if __name__ == "__main__":
    main()

"""Certification of Proposition B (bridge) of the paper, checks (G0)-(G5), (B1)-(B4).
    g_B(z) = z e^z;  class F_B = {f entire: sup_{|z|<=3.5}|f - g_B| <= EPS}.
Cauchy on |z| <= 2.5: |h| <= EPS, |h'| <= EPS, |h''| <= 2 EPS.  Every evaluated box must lie in |z| < 2.5.
Usage: python3 cert_B.py [EPS-string, default 1e-7] [grid h, default 1/128]
The walls are read from ../walls/wall_B1.txt and ../walls/wall_B2.txt.
Writes cells_B.npy (the cover cells of (B4)), which ivcheck.py re-checks."""
import sys
import time
from fractions import Fraction as Fr
import numpy as np
from flint import arb, acb
import alib
from alib import Pert, cover_box, cover_segment, cover_circle, F, up

EPS = up(arb(sys.argv[1] if len(sys.argv) > 1 else "1e-7"))
H = float(sys.argv[2]) if len(sys.argv) > 2 else 1.0 / 128
DX = DY = 0.05
S0, M0, RM = -0.61803, 1.61803, 0.4
XL, XR = S0 - DX, S0 + DX            # doubles used for Q_s and for v_0, u_0
F1, F2 = "../walls/wall_B1.txt", "../walls/wall_B2.txt"


def gB(z):
    E = z.exp()
    return z * E, (1 + z) * E, (2 + z) * E


def report(name, ok, st=None):
    s = "%-66s %s" % (name, "PASS" if ok else "FAIL")
    if st is not None:
        s += "   [%d boxes%s]" % (st.get('n', 0), (", fails %s" % st['fail'][:3]) if st.get('fail') else "")
    print(s, flush=True)
    return ok


def main():
    t0 = time.time()
    A1, A2 = np.loadtxt(F1), np.loadtxt(F2)
    W1, W2 = A1[:, 0] + 1j * A1[:, 1], A2[:, 0] + 1j * A2[:, 1]
    M = Pert(gB, EPS, 2.5)
    allok = True
    print("EPS upper bound used:", EPS, " grid h =", H, " W1, W2 vertices:", len(W1), len(W2))

    # ---------------- exact geometry ----------------
    allok &= report("G0 v_0 = top-left, u_0 = top-right corner of Q_s", W1[0] == complex(XL, DY) and W2[0] == complex(XR, DY))
    allok &= report("G1 Im > dy for all vertices after the first (both walls)", bool(np.all(W1[1:].imag > DY) and np.all(W2[1:].imag > DY)))
    ok1, i1 = alib.polyline_simple(W1)
    ok2, i2 = alib.polyline_simple(W2)
    allok &= report("G2 W1, W2 simple (exact) %s %s" % (i1, i2), ok1 and ok2)
    ok3, i3 = alib.polylines_disjoint(W1, W2)
    allok &= report("G3 W1, W2 disjoint (exact) %s" % (i3,), ok3)
    m0F, r2 = (Fr(M0), Fr(0)), Fr(RM) ** 2
    good = True
    for Wk in (W1, W2):
        Q = [F(z) for z in Wk]
        good &= all(alib.dist2_point_seg(m0F, Q[k], Q[k + 1]) > r2 for k in range(len(Q) - 2))
        good &= (Q[-1][0] - m0F[0]) ** 2 + Q[-1][1] ** 2 < r2
        good &= (Q[-2][0] - m0F[0]) ** 2 + Q[-2][1] ** 2 > r2
    allok &= report("G4 only last segments meet D_m, last vertices in int D_m (exact)", good)
    # crossing angles: c_2 (W2) must come before c_1 (W1) in the clockwise sense so that A_long (through M0 - i RM)
    # is the arc from c_2 to c_1 counterclockwise; check that both last vertices lie in the upper half (Im > dy > 0)
    allok &= report("G5 alpha_B in {Im >= dy}: downward ray from M0 - i RM misses alpha_B",
                    bool(W1.imag.min() >= DY and W2.imag.min() >= DY and W1[-1].imag > 0 and W2[-1].imag > 0))
    print("   angles of last vertices about M0: W2 %.2f deg, W1 %.2f deg" % (
        np.degrees(np.angle(W2[-1] - M0)), np.degrees(np.angle(W1[-1] - M0))))
    print("   min |W1|, |W2| = %.4f, %.4f ; max = %.4f, %.4f" % (np.abs(W1).min(), np.abs(W2).min(), np.abs(W1).max(), np.abs(W2).max()))
    print("geometry time %.1f s" % (time.time() - t0), flush=True)

    # ---------------- (B1) saddle box ----------------
    st = {}
    ok = cover_box(M.Rew_lt_m1, XL, XR, -DY, DY, st=st)
    allok &= report("B1 Re w < -1 on Q_s", ok, st)
    st = {}
    ok = (cover_segment(M.Uy_pos, complex(XL, DY), complex(XR, DY), st=st) and
          cover_segment(M.Uy_neg, complex(XL, -DY), complex(XR, -DY), st=st) and
          cover_segment(M.Ux_pos, complex(XL, -DY), complex(XL, DY), st=st) and
          cover_segment(M.Ux_neg, complex(XR, -DY), complex(XR, DY), st=st))
    allok &= report("B1 sides: U_y>0 top, U_y<0 bottom, U_x>0 left, U_x<0 right", ok, st)

    # ---------------- (B2) walls: interior on the LEFT of (top side ->, W2, A_long, W1 reversed) ----------------
    st = {}
    okW = True
    for Wk, sgnn in ((W2, +1), (W1, -1)):     # W2: left normal i d ; W1 (reversed traversal): -i d
        for k in range(len(Wk) - 1):
            a, b = Wk[k], Wk[k + 1]
            d = acb(float(b.real), float(b.imag)) - acb(float(a.real), float(a.imag))
            nv = acb(0, sgnn) * d
            okW &= cover_segment(lambda z, nv=nv: M.flux(z, nv, +1), a, b, st=st)
    allok &= report("B2 ascending inflow across W1 and W2 (exact normals)", okW, st)

    # ---------------- (B3) maximum disk ----------------
    st = {}
    okc = cover_circle(lambda z, e: M.flux(z, e, -1), complex(M0, 0), RM, st=st)
    allok &= report("B3a <grad U, e^{i phi}> < 0 on the full circle dD_m", okc, st)
    st = {}
    okd = True
    m = 32
    pad = 1e-9
    hs = (2 * RM + 2 * pad) / m
    for i in range(m):
        for j in range(m):
            x0, x1 = M0 - RM - pad + i * hs, M0 - RM - pad + (i + 1) * hs
            y0, y1 = -RM - pad + j * hs, -RM - pad + (j + 1) * hs
            if i == m - 1:
                x1 = M0 + RM + pad
            if j == m - 1:
                y1 = RM + pad
            cx = min(max(Fr(M0), Fr(x0)), Fr(x1))
            cy = min(max(Fr(0), Fr(y0)), Fr(y1))
            if (cx - Fr(M0)) ** 2 + cy ** 2 > Fr(RM) ** 2:
                continue
            okd &= cover_box(M.absw_lt_1, x0, x1, y0, y1, st=st)
    allok &= report("B3b |w| < 1 on D_m (strict concavity; f != 0)", okd, st)

    # ---------------- (B4) cover of T_a' \ int D_m ----------------
    poly = np.concatenate([W2, W1[::-1]])      # closing edge v_0 -> u_0 is the top side of Q_s; chord u_last->v_last in D_m
    PF = [F(z) for z in poly]
    ne = len(poly)
    ex0 = np.minimum(poly.real, np.roll(poly, -1).real)
    ex1 = np.maximum(poly.real, np.roll(poly, -1).real)
    ey0 = np.minimum(poly.imag, np.roll(poly, -1).imag)
    ey1 = np.maximum(poly.imag, np.roll(poly, -1).imag)
    xmin, xmax, ymax = poly.real.min(), poly.real.max(), poly.imag.max()
    k0, k1 = int(np.floor(xmin / H)) - 1, int(np.ceil(xmax / H)) + 1
    jy = int(np.ceil((ymax - DY) / H)) + 1
    bnd, cand_centers = [], []
    for k in range(k0, k1):
        x0, x1 = k * H, (k + 1) * H
        for j in range(jy):
            y0, y1 = DY + j * H, DY + (j + 1) * H
            corners = [(Fr(x0), Fr(y0)), (Fr(x1), Fr(y0)), (Fr(x0), Fr(y1)), (Fr(x1), Fr(y1))]
            if all((c[0] - Fr(M0)) ** 2 + c[1] ** 2 < Fr(RM) ** 2 for c in corners):
                continue
            mar = 1e-9
            cand = np.nonzero((ex0 <= x1 + mar) & (ex1 >= x0 - mar) & (ey0 <= y1 + mar) & (ey1 >= y0 - mar))[0]
            hit = any(alib.seg_meets_rect(PF[e], PF[(e + 1) % ne], Fr(x0), Fr(x1), Fr(y0), Fr(y1)) for e in cand)
            (bnd if hit else cand_centers).append((x0, x1, y0, y1))
    cc = np.array(cand_centers)
    inside = alib.crossing_parity(0.5 * (cc[:, 0] + cc[:, 1]), 0.5 * (cc[:, 2] + cc[:, 3]), poly)
    ins = [tuple(c) for c, f in zip(cc, inside) if f]
    print("cover: %d boundary cells, %d interior cells" % (len(bnd), len(ins)), flush=True)
    np.save("cells_B.npy", np.array(bnd + ins))
    st = {}
    okT = True
    for c in bnd + ins:
        okT &= cover_box(M.grad_nonzero, *c, maxdepth=12, st=st)
    allok &= report("B4 grad U != 0 and f != 0 on every cell meeting P_B minus int D_m", okT, st)
    print("sanity parity: (0,0.3) in P_B:", alib.crossing_parity(np.array([0.0]), np.array([0.3]), poly)[0],
          " (0, 0.8) in P_B:", alib.crossing_parity(np.array([0.0]), np.array([0.8]), poly)[0])
    print("total Pert evaluations %d, time %.1f s" % (M.nevals, time.time() - t0))
    print("ALL CHECKS PASSED" if allok else "SOME CHECK FAILED")
    return allok


if __name__ == "__main__":
    main()

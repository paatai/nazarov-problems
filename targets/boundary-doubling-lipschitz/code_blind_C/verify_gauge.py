"""Validated check that tan^2(theta_g) < 1 for the gauge G of design_gauge.py, psi = 0.3 + 0.5 cos 2x.

Claim checked: for every beta in [BLO, BHI] and every (z,x) in the closure of S = {z > r psi(x)} with z <= ZT,
  F(z,x,beta) = (1+b^2 r^2) [1 + u^2 (1+b^2)/r^2 + r^2 v^2 - 2 b u + 2 b z u v] < 2,
u = G_x, v = G_z.  (Algebraically identical to the bracket of design_gauge.py:
  A u^2 = (b^2 + (1+b^2 z^2)/r^2) u^2 = u^2 (b^2 r^2 + 1 + b^2 z^2)/r^2 = u^2 (1+b^2)/r^2.)
For z >= ZT, G = 0 and F = 1 + b^2 r^2 <= 1 + 1.15^2 (1 - ZT^2) < 2.  S lies in z > -0.2/sqrt(1.04) > -0.19612.

Method: boxes [zc +- hz] x [xc +- hx] x [bc +- hb]; midpoint-radius enclosures:
  * trig polynomials P_l, Q_l in x: Taylor of order 1 at xc + global bound of the 2nd derivative;
  * Chebyshev T_l, T_l' in s: Taylor of order 1 + Markov bounds T_l^{(k)}(1) for the next derivative;
  * w(z) = ((ZT-z)/(ZT-ZL))^3 and w' are monotone on the box: exact endpoint enclosures;
  * F: mean value form in the variables (u, v, z, b), partial derivatives enclosed by naive ball arithmetic;
  * exclusion: a box with sup(z - r psi(x)) <= 0 does not meet S.
Floating point: every enclosure radius is inflated by a relative 1e-12 and an absolute 1e-12, and the final upper bound by 1e-9;
this dominates all rounding errors (magnitudes <= 1e4, < 1e3 operations per quantity, unit roundoff 1.1e-16).
SUPERSEDED by verify_gauge2.py: the term-by-term radii here ignore cancellations between the large gauge coefficients,
so the box count explodes (see verify_L8K5_*.txt).
"""
import sys
import json
import numpy as np

ZL = -0.2
COEF = sys.argv[1]
ZT, LZ, K = float(sys.argv[2]), int(sys.argv[3]), int(sys.argv[4])
BLO, BHI = float(sys.argv[5]), float(sys.argv[6])
NB = int(sys.argv[7]) if len(sys.argv) > 7 else 16
c = np.loadtxt(COEF)
assert c.size == (LZ + 1) * K * 2
a = np.zeros((LZ + 1, K))
bb = np.zeros((LZ + 1, K))
for l in range(LZ + 1):
    for k in range(1, K + 1):
        a[l, k - 1] = c[(l * K + (k - 1)) * 2]
        bb[l, k - 1] = c[(l * K + (k - 1)) * 2 + 1]
kk = 2.0 * np.arange(1, K + 1)  # frequencies 2k
# global bounds for second derivatives in x of P_l = sum 2k(b cos - a sin), Q_l = sum (a cos + b sin)
absab = np.abs(a) + np.abs(bb)
P2 = (absab * kk ** 3).sum(axis=1)  # |P_l''| <= sum (2k)^3 (|a|+|b|)
Q2 = (absab * kk ** 2).sum(axis=1)  # |Q_l''|
# Markov: max_{[-1,1]} |T_l^{(m)}| = T_l^{(m)}(1) = prod_{j<m} (l^2 - j^2)/(2j+1)
def markov(l, m):
    p = 1.0
    for j in range(m):
        p *= (l * l - j * j) / (2 * j + 1)
    return max(p, 0.0)
T2 = np.array([markov(l, 2) for l in range(LZ + 1)])
T3 = np.array([markov(l, 3) for l in range(LZ + 1)])
RREL, RABS = 1e-12, 1e-12


def infl(r, m):
    return r * (1 + RREL) + RABS * (1 + np.abs(m))


def bmul(m1, r1, m2, r2):
    m = m1 * m2
    return m, infl(np.abs(m1) * r2 + np.abs(m2) * r1 + r1 * r2, m)


def cheb_all(s):
    T = [np.ones_like(s), s.copy()]
    dT = [np.zeros_like(s), np.ones_like(s)]
    d2 = [np.zeros_like(s), np.zeros_like(s)]
    for n in range(2, LZ + 1):
        T.append(2 * s * T[n - 1] - T[n - 2])
        dT.append(2 * T[n - 1] + 2 * s * dT[n - 1] - dT[n - 2])
        d2.append(4 * dT[n - 1] + 2 * s * d2[n - 1] - d2[n - 2])
    return np.array(T[:LZ + 1]), np.array(dT[:LZ + 1]), np.array(d2[:LZ + 1])


def enclose_F(zc, hz, xc, hx, bc, hb):
    """Return (lower bound of sup-test quantity unused, upper bound of F) and exclusion flag, vectorized."""
    zlo, zhi = zc - hz, zc + hz
    # --- exclusion test: sup(z - r psi(x)) <= 0 ---
    rlo = np.sqrt(np.maximum(1 - np.maximum(zlo ** 2, zhi ** 2), 0)) * (1 - 1e-12)
    rhi = np.sqrt(1 - np.where(zlo * zhi <= 0, 0.0, np.minimum(zlo ** 2, zhi ** 2))) * (1 + 1e-12)
    cm = np.cos(2 * xc)
    cr = infl(2 * hx * np.abs(np.sin(2 * xc)) + 2 * hx * hx, cm)
    psilo = 0.3 + 0.5 * (cm - cr)
    psihi = 0.3 + 0.5 * (cm + cr)
    rpsi_lo = np.minimum.reduce([rlo * psilo, rlo * psihi, rhi * psilo, rhi * psihi])
    excluded = (zhi - rpsi_lo) <= -1e-12
    # --- trig polynomials at xc ---
    ang = np.outer(xc, kk)  # (n, K)
    C, Sn = np.cos(ang), np.sin(ang)
    # P_l = sum_k 2k (b cos - a sin); P_l' = sum -(2k)^2 (b sin + a cos)
    P = (kk * (C[:, None, :] * bb[None] - Sn[:, None, :] * a[None])).sum(-1)  # (n, L+1)
    P1 = (-(kk ** 2) * (Sn[:, None, :] * bb[None] + C[:, None, :] * a[None])).sum(-1)
    Q = (C[:, None, :] * a[None] + Sn[:, None, :] * bb[None]).sum(-1)
    Q1 = (kk * (-Sn[:, None, :] * a[None] + C[:, None, :] * bb[None])).sum(-1)
    hxv = hx[:, None]
    Pr = infl(np.abs(P1) * hxv + 0.5 * P2[None] * hxv ** 2, P)
    Qr = infl(np.abs(Q1) * hxv + 0.5 * Q2[None] * hxv ** 2, Q)
    # --- Chebyshev in s ---
    ds = 2.0 / (ZT - ZL)
    sc = (2 * zc - ZL - ZT) / (ZT - ZL)
    hs = (hz * ds)[:, None]
    T, dT, d2T = cheb_all(sc)
    T, dT, d2T = T.T, dT.T, d2T.T  # (n, L+1)
    Tr = infl(np.abs(dT) * hs + 0.5 * T2[None] * hs ** 2, T)
    dTr = infl(np.abs(d2T) * hs + 0.5 * T3[None] * hs ** 2, dT)
    # --- w, w' (monotone on z <= ZT) ---
    wlo = ((ZT - zhi) / (ZT - ZL)) ** 3
    whi = ((ZT - zlo) / (ZT - ZL)) ** 3
    dwlo = -3 * (ZT - zlo) ** 2 / (ZT - ZL) ** 3
    dwhi = -3 * (ZT - zhi) ** 2 / (ZT - ZL) ** 3
    wm, wr = 0.5 * (wlo + whi), infl(0.5 * (whi - wlo), whi)
    dwm, dwr = 0.5 * (dwlo + dwhi), infl(0.5 * (dwhi - dwlo), dwlo)
    # --- u = w * sum_l T_l P_l ; v = w' sum_l T_l Q_l + w ds sum_l T_l' Q_l ---
    m1, r1 = bmul(T, Tr, P, Pr)
    SP, SPr = m1.sum(1), infl(r1.sum(1), m1.sum(1))
    um, ur = bmul(wm, wr, SP, SPr)
    m2, r2 = bmul(T, Tr, Q, Qr)
    SQ, SQr = m2.sum(1), infl(r2.sum(1), m2.sum(1))
    m3, r3 = bmul(dT, dTr, Q, Qr)
    SdQ, SdQr = m3.sum(1) * ds, infl(r3.sum(1) * ds, m3.sum(1))
    va, var_ = bmul(dwm, dwr, SQ, SQr)
    vb, vbr = bmul(wm, wr, SdQ, SdQr)
    vm, vr = va + vb, infl(var_ + vbr, va + vb)
    # --- mean value form of F in (u, v, z, beta) ---
    def Fval(u, v, z, b):
        r2_ = 1 - z * z
        br = 1 + u * u * (1 + b * b) / r2_ + r2_ * v * v - 2 * b * u + 2 * b * z * u * v
        return (1 + b * b * r2_) * br, br
    Fm, _ = Fval(um, vm, zc, bc)
    # interval (lo, hi) arithmetic for the partial derivatives over the box
    ulo, uhi = um - ur, um + ur
    vlo, vhi = vm - vr, vm + vr
    blo, bhi = bc - hb, bc + hb
    r2lo, r2hi = rlo ** 2, rhi ** 2
    def imul(a1, a2, b1, b2):
        p = np.stack([a1 * b1, a1 * b2, a2 * b1, a2 * b2])
        return p.min(0), p.max(0)
    def iadd(*xs):
        return sum(x[0] for x in xs), sum(x[1] for x in xs)
    def isq(a1, a2):
        lo = np.where((a1 <= 0) & (a2 >= 0), 0.0, np.minimum(a1 * a1, a2 * a2))
        return lo, np.maximum(a1 * a1, a2 * a2)
    inv_r2 = (1 / r2hi, 1 / r2lo)
    u2 = isq(ulo, uhi)
    v2 = isq(vlo, vhi)
    b2 = isq(blo, bhi)
    z_ = (zlo, zhi)
    one_b2 = (1 + b2[0], 1 + b2[1])
    alpha = (1 + b2[0] * r2lo, 1 + b2[1] * r2hi)  # 1 + b^2 r^2
    bu = imul(blo, bhi, ulo, uhi)
    zv = imul(zlo, zhi, vlo, vhi)
    bracket = iadd((1.0, 1.0), imul(*imul(*u2, *one_b2), *inv_r2), imul(r2lo, r2hi, *v2),
                   (-2 * bu[1], -2 * bu[0]), imul(*(2 * bu[0], 2 * bu[1]), *zv))
    # dF/du = alpha [2u(1+b^2)/r^2 - 2b + 2bzv]
    t1 = imul(*imul(2 * ulo, 2 * uhi, *one_b2), *inv_r2)
    bzv = imul(blo, bhi, *zv)
    dFu = imul(*alpha, *iadd(t1, (-2 * bhi, -2 * blo), (2 * bzv[0], 2 * bzv[1])))
    # dF/dv = alpha [2 r^2 v + 2 b z u]
    bz = imul(blo, bhi, *z_)
    dFv = imul(*alpha, *iadd(imul(2 * r2lo, 2 * r2hi, vlo, vhi), imul(2 * bz[0], 2 * bz[1], ulo, uhi)))
    # dF/dz = -2 b^2 z * bracket + alpha [2 z u^2 (1+b^2)/r^4 - 2 z v^2 + 2 b u v]
    inv_r4 = (inv_r2[0] ** 2, inv_r2[1] ** 2)
    e1 = imul(*imul(*imul(2 * zlo, 2 * zhi, *u2), *one_b2), *inv_r4)
    e2 = imul(-2 * zhi, -2 * zlo, *v2) if False else imul(*(-2 * zhi, -2 * zlo), *v2)
    e3 = imul(*(2 * bu[0], 2 * bu[1]), vlo, vhi)
    dFz = iadd(imul(*imul(*(-2 * b2[1], -2 * b2[0]), *z_), *bracket), imul(*alpha, *iadd(e1, e2, e3)))
    # dF/db = 2 b r^2 * bracket + alpha [2 b u^2 / r^2 - 2u + 2 z u v]
    f1 = imul(*imul(2 * blo, 2 * bhi, *u2), *inv_r2)
    zuv = imul(*z_, *imul(ulo, uhi, vlo, vhi))
    dFb = iadd(imul(*imul(2 * blo, 2 * bhi, r2lo, r2hi), *bracket),
               imul(*alpha, *iadd(f1, (-2 * uhi, -2 * ulo), (2 * zuv[0], 2 * zuv[1]))))
    absmax = lambda I: np.maximum(np.abs(I[0]), np.abs(I[1]))
    Fup = Fm + absmax(dFu) * ur + absmax(dFv) * vr + absmax(dFz) * hz + absmax(dFb) * hb
    Fup = Fup * (1 + 1e-12) + 1e-9
    return Fup, excluded, Fm


def run(nz0=96, nx0=192, maxdepth=9):
    zmin = -0.19615
    zs = np.linspace(zmin, ZT, nz0 + 1)
    xs = np.linspace(0.0, 3.1416, nx0 + 1)
    bs = np.linspace(BLO, BHI, NB + 1)
    Z, X, B = np.meshgrid(0.5 * (zs[1:] + zs[:-1]), 0.5 * (xs[1:] + xs[:-1]), 0.5 * (bs[1:] + bs[:-1]), indexing="ij")
    zc, xc, bc = Z.ravel(), X.ravel(), B.ravel()
    hz = np.full_like(zc, 0.5 * (zs[1] - zs[0]) * (1 + 1e-12))
    hx = np.full_like(xc, 0.5 * (xs[1] - xs[0]) * (1 + 1e-12))
    hb = np.full_like(bc, 0.5 * (bs[1] - bs[0]) * (1 + 1e-12))
    stats = {"certified": 0, "excluded": 0, "failed": 0, "maxFup_certified": 0.0, "maxFmid": 0.0, "levels": []}
    cert_boxes = []
    for depth in range(maxdepth + 1):
        n = zc.size
        if n == 0:
            break
        Fup = np.empty(n)
        exc = np.empty(n, bool)
        Fm = np.empty(n)
        CH = 40000
        for i in range(0, n, CH):
            sl = slice(i, i + CH)
            Fup[sl], exc[sl], Fm[sl] = enclose_F(zc[sl], hz[sl], xc[sl], hx[sl], bc[sl], hb[sl])
        ok = (~exc) & (Fup < 2.0)
        stats["excluded"] += int(exc.sum())
        stats["certified"] += int(ok.sum())
        if ok.any():
            stats["maxFup_certified"] = max(stats["maxFup_certified"], float(Fup[ok].max()))
        live = ~exc
        if live.any():
            stats["maxFmid"] = max(stats["maxFmid"], float(Fm[live].max()))
        cert_boxes.append(np.stack([zc[ok], hz[ok], xc[ok], hx[ok], bc[ok], hb[ok]], 1))
        bad = (~exc) & (~ok)
        stats["levels"].append({"depth": depth, "boxes": int(n), "excluded": int(exc.sum()), "certified": int(ok.sum()),
                                "to_split": int(bad.sum())})
        print(json.dumps(stats["levels"][-1]), "maxFmid so far", stats["maxFmid"], flush=True)
        if bad.sum() > 3_000_000:
            print("too many boxes to split; abort", flush=True)
            maxdepth = depth
        if depth == maxdepth:
            stats["failed"] = int(bad.sum())
            if bad.any():
                j = np.argmax(np.where(bad, Fm, -np.inf))
                stats["worst_failed"] = [float(zc[j]), float(xc[j]), float(bc[j]), float(Fm[j]), float(Fup[j])]
            break
        zc, xc, bc, hz, hx, hb = zc[bad], xc[bad], bc[bad], hz[bad], hx[bad], hb[bad]
        # split in z and x (and beta every other level)
        sb = depth % 2 == 1
        sz = [-1, 1]
        nzc, nxc, nbc, nhz, nhx, nhb = [], [], [], [], [], []
        for dz in sz:
            for dx in sz:
                for db in (sz if sb else [0]):
                    nzc.append(zc + dz * hz / 2)
                    nxc.append(xc + dx * hx / 2)
                    nbc.append(bc + db * hb / 2)
                    nhz.append(hz / 2 * (1 + 1e-12))
                    nhx.append(hx / 2 * (1 + 1e-12))
                    nhb.append(hb / 2 * (1 + 1e-12) if sb else hb)
        zc, xc, bc = np.concatenate(nzc), np.concatenate(nxc), np.concatenate(nbc)
        hz, hx, hb = np.concatenate(nhz), np.concatenate(nhx), np.concatenate(nhb)
    return stats, np.concatenate(cert_boxes)


if __name__ == "__main__":
    stats, boxes = run()
    stats.update({"coef": COEF, "ZT": ZT, "LZ": LZ, "K": K, "beta": [BLO, BHI], "n_certified_boxes": int(len(boxes))})
    print(json.dumps(stats, indent=1))
    np.save(f"/tmp/cert_boxes_{BLO}_{BHI}.npy", boxes)

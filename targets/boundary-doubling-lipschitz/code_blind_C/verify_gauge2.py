"""Validated check that tan^2(theta_g) < 1 for the gauge G of design_gauge.py, psi = 0.3 + 0.5 cos 2x  (version 2).

Claim checked: for every beta in [BLO, BHI] and every (z,x) in the closure of S = {z > r psi(x)} with z <= ZT,
  F(z,x,beta) = (1+b^2 r^2) [1 + u^2 (1+b^2)/r^2 + r^2 v^2 - 2 b u + 2 b z u v] < 2,    u = G_x, v = G_z.
For z >= ZT, G = 0 and F = 1 + b^2 r^2 <= 1 + 1.15^2 (1 - ZT^2) < 2.  S lies in z > -0.2/sqrt(1.04) > -0.196117,
and everything is pi-periodic in x, so the boxes cover [-0.19615, ZT] x [0, 3.1416] x [BLO, BHI].

G = sum_l W_l(z) Q_l(x),  W_l = w(z) T_l(s(z)),  Q_l = sum_k a_lk cos 2kx + b_lk sin 2kx.
Per box [zc +- hz] x [xc +- hx] x [bc +- hb]:
  * u and v: second-order Taylor models at (zc, xc); the value, gradient and Hessian at the centre are computed as exact
    sums (so cancellations between the large coefficients are respected); the remainder uses global bounds of the third
    derivatives:  |Q_l^(m)| <= sum_k (2k)^m sqrt(a^2+b^2),  |W_l^(j)| <= sum_i C(j,i) sup|w^(i)| Markov(l,j-i) ds^(j-i);
  * F: mean value form in (u, v, z, beta); partial derivatives of F enclosed by naive interval arithmetic over the box;
  * exclusion: a box with sup(z - r psi(x)) < 0 does not meet the closure of S.
Rounding: every centre quantity carries an explicit a-priori error allowance (1e-13 relative to the sum of absolute values
of its terms, about 900 unit roundoffs), radii are inflated by 1e-12 relative, and the final bound by 1e-9.
Boxes are bisected along the coordinate with the largest contribution to the bound.
"""
import os
import sys
import json
import numpy as np
from math import comb

ZL = -0.2
COEF = sys.argv[1]
ZT, LZ, K = float(sys.argv[2]), int(sys.argv[3]), int(sys.argv[4])
BLO, BHI = float(sys.argv[5]), float(sys.argv[6])
NB = int(sys.argv[7]) if len(sys.argv) > 7 else 16
MAXDEPTH = int(sys.argv[8]) if len(sys.argv) > 8 else 30
c = np.loadtxt(COEF)
assert c.size == (LZ + 1) * K * 2
a = np.zeros((LZ + 1, K))
bb = np.zeros((LZ + 1, K))
for l in range(LZ + 1):
    for k in range(1, K + 1):
        a[l, k - 1] = c[(l * K + (k - 1)) * 2]
        bb[l, k - 1] = c[(l * K + (k - 1)) * 2 + 1]
kk = 2.0 * np.arange(1, K + 1)
D = ZT - ZL
ds = 2.0 / D
ZMIN = -0.19615
EPSR = float(os.environ.get("EPSR", "1e-13"))
FINAL_ABS = float(os.environ.get("FINAL_ABS", "1e-9"))

# global bounds
A = np.array([[(kk ** m * np.sqrt(a[l] ** 2 + bb[l] ** 2)).sum() for m in range(6)] for l in range(LZ + 1)])  # |Q_l^(m)|
Aerr = np.array([[EPSR * (kk ** m * (1 + kk * np.pi) * (np.abs(a[l]) + np.abs(bb[l]))).sum() for m in range(6)]
                 for l in range(LZ + 1)])


def markov(l, m):
    p = 1.0
    for j in range(m):
        p *= (l * l - j * j) / (2 * j + 1)
    return max(p, 0.0)


tz = (ZT - ZMIN) / D  # <= 1
wsup = [tz ** 3, 3 * tz ** 2 / D, 6 * tz / D ** 2, 6 / D ** 3, 0.0, 0.0]
Bsup = np.array([[sum(comb(j, i) * wsup[i] * markov(l, j - i) * ds ** (j - i) for i in range(j + 1)) for j in range(6)]
                 for l in range(LZ + 1)])  # sup |W_l^(j)| on [ZMIN, ZT]
Werr = EPSR * Bsup
# third-derivative bounds for u = sum W Q' and v = sum W' Q   (index: number of z-derivatives in a third derivative)
Mu = [float((Bsup[:, i] * A[:, 4 - i]).sum()) for i in range(4)]  # u: z^i x^(3-i)
Mv = [float((Bsup[:, 1 + i] * A[:, 3 - i]).sum()) for i in range(4)]  # v: z^i x^(3-i)
RREL = 1e-12


def wder(z):
    t = (ZT - z) / D
    return [t ** 3, -3 * t ** 2 / D, 6 * t / D ** 2, -6 / D ** 3 * np.ones_like(z)]


def cheb_ders(s, order):
    """T_n^{(i)}(s) for n <= LZ, i <= order; returns array (order+1, LZ+1, n)."""
    out = np.zeros((order + 1, LZ + 1) + s.shape)
    out[0, 0] = 1.0
    if LZ >= 1:
        out[0, 1] = s
        out[1, 1] = 1.0
    for n in range(2, LZ + 1):
        out[0, n] = 2 * s * out[0, n - 1] - out[0, n - 2]
        for i in range(1, order + 1):
            out[i, n] = 2 * i * out[i - 1, n - 1] + 2 * s * out[i, n - 1] - out[i, n - 2]
    return out


def W_ders(z):
    """W_l^{(j)}(z), j = 0..3: array (4, n, LZ+1)."""
    s = (2 * z - ZL - ZT) / D
    T = cheb_ders(s, 3)  # (4, L+1, n)
    w = wder(z)
    W = np.zeros((4, z.size, LZ + 1))
    for j in range(4):
        acc = 0.0
        for i in range(j + 1):
            acc = acc + comb(j, i) * w[i][None, :] * T[j - i] * ds ** (j - i)
        W[j] = acc.T
    return W


def Q_ders(x):
    """Q_l^{(m)}(x), m = 0..3: array (4, n, LZ+1)."""
    ang = np.outer(x, kk)
    C, S = np.cos(ang), np.sin(ang)
    Q = np.zeros((4, x.size, LZ + 1))
    Q[0] = C @ a.T + S @ bb.T
    Q[1] = (S * (-kk)) @ a.T + (C * kk) @ bb.T
    Q[2] = (C * (-kk ** 2)) @ a.T + (S * (-kk ** 2)) @ bb.T
    Q[3] = (S * kk ** 3) @ a.T + (C * (-kk ** 3)) @ bb.T
    return Q


def dot_err(X, Xe, Y, Ye):
    """sum_l X_l Y_l with an a-priori error bound; X, Y (n, L+1), Xe, Ye (L+1,) absolute errors of X, Y."""
    val = (X * Y).sum(1)
    err = (np.abs(X) * Ye[None] + Xe[None] * (np.abs(Y) + Ye[None])).sum(1) + EPSR * (np.abs(X * Y)).sum(1)
    return val, err


def taylor(f0, fz, fx, fzz, fzx, fxx, errs, M, hz, hx):
    """Range radius of f over the box from its second-order Taylor model; also the z- and x-parts of the radius."""
    R3z = (M[3] * hz ** 3 + 3 * M[2] * hz ** 2 * hx) / 6.0
    R3x = (3 * M[1] * hz * hx ** 2 + M[0] * hx ** 3) / 6.0
    rz = np.abs(fz) * hz + 0.5 * np.abs(fzz) * hz ** 2 + 0.5 * np.abs(fzx) * hz * hx + R3z
    rx = np.abs(fx) * hx + 0.5 * np.abs(fxx) * hx ** 2 + 0.5 * np.abs(fzx) * hz * hx + R3x
    e = sum(errs) * (1 + hz + hx + hz * hz + hz * hx + hx * hx)
    r = (rz + rx + e) * (1 + RREL) + 1e-15
    return r, rz, rx


def enclose(zc, hz, xc, hx, bc, hb):
    zlo, zhi = zc - hz, zc + hz
    rlo = np.sqrt(np.maximum(1 - np.maximum(zlo ** 2, zhi ** 2), 0)) * (1 - 1e-12)
    rhi = np.sqrt(1 - np.where(zlo * zhi <= 0, 0.0, np.minimum(zlo ** 2, zhi ** 2))) * (1 + 1e-12)
    cm = np.cos(2 * xc)
    cr = 2 * hx * np.abs(np.sin(2 * xc)) + 2 * hx * hx + 1e-12
    psilo, psihi = 0.3 + 0.5 * (cm - cr), 0.3 + 0.5 * (cm + cr)
    rpsi_lo = np.minimum.reduce([rlo * psilo, rlo * psihi, rhi * psilo, rhi * psihi])
    excluded = (zhi - rpsi_lo) < -1e-12
    W = W_ders(zc)
    Q = Q_ders(xc)
    Qe = Aerr[:, :4].T  # (4, L+1)
    We = Werr[:, :4].T
    # u = sum W Q'
    u, eu = dot_err(W[0], We[0], Q[1], Qe[1])
    uz, euz = dot_err(W[1], We[1], Q[1], Qe[1])
    ux, eux = dot_err(W[0], We[0], Q[2], Qe[2])
    uzz, euzz = dot_err(W[2], We[2], Q[1], Qe[1])
    uzx, euzx = dot_err(W[1], We[1], Q[2], Qe[2])
    uxx, euxx = dot_err(W[0], We[0], Q[3], Qe[3])
    # v = sum W' Q
    v, ev = dot_err(W[1], We[1], Q[0], Qe[0])
    vz, evz = dot_err(W[2], We[2], Q[0], Qe[0])
    vx, evx = dot_err(W[1], We[1], Q[1], Qe[1])
    vzz, evzz = dot_err(W[3], We[3], Q[0], Qe[0])
    vzx, evzx = dot_err(W[2], We[2], Q[1], Qe[1])
    vxx, evxx = dot_err(W[1], We[1], Q[2], Qe[2])
    ur, urz, urx = taylor(u, uz, ux, uzz, uzx, uxx, [eu, euz, eux, euzz, euzx, euxx], Mu, hz, hx)
    ur = ur + eu
    vr, vrz, vrx = taylor(v, vz, vx, vzz, vzx, vxx, [ev, evz, evx, evzz, evzx, evxx], Mv, hz, hx)
    vr = vr + ev

    def Fval(u_, v_, z_, b_):
        r2_ = 1 - z_ * z_
        return (1 + b_ * b_ * r2_) * (1 + u_ * u_ * (1 + b_ * b_) / r2_ + r2_ * v_ * v_ - 2 * b_ * u_ + 2 * b_ * z_ * u_ * v_)

    Fm = Fval(u, v, zc, bc)
    ulo, uhi = u - ur, u + ur
    vlo, vhi = v - vr, v + vr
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
    u2, v2, b2 = isq(ulo, uhi), isq(vlo, vhi), isq(blo, bhi)
    z_ = (zlo, zhi)
    one_b2 = (1 + b2[0], 1 + b2[1])
    alpha = (1 + b2[0] * r2lo, 1 + b2[1] * r2hi)
    bu = imul(blo, bhi, ulo, uhi)
    zv = imul(zlo, zhi, vlo, vhi)
    bracket = iadd((1.0, 1.0), imul(*imul(*u2, *one_b2), *inv_r2), imul(r2lo, r2hi, *v2),
                   (-2 * bu[1], -2 * bu[0]), imul(2 * bu[0], 2 * bu[1], *zv))
    t1 = imul(*imul(2 * ulo, 2 * uhi, *one_b2), *inv_r2)
    bzv = imul(blo, bhi, *zv)
    dFu = imul(*alpha, *iadd(t1, (-2 * bhi, -2 * blo), (2 * bzv[0], 2 * bzv[1])))
    bz = imul(blo, bhi, *z_)
    dFv = imul(*alpha, *iadd(imul(2 * r2lo, 2 * r2hi, vlo, vhi), imul(2 * bz[0], 2 * bz[1], ulo, uhi)))
    inv_r4 = (inv_r2[0] ** 2, inv_r2[1] ** 2)
    e1 = imul(*imul(*imul(2 * zlo, 2 * zhi, *u2), *one_b2), *inv_r4)
    e2 = imul(-2 * zhi, -2 * zlo, *v2)
    e3 = imul(2 * bu[0], 2 * bu[1], vlo, vhi)
    dFz = iadd(imul(*imul(-2 * b2[1], -2 * b2[0], *z_), *bracket), imul(*alpha, *iadd(e1, e2, e3)))
    f1 = imul(*imul(2 * blo, 2 * bhi, *u2), *inv_r2)
    zuv = imul(*z_, *imul(ulo, uhi, vlo, vhi))
    dFb = iadd(imul(*imul(2 * blo, 2 * bhi, r2lo, r2hi), *bracket),
               imul(*alpha, *iadd(f1, (-2 * uhi, -2 * ulo), (2 * zuv[0], 2 * zuv[1]))))
    amax = lambda I: np.maximum(np.abs(I[0]), np.abs(I[1]))
    Au, Av, Az, Ab = amax(dFu), amax(dFv), amax(dFz), amax(dFb)
    Fup = (Fm + Au * ur + Av * vr + Az * hz + Ab * hb) * (1 + 1e-12) + FINAL_ABS
    cz = Au * urz + Av * vrz + Az * hz
    cx = Au * urx + Av * vrx
    cb = Ab * hb
    return Fup, excluded, Fm, np.argmax(np.stack([cz, cx, cb]), 0)


def run():
    nz0, nx0 = 48, 96
    zs = np.linspace(ZMIN, ZT, nz0 + 1)
    xs = np.linspace(0.0, 3.1416, nx0 + 1)
    bs = np.linspace(BLO, BHI, NB + 1)
    Z, X, B = np.meshgrid(0.5 * (zs[1:] + zs[:-1]), 0.5 * (xs[1:] + xs[:-1]), 0.5 * (bs[1:] + bs[:-1]), indexing="ij")
    zc, xc, bc = Z.ravel(), X.ravel(), B.ravel()
    hz = np.full_like(zc, 0.5 * (zs[1] - zs[0]) * (1 + 1e-12))
    hx = np.full_like(xc, 0.5 * (xs[1] - xs[0]) * (1 + 1e-12))
    hb = np.full_like(bc, 0.5 * (bs[1] - bs[0]) * (1 + 1e-12))
    st = {"certified": 0, "excluded": 0, "failed": 0, "maxFup_certified": 0.0, "maxFmid": 0.0, "min_hz": 1.0,
          "min_hx": 1.0, "min_hb": 1.0, "levels": []}
    for depth in range(MAXDEPTH + 1):
        n = zc.size
        if n == 0:
            break
        Fup, exc, Fm, dirn = np.empty(n), np.empty(n, bool), np.empty(n), np.empty(n, int)
        CH = 20000
        for i in range(0, n, CH):
            sl = slice(i, i + CH)
            Fup[sl], exc[sl], Fm[sl], dirn[sl] = enclose(zc[sl], hz[sl], xc[sl], hx[sl], bc[sl], hb[sl])
        ok = (~exc) & (Fup < 2.0)
        st["excluded"] += int(exc.sum())
        st["certified"] += int(ok.sum())
        if ok.any():
            st["maxFup_certified"] = max(st["maxFup_certified"], float(Fup[ok].max()))
            st["min_hz"] = min(st["min_hz"], float(hz[ok].min()))
            st["min_hx"] = min(st["min_hx"], float(hx[ok].min()))
            st["min_hb"] = min(st["min_hb"], float(hb[ok].min()))
        if (~exc).any():
            st["maxFmid"] = max(st["maxFmid"], float(Fm[~exc].max()))
        bad = (~exc) & (~ok)
        lev = {"depth": depth, "boxes": int(n), "excluded": int(exc.sum()), "certified": int(ok.sum()),
               "to_split": int(bad.sum())}
        st["levels"].append(lev)
        print(json.dumps(lev), "maxFmid", round(st["maxFmid"], 6), flush=True)
        if bad.sum() > 4_000_000 or depth == MAXDEPTH:
            st["failed"] = int(bad.sum())
            if bad.any():
                j = np.argmax(np.where(bad, Fm, -np.inf))
                st["worst_failed"] = [float(zc[j]), float(xc[j]), float(bc[j]), float(Fm[j]), float(Fup[j])]
            break
        zc, xc, bc, hz, hx, hb, dirn = zc[bad], xc[bad], bc[bad], hz[bad], hx[bad], hb[bad], dirn[bad]
        nz, nx, nb_, nhz, nhx, nhb = [], [], [], [], [], []
        for sgn in (-1, 1):
            mz, mx, mb = dirn == 0, dirn == 1, dirn == 2
            nz.append(zc + sgn * np.where(mz, hz / 2, 0))
            nx.append(xc + sgn * np.where(mx, hx / 2, 0))
            nb_.append(bc + sgn * np.where(mb, hb / 2, 0))
            nhz.append(np.where(mz, hz / 2 * (1 + 1e-12), hz))
            nhx.append(np.where(mx, hx / 2 * (1 + 1e-12), hx))
            nhb.append(np.where(mb, hb / 2 * (1 + 1e-12), hb))
        zc, xc, bc = np.concatenate(nz), np.concatenate(nx), np.concatenate(nb_)
        hz, hx, hb = np.concatenate(nhz), np.concatenate(nhx), np.concatenate(nhb)
    return st


if __name__ == "__main__":
    st = run()
    st.update({"coef": COEF, "ZT": ZT, "LZ": LZ, "K": K, "beta": [BLO, BHI], "NB": NB, "EPSR": EPSR, "FINAL_ABS": FINAL_ABS,
               "third_derivative_bounds_u": Mu, "third_derivative_bounds_v": Mv,
               "F_for_z_ge_ZT_max": 1 + BHI ** 2 * (1 - ZT ** 2)})
    st["CERTIFIED"] = bool(st["failed"] == 0 and st["F_for_z_ge_ZT_max"] < 2)
    print(json.dumps(st, indent=1))

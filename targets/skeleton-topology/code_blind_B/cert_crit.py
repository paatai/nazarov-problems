"""Part A (rigorous): all zeros of g and all critical points of U_g in the rectangle R.

Method: own disk arithmetic (diskarith.py) for polynomial enclosures; mpmath.iv for the final small Krawczyk
inclusion tests.  Critical points of U_g = zeros of G(z) = g'(z) - conj(z) g(z) (at a zero a of g, G(a) = g'(a) != 0
for simple zeros, so zeros of g are never zeros of G once they are certified simple).
  * zero exclusion on a square:  0 not in the disk Horner enclosure of g over the circumscribed disk;
  * critical-point exclusion:     |G(z0)| > rho (sup|A| + sup|g|), A = dG/dz = g'' - conj(z) g', dG/dzbar = -g
                                  (mean value inequality, ||DG|| <= |A| + |B|);
  * zeros of g: complex Krawczyk  K = z0 - g(z0)/g'(z0) + (1 - g'(X)/g'(z0))(X - z0) inside int X;
  * critical points: real 2x2 Krawczyk for G with J = [dG/dx, dG/dy], dG/dx = A + B, dG/dy = i(A - B), B = -g;
    type from |w| = |L'| on the box (centered form w(z0) + rho*sup|w'|): |w|<1 max, |w|>1 saddle.
Output: crit_zero_list.txt
"""
import numpy as np, mpmath as mp, sys, time, json
from diskarith import D, fields, horner, load_coeffs, mul, sub, add, conj, mulc, U as UNIT
iv = mp.iv
iv.prec = 53
C = load_coeffs('../code_B/g125_coeffs.txt')
R = (2.5, 8.5, -2.4, 2.4)            # x0, x1, y0, y1
SQ2 = np.sqrt(2.0) * (1 + 1e-15)


def ivr(c, r):   # real interval [c - r, c + r] with exact float inputs
    return iv.mpf(float(c)) + iv.mpf([-float(r), float(r)])


# ---------- approximate points (floating point Newton; only used as centers) ----------
def approx_points():
    def hor(c, z):
        p = np.zeros_like(z, dtype=complex) + c[-1]
        for k in range(len(c) - 2, -1, -1):
            p = p * z + c[k]
        return p
    C1 = C[1:] * np.arange(1, len(C)); C2 = C1[1:] * np.arange(1, len(C1))
    xs = np.linspace(R[0] - 0.3, R[1] + 0.3, 140); ys = np.linspace(R[2] - 0.3, R[3] + 0.3, 120)
    Z0 = (xs[:, None] + 1j * ys[None, :]).ravel()
    # zeros of g
    z = Z0.copy()
    with np.errstate(all='ignore'):
        for _ in range(60):
            z = z - hor(C, z) / hor(C1, z)
        ok = np.isfinite(z) & (np.abs(hor(C, z) / hor(C1, z)) < 1e-12)
    zeros = []
    for q in z[ok]:
        if R[0] - 0.2 < q.real < R[1] + 0.2 and R[2] - 0.2 < q.imag < R[3] + 0.2 and all(abs(q - p) > 1e-6 for p in zeros):
            zeros.append(q)
    # critical points: Newton on Y = conj(L) - z ;  dY = conj(w) conj(dz) - dz
    z = Z0.copy()
    with np.errstate(all='ignore'):
        for _ in range(80):
            g0, g1, g2 = hor(C, z), hor(C1, z), hor(C2, z)
            Lz = g1 / g0; w = g2 / g0 - Lz ** 2; F = np.conj(Lz) - z
            z = z + (F + np.conj(w) * np.conj(F)) / (1 - np.abs(w) ** 2)
        g0, g1 = hor(C, z), hor(C1, z)
        ok = np.isfinite(z) & (np.abs(np.conj(g1 / g0) - z) < 1e-10)
    crit = []
    for q in z[ok]:
        if R[0] - 0.2 < q.real < R[1] + 0.2 and R[2] - 0.2 < q.imag < R[3] + 0.2 and all(abs(q - p) > 1e-6 for p in crit):
            crit.append(q)
    # symmetrize real points exactly (real coefficients)
    zeros = [complex(q.real, 0.0) if abs(q.imag) < 1e-9 else q for q in zeros]
    crit = [complex(q.real, 0.0) if abs(q.imag) < 1e-9 else q for q in crit]
    return zeros, crit


# ---------- Krawczyk for zeros of g (complex, disk X = D(z0, rho)) ----------
def krawczyk_zero(z0, rho):
    P0 = horner(C, D(np.array([z0])), 1)
    PX = horner(C, D(np.array([z0]), np.array([rho])), 1)
    g0 = P0[0]; d0 = P0[1]; dX = PX[1]
    # newton step and contraction with mpmath iv (complex as pairs)
    def ivc(X):
        return (ivr(X.c[0].real, X.r[0]), ivr(X.c[0].imag, X.r[0]))
    gr, gi = ivc(g0); dr, di = ivc(d0); Xr, Xi = ivc(dX)
    den = dr * dr + di * di
    # g0/d0
    qr = (gr * dr + gi * di) / den; qi = (gi * dr - gr * di) / den
    # 1 - dX/d0
    er = 1 - (Xr * dr + Xi * di) / den; ei = -((Xi * dr - Xr * di) / den)
    def mag(x):   # interval upper-bound magnitude as a point interval
        return iv.mpf(max(abs(float(x.a)), abs(float(x.b))))
    absq = iv.sqrt(mag(qr) ** 2 + mag(qi) ** 2); abse = iv.sqrt(mag(er) ** 2 + mag(ei) ** 2)
    lhs = absq + abse * rho
    ok = bool(lhs.b < rho) and bool(den.a > 0)
    return ok, float(lhs.b)


# ---------- Krawczyk for critical points (real 2x2, square X = z0 + [-rho,rho]^2) ----------
def krawczyk_crit(z0, rho):
    P0 = fields(C, D(np.array([z0])))
    G0 = P0['G']
    Pd = horner(C, D(np.array([z0]), np.array([rho * SQ2])), 2)
    gX, g1X, g2X = Pd[0], Pd[1], mulc(Pd[2], 2.0)
    ZX = D(np.array([z0]), np.array([rho * SQ2]))
    A = sub(g2X, mul(conj(ZX), g1X)); B = mulc(gX, -1.0)
    Px = add(A, B); Py = mulc(sub(A, B), 1j)
    J = [[ivr(Px.c[0].real, Px.r[0]), ivr(Py.c[0].real, Py.r[0])],
         [ivr(Px.c[0].imag, Px.r[0]), ivr(Py.c[0].imag, Py.r[0])]]
    Jc = np.array([[Px.c[0].real, Py.c[0].real], [Px.c[0].imag, Py.c[0].imag]])
    M = np.linalg.inv(Jc)
    Mi = [[iv.mpf(float(M[i, j])) for j in range(2)] for i in range(2)]
    Gv = [ivr(G0.c[0].real, G0.r[0]), ivr(G0.c[0].imag, G0.r[0])]
    ok = True; worst = 0.0
    for k in range(2):
        val = -(Mi[k][0] * Gv[0] + Mi[k][1] * Gv[1])
        for j in range(2):
            e = (1 if k == j else 0) - (Mi[k][0] * J[0][j] + Mi[k][1] * J[1][j])
            val = val + e * iv.mpf([-rho, rho])
        hi = max(abs(val.a), abs(val.b))
        worst = max(worst, float(hi))
        if not hi < rho:
            ok = False
    # determinant sign of J over X (orientation; saddle <=> det>0)
    det = J[0][0] * J[1][1] - J[0][1] * J[1][0]
    # type via |w| on X:  w(p) in w(z0) + rho*sqrt2*sup|w'|
    PX = fields(C, D(np.array([z0]), np.array([rho * SQ2])), need_wp=True)
    wp_sup = PX['wp'].absup()[0]
    w0 = P0['w']
    wr = w0.r[0] + rho * SQ2 * wp_sup
    aw = abs(complex(w0.c[0]))
    absw_lo = aw * (1 - 4 * UNIT) - wr * (1 + 1e-12)
    absw_hi = aw * (1 + 4 * UNIT) + wr * (1 + 1e-12)
    typ = 'saddle' if absw_lo > 1 else ('max' if absw_hi < 1 else '??')
    return ok, worst, typ, (absw_lo, absw_hi), (float(det.a), float(det.b))


def main():
    t0 = time.time()
    zeros, crit = approx_points()
    print('approx zeros: %d, approx critical points: %d (in enlarged R)' % (len(zeros), len(crit)))
    zcert = []
    for z0 in zeros:
        for rho in (0.05, 0.02, 0.01, 0.005, 0.002):
            ok, lhs = krawczyk_zero(z0, rho)
            if ok:
                zcert.append((z0, rho)); break
        else:
            print('ZERO KRAWCZYK FAILED at', z0); sys.exit(1)
    ccert = []
    for z0 in crit:
        for rho in (0.02, 0.01, 0.005, 0.002, 0.001, 5e-4, 2e-4, 1e-4, 5e-5):
            ok, worst, typ, aw, det = krawczyk_crit(z0, rho)
            if ok and typ != '??':
                ccert.append((z0, rho, typ, aw, det)); break
        else:
            print('CRIT KRAWCZYK FAILED at', z0); sys.exit(1)
    # disjointness of certified boxes (distinct points)
    for i in range(len(zcert)):
        for j in range(i):
            assert abs(zcert[i][0] - zcert[j][0]) > zcert[i][1] + zcert[j][1]
    for i in range(len(ccert)):
        for j in range(i):
            a, b = ccert[i], ccert[j]
            assert abs(a[0].real - b[0].real) > a[1] + b[1] or abs(a[0].imag - b[0].imag) > a[1] + b[1]
    print('certified: %d zeros, %d critical points (Krawczyk)  [%.1fs]' % (len(zcert), len(ccert), time.time() - t0))

    # ---------- subdivision of R ----------
    def in_zero_disk(x, y, h):   # square inside some certified zero disk
        res = np.zeros(len(x), bool)
        for (z0, rho) in zcert:
            far = np.hypot(np.abs(x - z0.real) + h, np.abs(y - z0.imag) + h) * (1 + 1e-12)
            res |= far < rho
        return res

    def in_crit_box(x, y, h):
        res = np.zeros(len(x), bool)
        for (z0, rho, *_r) in ccert:
            res |= ((np.abs(x - z0.real) + h) * (1 + 1e-12) < rho) & ((np.abs(y - z0.imag) + h) * (1 + 1e-12) < rho)
        return res

    h0 = 0.05
    nx = int(round((R[1] - R[0]) / (2 * h0))); ny = int(round((R[3] - R[2]) / (2 * h0)))
    xs = R[0] + h0 * (2 * np.arange(nx) + 1); ys = R[2] + h0 * (2 * np.arange(ny) + 1)
    X, Yc = np.meshgrid(xs, ys); x = X.ravel(); y = Yc.ravel()
    needg = np.ones(len(x), bool); needG = np.ones(len(x), bool)
    h = h0; level = 0; nsq = 0; nsq_tot = 0
    while len(x):
        nsq_tot += len(x)
        z0 = x + 1j * y
        rho = h * SQ2
        Pp = fields(C, D(z0))
        Pd = horner(C, D(z0, np.full(len(z0), rho)), 2)
        gX = Pd[0]
        clear_g = gX.excludes0() | ~needg
        ZX = D(z0, np.full(len(z0), rho))
        A = sub(mulc(Pd[2], 2.0), mul(conj(ZX), Pd[1]))
        bound = (A.absup() + gX.absup()) * rho * (1 + 1e-12)
        clear_G = (Pp['G'].abslo() > bound) | ~needG
        cov_g = clear_g | in_zero_disk(x, y, h)
        cov_G = clear_G | in_crit_box(x, y, h)
        bad = ~(cov_g & cov_G)
        print('level %d h=%.2e squares=%d unresolved=%d' % (level, h, len(x), bad.sum())); sys.stdout.flush()
        if not bad.any():
            break
        if h < 2e-5:
            print('SUBDIVISION FAILED near', z0[bad][:10]); sys.exit(1)
        x, y = x[bad], y[bad]
        ng, nG = ~cov_g[bad], ~cov_G[bad]
        h = h / 2
        x = np.concatenate([x - h, x + h, x - h, x + h]); y = np.concatenate([y - h, y - h, y + h, y + h])
        needg = np.concatenate([ng] * 4); needG = np.concatenate([nG] * 4)
        level += 1
    print('subdivision complete: %d squares processed  [%.1fs]' % (nsq_tot, time.time() - t0))
    with open('crit_zero_list.txt', 'w') as f:
        f.write('# Part A certificate (rigorous). Region R = [%g,%g] x [%g,%g].\n' % R)
        f.write('# All zeros of g in R lie in the disks below (each contains exactly one simple zero);\n')
        f.write('# all critical points of U_g in R lie in the squares below (each contains exactly one, with the type shown).\n')
        f.write('# A disk/square may stick out of R; points listed whose center is outside R are marked out.\n')
        for (z0, rho) in sorted(zcert, key=lambda t: (t[0].real, t[0].imag)):
            inside = R[0] <= z0.real <= R[1] and R[2] <= z0.imag <= R[3]
            f.write('ZERO %.17g %.17g disk_radius %.3g %s\n' % (z0.real, z0.imag, rho, 'in' if inside else 'out'))
        for (z0, rho, typ, aw, det) in sorted(ccert, key=lambda t: (t[0].real, t[0].imag)):
            inside = R[0] <= z0.real <= R[1] and R[2] <= z0.imag <= R[3]
            f.write('CRIT %.17g %.17g half_side %.3g %s |w| in [%.6f, %.6f] detJ in [%.3e, %.3e] %s\n' % (z0.real, z0.imag, rho, typ, aw[0], aw[1], det[0], det[1], 'in' if inside else 'out'))
    print(open('crit_zero_list.txt').read())
    print('total time %.1fs' % (time.time() - t0))


if __name__ == '__main__':
    main()

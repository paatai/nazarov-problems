"""Morse-Smale structure of U(z) = log|f(z)| - |z|^2/2, f = Gaussian entire function.

Representation: on the unit lattice w in Z[i], |w| <= Rp, we store the first DT Taylor coefficients of the
shifted GEF   f~_w(z) = f(w+z) exp(-z conj(w) - |w|^2/2)   (again a GEF in law).  For p = w+z,
U(p) = log|f~_w(z)| - |z|^2/2 exactly, grad U(p) = conj(f~_w'(z)/f~_w(z)) - z (grad U as the complex number
U_x + i U_y), and (f'/f)'(p) = (f~_w'/f~_w)'(z).  A point p is always handled in the patch of its nearest
lattice point, so |z| <= 1/sqrt(2).

Critical points: F(z) = f'(z) - conj(z) f(z) = 0;  det Hess U = 1 - |h'|^2, h = f'/f; saddle iff |h'| > 1.
With h'(s) = |h'| e^{i alpha}: Hess U has eigenvalue -1-|h'| (< 0) on i e^{-i alpha/2} and -1+|h'| on
e^{-i alpha/2}.  Descending separatrices (U decreasing away from s, unstable manifold of the flow -grad U)
leave along the NEGATIVE-eigenvalue direction +-i e^{-i alpha/2}; ascending ones along +-e^{-i alpha/2}.
"""
import os
import sys

os.environ.setdefault("NUMBA_CACHE_DIR", "/tmp/numba_cache_gefms")
sys.dont_write_bytecode = True

import math
import cmath
import numpy as np
import numba as nb

DT = 36      # Taylor coefficients kept per patch
NF = 64      # sample points on the patch circle (DFT length)
RHO = 1.5    # radius of the patch sampling circle


def trunc_K(rmax, logtol=-52.0):
    """Number of series coefficients so that every omitted term is < e^logtol times the peak term on |z|=rmax."""
    lam = rmax * rmax
    kp = int(lam)
    lp = 0.5 * (kp * math.log(lam) - lam - math.lgamma(kp + 1))
    k = kp
    while 0.5 * (k * math.log(lam) - lam - math.lgamma(k + 1)) - lp > logtol:
        k += 1
    return k + 1


def sample_xi(seed, K):
    """xi_k iid standard complex Gaussian (E|xi|^2 = 1); prefix-consistent in K."""
    rng = np.random.default_rng(seed)
    x = rng.standard_normal(2 * K)
    return (x[0::2] + 1j * x[1::2]) / math.sqrt(2.0)


# ----------------------------------------------------------------------------------------------------------
# series evaluation and patches
# ----------------------------------------------------------------------------------------------------------
@nb.njit(cache=True)
def _clog1p(u):
    x = u.real
    y = u.imag
    return complex(0.5 * math.log1p(2.0 * x + x * x + y * y), math.atan2(y, 1.0 + x))


@nb.njit(cache=True)
def shifted_value(xi, sq, w, z):
    """f~_w(z) = f(w+z) exp(-z conj(w) - |w|^2/2) for a lattice point w (|z/w| < 1 if w != 0).
    The dominant term k0 = round(|w|^2) is computed in log form, the others by recurrence; the point-dependent
    part of the exponent, k0 log(1+z/w) - z conj(w), is O(|z|^2) so it is computed with ~1e-14 absolute error.
    Returns (value, flag); flag = 1 if the coefficient list ran out before the terms became negligible."""
    K = xi.shape[0]
    p = w + z
    aw2 = w.real * w.real + w.imag * w.imag
    k0 = int(math.floor(aw2 + 0.5))
    if k0 == 0:
        s = xi[0]
        t = 1.0 + 0.0j
        for k in range(1, K):
            t = t * z / sq[k]
            s += xi[k] * t
            if k > 4 and (t.real * t.real + t.imag * t.imag) < 1e-48:
                return s, 0
        return s, 1
    lt = (k0 * cmath.log(w) - 0.5 * math.lgamma(k0 + 1.0) - 0.5 * aw2) + (k0 * _clog1p(z / w) - z * w.conjugate())
    t0 = cmath.exp(lt)
    s = xi[k0] * t0
    r2 = p.real * p.real + p.imag * p.imag
    tmax = t0.real * t0.real + t0.imag * t0.imag
    flag = 0
    t = t0
    k = k0
    while True:
        k += 1
        if k >= K:
            flag = 1
            break
        t = t * p / sq[k]
        s += xi[k] * t
        at = t.real * t.real + t.imag * t.imag
        if at > tmax:
            tmax = at
        if k > r2 and at < 1e-44 * tmax:
            break
    t = t0
    k = k0
    while k > 0:
        t = t * sq[k] / p
        k -= 1
        s += xi[k] * t
        at = t.real * t.real + t.imag * t.imag
        if at > tmax:
            tmax = at
        if k < r2 and at < 1e-44 * tmax:
            break
    return s, flag


@nb.njit(cache=True)
def build_patches(xi, L, Rp):
    """Taylor coefficients B[i,j,:] of f~_w, w = (i-L) + i(j-L), for |w| <= Rp (DFT on the circle |z| = RHO)."""
    n = 2 * L + 1
    B = np.zeros((n, n, DT), np.complex128)
    valid = np.zeros((n, n), np.bool_)
    K = xi.shape[0]
    sq = np.sqrt(np.arange(K).astype(np.float64))
    zs = np.empty(NF, np.complex128)
    tw = np.empty((DT, NF), np.complex128)
    for j in range(NF):
        zs[j] = RHO * cmath.exp(2j * math.pi * j / NF)
    for m in range(DT):
        for j in range(NF):
            tw[m, j] = cmath.exp(-2j * math.pi * ((m * j) % NF) / NF)
    vals = np.empty(NF, np.complex128)
    nflag = 0
    for i in range(n):
        for j in range(n):
            wr = i - L
            wi = j - L
            if wr * wr + wi * wi > Rp * Rp:
                continue
            valid[i, j] = True
            if wr == 0 and wi == 0:
                for m in range(DT):
                    B[i, j, m] = xi[m] * math.exp(-0.5 * math.lgamma(m + 1.0))
                continue
            w = complex(wr, wi)
            for jj in range(NF):
                v, fl = shifted_value(xi, sq, w, zs[jj])
                vals[jj] = v
                nflag += fl
            for m in range(DT):
                acc = 0j
                for jj in range(NF):
                    acc += vals[jj] * tw[m, jj]
                B[i, j, m] = acc / (NF * RHO ** m)
    return B, valid, nflag


@nb.njit(cache=True)
def locate(p, L, n):
    wr = math.floor(p.real + 0.5)
    wi = math.floor(p.imag + 0.5)
    i = int(wr) + L
    j = int(wi) + L
    if i < 0:
        i = 0
    if i > n - 1:
        i = n - 1
    if j < 0:
        j = 0
    if j > n - 1:
        j = n - 1
    return i, j, p - complex(i - L, j - L)


@nb.njit(cache=True)
def peval2(c, z):
    P = c[DT - 1]
    dP = 0j
    for m in range(DT - 2, -1, -1):
        dP = dP * z + P
        P = P * z + c[m]
    return P, dP


@nb.njit(cache=True)
def peval3(c, z):
    P = c[DT - 1]
    dP = 0j
    ddP = 0j
    for m in range(DT - 2, -1, -1):
        ddP = ddP * z + dP
        dP = dP * z + P
        P = P * z + c[m]
    return P, dP, 2.0 * ddP


@nb.njit(cache=True)
def gradU(p, B, L):
    n = B.shape[0]
    i, j, z = locate(p, L, n)
    P, dP = peval2(B[i, j], z)
    return (dP / P).conjugate() - z


@nb.njit(cache=True)
def Uval(p, B, L):
    n = B.shape[0]
    i, j, z = locate(p, L, n)
    P, dP = peval2(B[i, j], z)
    return math.log(abs(P)) - 0.5 * (z.real * z.real + z.imag * z.imag)


@nb.njit(cache=True)
def hprime(p, B, L):
    """(f'/f)'(p) and det Hess U(p) = 1 - |h'|^2."""
    n = B.shape[0]
    i, j, z = locate(p, L, n)
    P, dP, ddP = peval3(B[i, j], z)
    r = dP / P
    hp = ddP / P - r * r
    return hp, 1.0 - (hp.real * hp.real + hp.imag * hp.imag)


@nb.njit(cache=True)
def Uval_many(ps, B, L):
    out = np.empty(ps.shape[0])
    for k in range(ps.shape[0]):
        out[k] = Uval(ps[k], B, L)
    return out


@nb.njit(cache=True)
def gradU_many(ps, B, L):
    out = np.empty(ps.shape[0], np.complex128)
    for k in range(ps.shape[0]):
        out[k] = gradU(ps[k], B, L)
    return out


# ----------------------------------------------------------------------------------------------------------
# zeros
# ----------------------------------------------------------------------------------------------------------
@nb.njit(cache=True)
def find_zeros(B, valid, L, degz, sc, ext):
    """Zeros of f in every valid cell: eigenvalues of the companion matrix of the degree-degz truncation
    (variable u = z/sc), Newton-polished with all DT coefficients; keep roots with |Re z|,|Im z| <= ext."""
    n = 2 * L + 1
    out = np.empty(8 * n * n, np.complex128)
    cnt = 0
    a = np.empty(degz + 1, np.complex128)
    for i in range(n):
        for j in range(n):
            if not valid[i, j]:
                continue
            c = B[i, j]
            amax = 0.0
            for m in range(degz + 1):
                a[m] = c[m] * sc ** m
                if abs(a[m]) > amax:
                    amax = abs(a[m])
            d = degz
            while d > 1 and abs(a[d]) < 1e-8 * amax:
                d -= 1
            C = np.zeros((d, d), np.complex128)
            for k in range(d - 1):
                C[k + 1, k] = 1.0
            for k in range(d):
                C[k, d - 1] = -a[k] / a[d]
            ev = np.linalg.eigvals(C)
            for e in ev:
                z = e * sc
                if abs(z.real) > ext + 0.05 or abs(z.imag) > ext + 0.05:
                    continue
                for it in range(10):
                    P, dP = peval2(c, z)
                    dz = P / dP
                    z = z - dz
                    if abs(dz) < 1e-15:
                        break
                if abs(z.real) <= ext and abs(z.imag) <= ext:
                    out[cnt] = z + complex(i - L, j - L)
                    cnt += 1
    return out[:cnt]


# ----------------------------------------------------------------------------------------------------------
# critical points
# ----------------------------------------------------------------------------------------------------------
@nb.njit(cache=True)
def newton_crit(c, z0, box):
    """Newton for F(z) = P'(z) - conj(z) P(z) = 0 as a real 2D system (local patch coordinates)."""
    z = z0
    for it in range(80):
        P, dP, ddP = peval3(c, z)
        zc = z.conjugate()
        F = dP - zc * P
        a = ddP - zc * dP
        den = (a.real * a.real + a.imag * a.imag) - (P.real * P.real + P.imag * P.imag)
        if den == 0.0:
            return z, False
        dz = (-a.conjugate() * F - P * F.conjugate()) / den
        adz = abs(dz)
        if not (adz < 1e300):
            return z, False
        if adz > 0.25:
            dz = dz * (0.25 / adz)
        z = z + dz
        if abs(z.real) > box or abs(z.imag) > box:
            return z, False
        if adz < 1e-14:
            # one extra step for full accuracy
            P, dP, ddP = peval3(c, z)
            zc = z.conjugate()
            F = dP - zc * P
            a = ddP - zc * dP
            den = (a.real * a.real + a.imag * a.imag) - (P.real * P.real + P.imag * P.imag)
            if den != 0.0:
                z = z + (-a.conjugate() * F - P * F.conjugate()) / den
            return z, True
    return z, False


@nb.njit(cache=True)
def find_crit(B, valid, L, G, ext):
    """Critical points: Newton from a G x G grid of starts in every valid cell; keep converged roots with
    |Re z|,|Im z| <= ext in local coordinates (duplicates removed later)."""
    n = 2 * L + 1
    out = np.empty(4 * G * G * n * n // 4 + 16, np.complex128)
    cnt = 0
    loc = np.empty(G * G, np.complex128)
    for i in range(n):
        for j in range(n):
            if not valid[i, j]:
                continue
            c = B[i, j]
            w = complex(i - L, j - L)
            nl = 0
            for gi in range(G):
                for gj in range(G):
                    z0 = complex(-0.5 + (gi + 0.5) / G, -0.5 + (gj + 0.5) / G)
                    z, ok = newton_crit(c, z0, 1.0)
                    if not ok:
                        continue
                    if abs(z.real) > ext or abs(z.imag) > ext:
                        continue
                    dup = False
                    for q in range(nl):
                        if abs(loc[q] - z) < 1e-9:
                            dup = True
                            break
                    if not dup:
                        loc[nl] = z
                        nl += 1
            for q in range(nl):
                if cnt < out.shape[0]:
                    out[cnt] = loc[q] + w
                    cnt += 1
    return out[:cnt]


@nb.njit(cache=True)
def crit_refine_cell(B, L, i, j, G, ext):
    """Dense Newton search in one cell."""
    c = B[i, j]
    w = complex(i - L, j - L)
    out = np.empty(G * G, np.complex128)
    nl = 0
    for gi in range(G):
        for gj in range(G):
            z0 = complex(-0.5 + (gi + 0.5) / G, -0.5 + (gj + 0.5) / G)
            z, ok = newton_crit(c, z0, 1.0)
            if not ok:
                continue
            if abs(z.real) > ext or abs(z.imag) > ext:
                continue
            dup = False
            for q in range(nl):
                if abs(out[q] - (z + w)) < 1e-9:
                    dup = True
                    break
            if not dup:
                out[nl] = z + w
                nl += 1
    return out[:nl]


@nb.njit(cache=True)
def partner_search(B, L, p0, radii, nang):
    """Newton starts on small circles around a near-degenerate critical point p0 (finds a close partner)."""
    n = B.shape[0]
    i, j, z00 = locate(p0, L, n)
    c = B[i, j]
    w = complex(i - L, j - L)
    out = np.empty(radii.shape[0] * nang, np.complex128)
    nl = 0
    for r in radii:
        for k in range(nang):
            z0 = z00 + r * cmath.exp(2j * math.pi * (k + 0.5) / nang)
            z, ok = newton_crit(c, z0, 1.2)
            if ok:
                out[nl] = z + w
                nl += 1
    return out[:nl]


@nb.njit(cache=True)
def _cellfun(c, z, which):
    P, dP = peval2(c, z)
    if which == 0:
        return P
    return dP - z.conjugate() * P


@nb.njit(cache=True)
def winding_cell(c, which, nside):
    """Winding number of P (which=0) or of F = P' - conj(z) P (which=1) along the boundary of the unit cell
    [-1/2,1/2]^2 (adaptive refinement keeps phase increments below 0.5 rad)."""
    corners = np.empty(4, np.complex128)
    corners[0] = complex(-0.5, -0.5)
    corners[1] = complex(0.5, -0.5)
    corners[2] = complex(0.5, 0.5)
    corners[3] = complex(-0.5, 0.5)
    total = 0.0
    st0 = np.empty(256)
    st1 = np.empty(256)
    for s in range(4):
        za = corners[s]
        zb = corners[(s + 1) % 4]
        for k in range(nside):
            st0[0] = k / nside
            st1[0] = (k + 1) / nside
            sp = 1
            while sp > 0:
                sp -= 1
                u0 = st0[sp]
                u1 = st1[sp]
                v0 = _cellfun(c, za + (zb - za) * u0, which)
                v1 = _cellfun(c, za + (zb - za) * u1, which)
                dphi = cmath.phase(v1 / v0)
                if abs(dphi) > 0.5 and (u1 - u0) > 1e-10 and sp < 250:
                    um = 0.5 * (u0 + u1)
                    st0[sp] = um
                    st1[sp] = u1
                    sp += 1
                    st0[sp] = u0
                    st1[sp] = um
                    sp += 1
                else:
                    total += dphi
    return total / (2.0 * math.pi)


@nb.njit(cache=True)
def all_cell_windings(B, valid, L, which, nside):
    n = 2 * L + 1
    out = np.zeros((n, n), np.int64)
    bad = 0
    for i in range(n):
        for j in range(n):
            if not valid[i, j]:
                continue
            wv = winding_cell(B[i, j], which, nside)
            r = math.floor(wv + 0.5)
            if abs(wv - r) > 0.05:
                bad += 1
            out[i, j] = int(r)
    return out, bad


@nb.njit(cache=True)
def winding_circle(B, L, r, which, nseg):
    """Winding number of f (which=0) or F = f' - conj(z) f (which=1) along |p| = r, using the patch representation
    arg f(p) = arg f~_w(z) + Im(z conj(w)) + const (same for F)."""
    n = B.shape[0]
    total = 0.0
    prev = 0.0
    first = True
    st0 = np.empty(256)
    st1 = np.empty(256)
    for k in range(nseg):
        st0[0] = 2 * math.pi * k / nseg
        st1[0] = 2 * math.pi * (k + 1) / nseg
        sp = 1
        while sp > 0:
            sp -= 1
            t0 = st0[sp]
            t1 = st1[sp]
            ph = np.empty(2)
            for q in range(2):
                t = t0 if q == 0 else t1
                p = r * cmath.exp(1j * t)
                i, j, z = locate(p, L, n)
                w = complex(i - L, j - L)
                v = _cellfun(B[i, j], z, which)
                ph[q] = cmath.phase(v) + (z * w.conjugate()).imag
            d = ph[1] - ph[0]
            d = (d + math.pi) % (2 * math.pi) - math.pi
            if abs(d) > 0.5 and (t1 - t0) > 1e-10 and sp < 250:
                tm = 0.5 * (t0 + t1)
                st0[sp] = tm
                st1[sp] = t1
                sp += 1
                st0[sp] = t0
                st1[sp] = tm
                sp += 1
            else:
                total += d
    return total / (2 * math.pi)


# ----------------------------------------------------------------------------------------------------------
# capture radii and separatrix tracing
# ----------------------------------------------------------------------------------------------------------
@nb.njit(cache=True)
def capture_radius(p0, kind, B, L, dmin, margin):
    """Largest r in a ladder with r <= 0.3 dmin such that the flow points strictly inward on |p-p0| = r
    (kind 0: descending flow near a zero; kind 1: ascending flow near a maximum).  Inside such a disk
    (which contains no other zero / critical point) every trajectory converges to p0."""
    radii = np.array([0.05, 0.03, 0.02, 0.01, 0.005, 0.002, 0.001, 5e-4, 2e-4, 1e-4, 5e-5])
    for r in radii:
        if r > 0.3 * dmin:
            continue
        ok = True
        for k in range(64):
            e = cmath.exp(2j * math.pi * k / 64)
            g = gradU(p0 + r * e, B, L)
            v = -g if kind == 0 else g
            if (e.conjugate() * v).real > -margin * abs(v):
                ok = False
                break
        if ok:
            return r
    return -1.0


@nb.njit(cache=True)
def _field(p, sgn, B, L):
    g = gradU(p, B, L)
    a = abs(g)
    return sgn * g / a


@nb.njit(cache=True)
def trace(p0, sgn, B, L, Rstop,
          tpos, tcap, hstart, hcount, horder,
          spos, sstart, scount, sorder, own,
          atol, hmax, Lmax, maxsteps):
    """Integrate dZ/ds = sgn * grad U / |grad U| (arc length; sgn=-1 descending, +1 ascending) from p0 until the
    path enters the capture disk of a target (zeros for sgn=-1, maxima for sgn=+1).
    Returns (status, target_index, length, min distance to a saddle other than `own`, nsteps, final point).
    status: 1 captured, -1 left |p| < Rstop, -2 too long / too many steps."""
    n = B.shape[0]
    p = p0
    h = 1e-4
    k1 = _field(p, sgn, B, L)
    length = 0.0
    mind = 1e9
    for step in range(maxsteps):
        i, j, zz = locate(p, L, n)
        best = -1
        for di in range(-1, 2):
            for dj in range(-1, 2):
                ii = i + di
                jj = j + dj
                if ii < 0 or jj < 0 or ii >= n or jj >= n:
                    continue
                cid = ii * n + jj
                for q in range(hstart[cid], hstart[cid] + hcount[cid]):
                    k = horder[q]
                    if abs(p - tpos[k]) < tcap[k]:
                        best = k
                for q in range(sstart[cid], sstart[cid] + scount[cid]):
                    k = sorder[q]
                    if k != own:
                        d = abs(p - spos[k])
                        if d < mind:
                            mind = d
        if best >= 0:
            return 1, best, length, mind, step, p
        if abs(p) > Rstop:
            return -1, -1, length, mind, step, p
        if length > Lmax:
            return -2, -1, length, mind, step, p
        while True:
            k2 = _field(p + h * (0.2 * k1), sgn, B, L)
            k3 = _field(p + h * (3.0 / 40 * k1 + 9.0 / 40 * k2), sgn, B, L)
            k4 = _field(p + h * (44.0 / 45 * k1 - 56.0 / 15 * k2 + 32.0 / 9 * k3), sgn, B, L)
            k5 = _field(p + h * (19372.0 / 6561 * k1 - 25360.0 / 2187 * k2 + 64448.0 / 6561 * k3
                                 - 212.0 / 729 * k4), sgn, B, L)
            k6 = _field(p + h * (9017.0 / 3168 * k1 - 355.0 / 33 * k2 + 46732.0 / 5247 * k3
                                 + 49.0 / 176 * k4 - 5103.0 / 18656 * k5), sgn, B, L)
            pn = p + h * (35.0 / 384 * k1 + 500.0 / 1113 * k3 + 125.0 / 192 * k4 - 2187.0 / 6784 * k5
                          + 11.0 / 84 * k6)
            k7 = _field(pn, sgn, B, L)
            err = h * abs(71.0 / 57600 * k1 - 71.0 / 16695 * k3 + 71.0 / 1920 * k4 - 17253.0 / 339200 * k5
                          + 22.0 / 525 * k6 - 1.0 / 40 * k7)
            if err <= atol:
                break
            if h < 1e-13:
                return -2, -1, length, mind, step, p
            if err != err:
                h = h * 0.1
            else:
                h = h * max(0.1, 0.9 * (atol / err) ** 0.2)
        p = pn
        k1 = k7
        length += h
        if err == 0.0:
            fac = 5.0
        else:
            fac = min(5.0, 0.9 * (atol / err) ** 0.2)
        h = min(h * fac, hmax)
    return -2, -1, length, mind, maxsteps, p


@nb.njit(cache=True)
def trace_all(sadd, sidx_list, B, L, Rstop,
              zpos, zcap, zh0, zh1, zh2,
              mpos, mcap, mh0, mh1, mh2,
              sh0, sh1, sh2,
              eps, atol, hmax, Lmax, maxsteps):
    """For each saddle index in sidx_list: the 4 separatrices (desc+, desc-, asc+, asc-).
    Returns arrays of shape (ns, 4): status, target, length, min distance to other saddles."""
    ns = sidx_list.shape[0]
    st = np.zeros((ns, 4), np.int64)
    tg = np.full((ns, 4), -1, np.int64)
    ln = np.zeros((ns, 4))
    md = np.zeros((ns, 4))
    for q in range(ns):
        k = sidx_list[q]
        s = sadd[k]
        hp, Dh = hprime(s, B, L)
        alpha = cmath.phase(hp)
        a_dir = cmath.exp(-0.5j * alpha)        # ascending direction (positive Hessian eigenvalue)
        d_dir = 1j * a_dir                      # descending direction (negative Hessian eigenvalue)
        for r in range(4):
            if r == 0:
                p0 = s + eps * d_dir
                sgn = -1.0
            elif r == 1:
                p0 = s - eps * d_dir
                sgn = -1.0
            elif r == 2:
                p0 = s + eps * a_dir
                sgn = 1.0
            else:
                p0 = s - eps * a_dir
                sgn = 1.0
            if sgn < 0:
                res = trace(p0, sgn, B, L, Rstop, zpos, zcap, zh0, zh1, zh2, sadd, sh0, sh1, sh2, k,
                            atol, hmax, Lmax, maxsteps)
            else:
                res = trace(p0, sgn, B, L, Rstop, mpos, mcap, mh0, mh1, mh2, sadd, sh0, sh1, sh2, k,
                            atol, hmax, Lmax, maxsteps)
            st[q, r] = res[0]
            tg[q, r] = res[1]
            ln[q, r] = res[2]
            md[q, r] = res[3]
    return st, tg, ln, md


@nb.njit(cache=True)
def trace_path(p0, sgn, B, L, Rstop, tpos, tcap, hstart, hcount, horder, atol, hmax, Lmax, maxsteps):
    """Same integrator, recording the path (for pictures / examples)."""
    n = B.shape[0]
    pts = np.empty(maxsteps + 2, np.complex128)
    p = p0
    pts[0] = p
    npts = 1
    h = 1e-4
    k1 = _field(p, sgn, B, L)
    length = 0.0
    for step in range(maxsteps):
        i, j, zz = locate(p, L, n)
        best = -1
        for di in range(-1, 2):
            for dj in range(-1, 2):
                ii = i + di
                jj = j + dj
                if ii < 0 or jj < 0 or ii >= n or jj >= n:
                    continue
                cid = ii * n + jj
                for q in range(hstart[cid], hstart[cid] + hcount[cid]):
                    k = horder[q]
                    if abs(p - tpos[k]) < tcap[k]:
                        best = k
        if best >= 0:
            pts[npts] = tpos[best]
            npts += 1
            return best, pts[:npts]
        if abs(p) > Rstop or length > Lmax:
            return -1, pts[:npts]
        while True:
            k2 = _field(p + h * (0.2 * k1), sgn, B, L)
            k3 = _field(p + h * (3.0 / 40 * k1 + 9.0 / 40 * k2), sgn, B, L)
            k4 = _field(p + h * (44.0 / 45 * k1 - 56.0 / 15 * k2 + 32.0 / 9 * k3), sgn, B, L)
            k5 = _field(p + h * (19372.0 / 6561 * k1 - 25360.0 / 2187 * k2 + 64448.0 / 6561 * k3
                                 - 212.0 / 729 * k4), sgn, B, L)
            k6 = _field(p + h * (9017.0 / 3168 * k1 - 355.0 / 33 * k2 + 46732.0 / 5247 * k3
                                 + 49.0 / 176 * k4 - 5103.0 / 18656 * k5), sgn, B, L)
            pn = p + h * (35.0 / 384 * k1 + 500.0 / 1113 * k3 + 125.0 / 192 * k4 - 2187.0 / 6784 * k5
                          + 11.0 / 84 * k6)
            k7 = _field(pn, sgn, B, L)
            err = h * abs(71.0 / 57600 * k1 - 71.0 / 16695 * k3 + 71.0 / 1920 * k4 - 17253.0 / 339200 * k5
                          + 22.0 / 525 * k6 - 1.0 / 40 * k7)
            if err <= atol or h < 1e-13:
                break
            if err != err:
                h = h * 0.1
            else:
                h = h * max(0.1, 0.9 * (atol / err) ** 0.2)
        p = pn
        k1 = k7
        length += h
        pts[npts] = p
        npts += 1
        if err == 0.0:
            fac = 5.0
        else:
            fac = min(5.0, 0.9 * (atol / err) ** 0.2)
        h = min(h * fac, hmax)
    return -1, pts[:npts]


@nb.njit(cache=True)
def flow_assign(pts, B, L, Rstop, zpos, zcap, zh0, zh1, zh2, atol, hmax, Lmax, maxsteps):
    """Sink (zero index) reached by the descending flow from each point (-1 if not resolved)."""
    dummy_s = np.zeros(1, np.complex128)
    n = B.shape[0]
    e0 = np.zeros(n * n, np.int64)
    out = np.empty(pts.shape[0], np.int64)
    for k in range(pts.shape[0]):
        res = trace(pts[k], -1.0, B, L, Rstop, zpos, zcap, zh0, zh1, zh2, dummy_s, e0, e0, e0, -1,
                    atol, hmax, Lmax, maxsteps)
        out[k] = res[1] if res[0] == 1 else -1
    return out


# ----------------------------------------------------------------------------------------------------------
# version 2 of the tracer: the crossing with the capture circle is located exactly (bisection on the RK step),
# so the cyclic order of arrivals at a zero / maximum is reliable (capture circles are transverse to the flow)
# ----------------------------------------------------------------------------------------------------------
@nb.njit(cache=True)
def _rk_step(p, h, k1, sgn, B, L):
    k2 = _field(p + h * (0.2 * k1), sgn, B, L)
    k3 = _field(p + h * (3.0 / 40 * k1 + 9.0 / 40 * k2), sgn, B, L)
    k4 = _field(p + h * (44.0 / 45 * k1 - 56.0 / 15 * k2 + 32.0 / 9 * k3), sgn, B, L)
    k5 = _field(p + h * (19372.0 / 6561 * k1 - 25360.0 / 2187 * k2 + 64448.0 / 6561 * k3
                         - 212.0 / 729 * k4), sgn, B, L)
    k6 = _field(p + h * (9017.0 / 3168 * k1 - 355.0 / 33 * k2 + 46732.0 / 5247 * k3
                         + 49.0 / 176 * k4 - 5103.0 / 18656 * k5), sgn, B, L)
    pn = p + h * (35.0 / 384 * k1 + 500.0 / 1113 * k3 + 125.0 / 192 * k4 - 2187.0 / 6784 * k5 + 11.0 / 84 * k6)
    k7 = _field(pn, sgn, B, L)
    err = h * abs(71.0 / 57600 * k1 - 71.0 / 16695 * k3 + 71.0 / 1920 * k4 - 17253.0 / 339200 * k5
                  + 22.0 / 525 * k6 - 1.0 / 40 * k7)
    return pn, k7, err


@nb.njit(cache=True)
def _hit(p, n, L, tpos, tcap, hstart, hcount, horder):
    i, j, zz = locate(p, L, n)
    best = -1
    for di in range(-1, 2):
        for dj in range(-1, 2):
            ii = i + di
            jj = j + dj
            if ii < 0 or jj < 0 or ii >= n or jj >= n:
                continue
            cid = ii * n + jj
            for q in range(hstart[cid], hstart[cid] + hcount[cid]):
                k = horder[q]
                if abs(p - tpos[k]) < tcap[k]:
                    best = k
    return best


@nb.njit(cache=True)
def trace_c(p0, sgn, B, L, Rstop,
            tpos, tcap, hstart, hcount, horder,
            spos, sstart, scount, sorder, own,
            atol, hmax, Lmax, maxsteps):
    """As trace(), but the returned final point lies on the capture circle of the target (|p - t| = r_c up to
    ~1e-11), obtained by bisection in the step size of the last RK step."""
    n = B.shape[0]
    p = p0
    h = 1e-4
    k1 = _field(p, sgn, B, L)
    length = 0.0
    mind = 1e9
    for step in range(maxsteps):
        i, j, zz = locate(p, L, n)
        for di in range(-1, 2):
            for dj in range(-1, 2):
                ii = i + di
                jj = j + dj
                if ii < 0 or jj < 0 or ii >= n or jj >= n:
                    continue
                cid = ii * n + jj
                for q in range(sstart[cid], sstart[cid] + scount[cid]):
                    k = sorder[q]
                    if k != own:
                        d = abs(p - spos[k])
                        if d < mind:
                            mind = d
        if abs(p) > Rstop:
            return -1, -1, length, mind, step, p
        if length > Lmax:
            return -2, -1, length, mind, step, p
        while True:
            pn, k7, err = _rk_step(p, h, k1, sgn, B, L)
            if err <= atol:
                break
            if h < 1e-13:
                return -2, -1, length, mind, step, p
            if err != err:
                h = h * 0.1
            else:
                h = h * max(0.1, 0.9 * (atol / err) ** 0.2)
        best = _hit(pn, n, L, tpos, tcap, hstart, hcount, horder)
        if best >= 0:
            t = tpos[best]
            rc = tcap[best]
            if abs(p - t) >= rc:
                lo = 0.0
                hi = h
                pc = pn
                for it in range(60):
                    mid = 0.5 * (lo + hi)
                    pm, km, em = _rk_step(p, mid, k1, sgn, B, L)
                    if abs(pm - t) < rc:
                        hi = mid
                        pc = pm
                    else:
                        lo = mid
                    if hi - lo < 1e-13:
                        break
                return 1, best, length + hi, mind, step, pc
            return 1, best, length + h, mind, step, pn
        p = pn
        k1 = k7
        length += h
        if err == 0.0:
            fac = 5.0
        else:
            fac = min(5.0, 0.9 * (atol / err) ** 0.2)
        h = min(h * fac, hmax)
    return -2, -1, length, mind, maxsteps, p


@nb.njit(cache=True)
def trace_all_c(sadd, sidx_list, B, L, Rstop,
                zpos, zcap, zh0, zh1, zh2,
                mpos, mcap, mh0, mh1, mh2,
                sh0, sh1, sh2,
                eps, atol, hmax, Lmax, maxsteps):
    """As trace_all(), also returning the final points (on the capture circles) and the ascending direction."""
    ns = sidx_list.shape[0]
    st = np.zeros((ns, 4), np.int64)
    tg = np.full((ns, 4), -1, np.int64)
    ln = np.zeros((ns, 4))
    md = np.zeros((ns, 4))
    fp = np.zeros((ns, 4), np.complex128)
    adir = np.zeros(ns, np.complex128)
    for q in range(ns):
        k = sidx_list[q]
        s = sadd[k]
        hp, Dh = hprime(s, B, L)
        alpha = cmath.phase(hp)
        a_dir = cmath.exp(-0.5j * alpha)
        d_dir = 1j * a_dir
        adir[q] = a_dir
        for r in range(4):
            if r == 0:
                p0 = s + eps * d_dir
                sgn = -1.0
            elif r == 1:
                p0 = s - eps * d_dir
                sgn = -1.0
            elif r == 2:
                p0 = s + eps * a_dir
                sgn = 1.0
            else:
                p0 = s - eps * a_dir
                sgn = 1.0
            if sgn < 0:
                res = trace_c(p0, sgn, B, L, Rstop, zpos, zcap, zh0, zh1, zh2, sadd, sh0, sh1, sh2, k,
                              atol, hmax, Lmax, maxsteps)
            else:
                res = trace_c(p0, sgn, B, L, Rstop, mpos, mcap, mh0, mh1, mh2, sadd, sh0, sh1, sh2, k,
                              atol, hmax, Lmax, maxsteps)
            st[q, r] = res[0]
            tg[q, r] = res[1]
            ln[q, r] = res[2]
            md[q, r] = res[3]
            fp[q, r] = res[5]
    return st, tg, ln, md, fp, adir


# ----------------------------------------------------------------------------------------------------------
# other entire functions g with the same potential structure U = log|g| - |z|^2/2
# ----------------------------------------------------------------------------------------------------------
@nb.njit(cache=True)
def apply_tilt(B, valid, L, v):
    """Patches of g = f * exp(-conj(v) z): U_g = U_f - Re(conj(v) z), grad U_g = grad U_f - v."""
    n = 2 * L + 1
    e = np.empty(DT, np.complex128)
    e[0] = 1.0
    for m in range(1, DT):
        e[m] = e[m - 1] * (-v.conjugate()) / m
    out = np.zeros_like(B)
    for i in range(n):
        for j in range(n):
            if not valid[i, j]:
                continue
            w = complex(i - L, j - L)
            c0 = cmath.exp(-v.conjugate() * w)
            for m in range(DT):
                acc = 0j
                for k in range(m + 1):
                    acc += B[i, j, k] * e[m - k]
                out[i, j, m] = acc * c0
    return out


@nb.njit(cache=True)
def build_patches_zeros(zs, L, Rp):
    """Patches for the polynomial g(z) = prod_j (z - zs[j]):  P_w(z) = c_w g(w+z) exp(-z conj(w)), so that
    U(w+z) = log|P_w(z)| - |z|^2/2 + const_w.  (Constants per patch do not affect the gradient flow.)"""
    n = 2 * L + 1
    B = np.zeros((n, n, DT), np.complex128)
    valid = np.zeros((n, n), np.bool_)
    zc = np.empty(NF, np.complex128)
    tw = np.empty((DT, NF), np.complex128)
    for j in range(NF):
        zc[j] = RHO * cmath.exp(2j * math.pi * j / NF)
    for m in range(DT):
        for j in range(NF):
            tw[m, j] = cmath.exp(-2j * math.pi * ((m * j) % NF) / NF)
    lv = np.empty(NF, np.complex128)
    vals = np.empty(NF, np.complex128)
    for i in range(n):
        for j in range(n):
            wr = i - L
            wi = j - L
            if wr * wr + wi * wi > Rp * Rp:
                continue
            valid[i, j] = True
            w = complex(wr, wi)
            nfin = 0
            mre = 0.0
            for jj in range(NF):
                acc = 0j
                p = w + zc[jj]
                hitzero = False
                for q in range(zs.shape[0]):
                    dd = p - zs[q]
                    if dd == 0:
                        hitzero = True
                    else:
                        acc += cmath.log(dd)
                lv[jj] = acc - zc[jj] * w.conjugate()
                if hitzero:
                    lv[jj] = complex(-1e300, 0.0)
                else:
                    mre += lv[jj].real
                    nfin += 1
            mre /= max(nfin, 1)
            for jj in range(NF):
                if lv[jj].real < -1e299:
                    vals[jj] = 0j
                else:
                    vals[jj] = cmath.exp(lv[jj] - mre)
            for m in range(DT):
                acc = 0j
                for jj in range(NF):
                    acc += vals[jj] * tw[m, jj]
                B[i, j, m] = acc / (NF * RHO ** m)
    return B, valid


# ----------------------------------------------------------------------------------------------------------
# python-level helpers
# ----------------------------------------------------------------------------------------------------------
def build_hash(pts, L):
    n = 2 * L + 1
    if len(pts) == 0:
        z = np.zeros(n * n, np.int64)
        return z, z.copy(), np.zeros(0, np.int64)
    ii = np.clip(np.floor(pts.real + 0.5).astype(np.int64) + L, 0, n - 1)
    jj = np.clip(np.floor(pts.imag + 0.5).astype(np.int64) + L, 0, n - 1)
    cid = ii * n + jj
    order = np.argsort(cid, kind="stable").astype(np.int64)
    counts = np.bincount(cid, minlength=n * n).astype(np.int64)
    starts = np.concatenate([[0], np.cumsum(counts)[:-1]]).astype(np.int64)
    return starts, counts, order


def dedupe(pts, tol=1e-7):
    """Remove duplicate points (closer than tol)."""
    if len(pts) == 0:
        return pts
    order = np.lexsort((pts.imag, pts.real))
    p = pts[order]
    keep = []
    for q in range(len(p)):
        dup = False
        for r in keep[::-1]:
            if p[q].real - p[r].real > tol:
                break
            if abs(p[q] - p[r]) < tol:
                dup = True
                break
        if not dup:
            keep.append(q)
    return p[keep]


def nearest_other_distance(pts, others=None):
    """distance from each point of pts to the nearest other point of pts (and of `others`)."""
    from scipy.spatial import cKDTree
    allp = pts if others is None else np.concatenate([pts, others])
    xy = np.c_[allp.real, allp.imag]
    tree = cKDTree(xy)
    d, _ = tree.query(np.c_[pts.real, pts.imag], k=2)
    return d[:, 1]

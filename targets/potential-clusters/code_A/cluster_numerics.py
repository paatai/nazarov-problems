# Curated by Paata Ivanisvili
"""
cluster_numerics.py -- numerical evidence for the n-th spectral cluster of
P_V = -Delta + V on the round unit sphere S^2 (V a real polynomial).

Tasks (--task):
  checks    sanity checks: orthonormality of the real spherical harmonics on the
            Galerkin quadrature grid, comparison with scipy.special.sph_harm_y,
            finite-difference test of gradients, grid synthesis vs pointwise
            evaluation, addition theorem, quadrature exactness of M_V,
            truncation test (K = n+14 vs K = n+22), nodal counter on P_n(x.e).
  galerkin  cluster computation (window check, spread) and kernel comparison
            (principal angles, degree profile, kernel sup norms on grids).
  nodal     nodal component counts N(f_n^V) of Gaussian cluster functions,
            optionally with a grid-convergence check on the first --nconv samples
            (--convmult) and a supplementary saddle-decider count (--decider).
  fit       weighted least-squares fits of mean N/n^2 = a + b/n (+ c/n^2) from nodal logs.

Conventions: Y_{l,m}(theta,phi) = Pbar_l^{|m|}(cos theta) T_m(phi), with
T_0 = 1, T_m = sqrt(2) cos(m phi) (m > 0), T_m = sqrt(2) sin(|m| phi) (m < 0),
Pbar_l^m = sqrt((2l+1)/(4 pi) (l-m)!/(l+m)!) P_l^m (no Condon-Shortley phase);
basis index idx(l, m) = l^2 + l + m, 0 <= l <= K.

Examples:
  python3 cluster_numerics.py --task checks
  python3 cluster_numerics.py --task galerkin --ns 10,20,30,40,50 --pots V1,V2
  python3 cluster_numerics.py --task nodal --ns 20,30,40 --pots V0,V1,V2 --nconv 10
  python3 cluster_numerics.py --task nodal --ns 60 --S 400 --nconv 20 --decider --rawout raw.txt > log60.txt
  python3 cluster_numerics.py --task fit --logs log60.txt,log80.txt --fitnmin 30
"""
import argparse
import os
import subprocess
import time

import numpy as np
import scipy
import scipy.linalg as sla
from scipy import ndimage
from scipy.sparse import coo_matrix
from scipy.sparse.csgraph import connected_components
from scipy.special import eval_legendre, roots_legendre

SQ2 = np.sqrt(2.0)

POTS = {
    'V0': (0, lambda x, y, z: 0.0 * x),
    'V1': (2, lambda x, y, z: 4.0 * x + 3.0 * y * z - 2.0 * z ** 2),
    'V2': (3, lambda x, y, z: 6.0 * (x ** 2 * y - z ** 3) + 3.0 * x * z),
}
POT_ID = {'V0': 0, 'V1': 1, 'V2': 2}


def pt_stamp():
    env = dict(os.environ, TZ='America/Los_Angeles')
    return subprocess.run(['date'], env=env, capture_output=True, text=True).stdout.strip()


def out(*a):
    print(*a, flush=True)


class Basis:
    def __init__(self, K):
        self.K = K
        self.dim = (K + 1) ** 2
        self.mi = {m: np.array([l * l + l + m for l in range(abs(m), K + 1)], dtype=np.int64)
                   for m in range(-K, K + 1)}
        self.lval = np.floor(np.sqrt(np.arange(self.dim) + 0.5)).astype(np.int64)

    def deg_rows(self, k):
        return np.arange(k * k, k * k + 2 * k + 1)


def legendre_table(L, t, deriv=False):
    """P[m][:, l-m] = Pbar_l^m(t), l = m..L.  With deriv, also
    dP[m][:, l-m] = d/dtheta Pbar_l^m(cos theta) (ladder formula)."""
    t = np.asarray(t, dtype=float)
    s = np.sqrt(np.maximum(0.0, 1.0 - t * t))
    P = []
    pmm = np.full(t.shape, np.sqrt(1.0 / (4 * np.pi)))
    for m in range(L + 1):
        if m > 0:
            pmm = pmm * s * np.sqrt((2 * m + 1) / (2.0 * m))
        A = np.empty((t.size, L + 1 - m))
        A[:, 0] = pmm
        if L >= m + 1:
            A[:, 1] = np.sqrt(2 * m + 3.0) * t * pmm
        for l in range(m + 2, L + 1):
            a = np.sqrt((4.0 * l * l - 1) / (l * l - m * m))
            b = np.sqrt(((l - 1.0) ** 2 - m * m) / (4.0 * (l - 1) ** 2 - 1))
            A[:, l - m] = a * (t * A[:, l - m - 1] - b * A[:, l - m - 2])
        P.append(A)
    if not deriv:
        return P
    dP = []
    for m in range(L + 1):
        D = np.zeros((t.size, L + 1 - m))
        if m == 0:
            l = np.arange(1, L + 1)
            D[:, 1:] = -np.sqrt(l * (l + 1.0)) * P[1]
        else:
            l = np.arange(m, L + 1)
            D[:, :] = 0.5 * np.sqrt((l + m) * (l - m + 1.0)) * P[m - 1][:, 1:]
            if m < L:
                l2 = np.arange(m + 1, L + 1)
                D[:, 1:] -= 0.5 * np.sqrt((l2 - m) * (l2 + m + 1.0)) * P[m + 1]
        dP.append(D)
    return P, dP


def trig(m, phi):
    """T_m(phi) and d/dphi T_m(phi)."""
    if m == 0:
        return np.ones_like(phi), np.zeros_like(phi)
    if m > 0:
        return SQ2 * np.cos(m * phi), -m * SQ2 * np.sin(m * phi)
    am = -m
    return SQ2 * np.sin(am * phi), am * SQ2 * np.cos(am * phi)


def basis_at_points(B, theta, phi, deriv=False):
    """Rows: points; columns: Y_{l,m}. With deriv also d/dtheta and (1/sin theta) d/dphi."""
    K = B.K
    t, s = np.cos(theta), np.sin(theta)
    if deriv:
        P, dP = legendre_table(K, t, deriv=True)
    else:
        P = legendre_table(K, t)
    Phi = np.empty((theta.size, B.dim))
    if deriv:
        Dt = np.empty_like(Phi)
        Dp = np.empty_like(Phi)
    for m in range(-K, K + 1):
        am = abs(m)
        Tm, dTm = trig(m, phi)
        cols = B.mi[m]
        Phi[:, cols] = P[am] * Tm[:, None]
        if deriv:
            Dt[:, cols] = dP[am] * Tm[:, None]
            Dp[:, cols] = P[am] * (dTm / s)[:, None]
    return (Phi, Dt, Dp) if deriv else Phi


def synth_grid(B, C, P, Nphi, dP=None, sint=None):
    """Synthesize the columns of the coefficient matrix C (dim x nb) on the grid
    (rows of P) x (phi_j = 2 pi j / Nphi).  Returns arrays of shape (nb, Nt, Nphi):
    f, and with dP also f_theta and f_phi / sin(theta)."""
    K = B.K
    nb, Nt = C.shape[1], P[0].shape[0]
    G = np.zeros((nb, Nt, K + 1), dtype=complex)
    Gt = np.zeros_like(G) if dP is not None else None
    for m in range(K + 1):
        cc = C[B.mi[m]]
        if m == 0:
            G[:, :, 0] = (P[0] @ cc).T
            if dP is not None:
                Gt[:, :, 0] = (dP[0] @ cc).T
        else:
            cs = C[B.mi[-m]]
            G[:, :, m] = SQ2 * (P[m] @ cc - 1j * (P[m] @ cs)).T
            if dP is not None:
                Gt[:, :, m] = SQ2 * (dP[m] @ cc - 1j * (dP[m] @ cs)).T
    sc = np.full(K + 1, Nphi / 2.0)
    sc[0] = Nphi
    f = np.fft.irfft(G * sc, n=Nphi, axis=-1)
    if dP is None:
        return f
    ft = np.fft.irfft(Gt * sc, n=Nphi, axis=-1)
    fp = np.fft.irfft(G * (1j * np.arange(K + 1) * sc), n=Nphi, axis=-1) / sint[None, :, None]
    return f, ft, fp


def quad_grid(K, d, extra=0):
    Nt = K + d + 2 + extra
    Nphi = 2 * K + d + 2 + extra
    t, w = roots_legendre(Nt)
    phi = 2 * np.pi * np.arange(Nphi) / Nphi
    return t, w, phi


def galerkin_matrix(B, pot, extra=0):
    """diag(l(l+1)) + M_V with M_V computed exactly by Gauss-Legendre x uniform-phi quadrature."""
    K = B.K
    d, Vf = POTS[pot]
    H = np.zeros((B.dim, B.dim))
    if pot != 'V0':
        t, w, phi = quad_grid(K, d, extra)
        Nphi = phi.size
        s = np.sqrt(1 - t * t)
        Vg = Vf(s[:, None] * np.cos(phi)[None, :], s[:, None] * np.sin(phi)[None, :],
                t[:, None] + 0.0 * phi[None, :])
        ms = np.arange(-K, K + 1)
        T = np.stack([trig(m, phi)[0] for m in ms], axis=1)
        A = np.matmul(T.T[None, :, :], Vg[:, :, None] * T[None, :, :]) * (2 * np.pi / Nphi)
        P = legendre_table(K, t)
        vmax = np.abs(Vg).max()
        for i, m in enumerate(ms):
            for j in range(i, ms.size):
                mp = ms[j]
                if abs(abs(m) - abs(mp)) > d:
                    continue
                a = A[:, i, j]
                if np.abs(a).max() <= 1e-14 * vmax:
                    continue
                blk = P[abs(m)].T @ ((w * a)[:, None] * P[abs(mp)])
                H[np.ix_(B.mi[m], B.mi[mp])] = blk
                if j > i:
                    H[np.ix_(B.mi[mp], B.mi[m])] = blk.T
    H[np.diag_indices(B.dim)] += B.lval * (B.lval + 1.0)
    return H


def vsup(pot, Nt=2000, Nphi=4000):
    d, Vf = POTS[pot]
    th = (np.arange(Nt) + 0.5) * np.pi / Nt
    ph = 2 * np.pi * np.arange(Nphi) / Nphi
    s, c = np.sin(th)[:, None], np.cos(th)[:, None]
    return np.abs(Vf(s * np.cos(ph)[None, :], s * np.sin(ph)[None, :], c + 0 * ph[None, :])).max()


def cluster(n, pot, kextra=14, want_H=False):
    """Returns dict with eigen data of the n-th cluster of the Galerkin matrix (K = n + kextra)."""
    K = n + kextra
    B = Basis(K)
    t0 = time.time()
    c = n * (n + 1)
    if pot == 'V0':
        U = np.zeros((B.dim, 2 * n + 1))
        U[B.deg_rows(n), np.arange(2 * n + 1)] = 1.0
        ev_all = (B.lval * (B.lval + 1.0)).astype(float)
        ev_all = ev_all[(ev_all > (n - 1) * n - n - 0.5) & (ev_all < (n + 1) * (n + 2) + n + 0.5)]
        ev = np.full(2 * n + 1, float(c))
        res = dict(n=n, pot=pot, K=K, B=B, U=U, ev=ev, ev_all=ev_all, mu=np.zeros(2 * n + 1),
                   t_build=0.0, t_eig=0.0)
        if want_H:
            res['H'] = galerkin_matrix(B, pot)
        return res
    H = galerkin_matrix(B, pot)
    t1 = time.time()
    wlo, whi = (n - 1) * n - n - 0.5, (n + 1) * (n + 2) + n + 0.5
    ev_all, V = sla.eigh(H, subset_by_value=(wlo, whi), driver='evr')
    sel = (ev_all >= c - n) & (ev_all <= c + n)
    ev, U = ev_all[sel], V[:, sel]
    t2 = time.time()
    rows = B.deg_rows(n)
    mu = np.linalg.eigvalsh(H[np.ix_(rows, rows)] - c * np.eye(rows.size))
    res = dict(n=n, pot=pot, K=K, B=B, U=U, ev=ev, ev_all=ev_all, mu=mu,
               t_build=t1 - t0, t_eig=t2 - t1)
    if want_H:
        res['H'] = H
    return res


def window_report(r):
    n, c, ev_all = r['n'], r['n'] * (r['n'] + 1), r['ev_all']
    inw = (ev_all >= c - n) & (ev_all <= c + n)
    low = ev_all[ev_all < c - n]
    high = ev_all[ev_all > c + n]
    cnt_lo = np.sum(np.abs(low - (n - 1) * n) <= n)
    cnt_hi = np.sum(np.abs(high - (n + 1) * (n + 2)) <= n)
    ev = r['ev']
    spread = np.abs(ev - c).max()
    fo = np.abs(r['mu']).max()
    dev1 = np.abs(np.sort(ev - c) - np.sort(r['mu'])).max() if ev.size == r['mu'].size else np.nan
    gap_lo = ev.min() - low.max() if low.size else np.nan
    gap_hi = high.min() - ev.max() if high.size else np.nan
    return dict(count=int(inw.sum()), cnt_lo=int(cnt_lo), cnt_hi=int(cnt_hi), spread=spread,
                fo=fo, dev1=dev1, gap_lo=gap_lo, gap_hi=gap_hi)


def angles_profile(r, offs=range(-6, 7)):
    B, U, n = r['B'], r['U'], r['n']
    rows = B.deg_rows(n)
    mask = np.ones(B.dim, bool)
    mask[rows] = False
    maxsin = np.linalg.norm(U[mask], 2)
    cos = np.linalg.svd(U[rows], compute_uv=False)
    maxsin_c = np.sqrt(max(0.0, 1 - cos.min() ** 2))
    prof = {}
    for o in offs:
        k = n + o
        if 0 <= k <= B.K:
            prof[o] = np.linalg.norm(U[B.deg_rows(k)], 2)
    tail = max(np.linalg.norm(U[B.deg_rows(k)], 2) for k in range(n + 11, B.K + 1))
    aK = np.linalg.norm(U[B.deg_rows(B.K)], 2)
    return dict(maxsin=maxsin, maxsin_c=maxsin_c, prof=prof, tail=tail, aK=aK)


def fib_points(N):
    k = np.arange(N) + 0.5
    theta = np.arccos(1 - 2 * k / N)
    phi = (np.pi * (1 + 5 ** 0.5) * k) % (2 * np.pi)
    return theta, phi


def sph_xyz(theta, phi):
    return np.stack([np.sin(theta) * np.cos(phi), np.sin(theta) * np.sin(phi), np.cos(theta)], -1)


def norm22(a, b, c, d):
    """spectral norm of [[a,b],[c,d]] (elementwise arrays)."""
    S = a * a + b * b + c * c + d * d
    det = a * d - b * c
    return np.sqrt(0.5 * (S + np.sqrt(np.maximum(S * S - 4 * det * det, 0.0))))


def kernel_sup(r, gm=(4, 8), nX=400):
    """Sup norms of Pi^V - Pi^0 (and derivatives) on grids."""
    B, U, n = r['B'], r['U'], r['n']
    K, J = B.K, 2 * n + 1
    rows = B.deg_rows(n)
    En = np.zeros((B.dim, J))
    En[rows, np.arange(J)] = 1.0
    C = np.hstack([U, En])
    Nt, Nphi = gm[0] * n, gm[1] * n
    thg = (np.arange(Nt) + 0.5) * np.pi / Nt
    phg = 2 * np.pi * np.arange(Nphi) / Nphi
    c0 = J / (4 * np.pi)
    cg = c0 * n * (n + 1) / 2.0
    rc = max(1, 6000 // Nphi)
    o = dict(diag=0.0, diag0=0.0, dgrad=0.0, dhess=0.0, dhess0=0.0)
    best = (-1.0, 0.0, 0.0)
    for r0 in range(0, Nt, rc):
        th = thg[r0:r0 + rc]
        P, dP = legendre_table(K, np.cos(th), deriv=True)
        f, ft, fp = synth_grid(B, C, P, Nphi, dP, np.sin(th))
        Ps, Pt, Pp = f[:J], ft[:J], fp[:J]
        dv = np.abs((Ps ** 2).sum(0) - c0)
        if dv.max() > best[0]:
            i, j = np.unravel_index(np.argmax(dv), dv.shape)
            best = (dv.max(), th[i], phg[j])
        o['diag'] = max(o['diag'], dv.max())
        o['diag0'] = max(o['diag0'], np.abs((f[J:] ** 2).sum(0) - c0).max())
        o['dgrad'] = max(o['dgrad'], np.sqrt((Ps * Pt).sum(0) ** 2 + (Ps * Pp).sum(0) ** 2).max() / n)
        a = (Pt ** 2).sum(0) - cg
        d = (Pp ** 2).sum(0) - cg
        b = (Pt * Pp).sum(0)
        o['dhess'] = max(o['dhess'], norm22(a, b, b, d).max() / n ** 2)
        a0 = (ft[J:] ** 2).sum(0) - cg
        d0 = (fp[J:] ** 2).sum(0) - cg
        b0 = (ft[J:] * fp[J:]).sum(0)
        o['dhess0'] = max(o['dhess0'], norm22(a0, b0, b0, d0).max() / n ** 2)
    o['diag_at'] = (best[1], best[2])
    thX, phX = fib_points(nX)
    thX = np.append(thX, [best[1], np.pi - best[1]])
    phX = np.append(phX, [best[2], (best[2] + np.pi) % (2 * np.pi)])
    xX = sph_xyz(thX, phX)
    Phi, Dt, Dp = basis_at_points(B, thX, phX, deriv=True)
    LX = np.hstack([Phi @ U, -Phi[:, rows]])
    LtX = np.hstack([Dt @ U, -Dt[:, rows]])
    LpX = np.hstack([Dp @ U, -Dp[:, rows]])
    o.update(pair=0.0, pgrad=0.0, phess=0.0, addthm=0.0, pair_dist=np.nan,
             pair_near=0.0, pgrad_near=0.0, phess_near=0.0)
    for r0 in range(0, Nt, rc):
        th = thg[r0:r0 + rc]
        P, dP = legendre_table(K, np.cos(th), deriv=True)
        f, ft, fp = synth_grid(B, C, P, Nphi, dP, np.sin(th))
        R, Rt, Rp = f.reshape(2 * J, -1), ft.reshape(2 * J, -1), fp.reshape(2 * J, -1)
        TH, PH = np.meshgrid(th, phg, indexing='ij')
        yG = sph_xyz(TH.ravel(), PH.ravel())
        cosd = np.clip(xX @ yG.T, -1, 1)
        near = cosd >= 0.0
        D = LX @ R
        am = np.abs(D)
        if am.max() > o['pair']:
            i, j = np.unravel_index(np.argmax(am), am.shape)
            o['pair'] = am.max()
            o['pair_dist'] = np.arccos(cosd[i, j])
        o['pair_near'] = max(o['pair_near'], np.where(near, am, 0.0).max())
        if r0 == 0:
            ref = c0 * eval_legendre(n, cosd)
            o['addthm'] = np.abs(Phi[:, rows] @ R[J:] - ref).max()
        Gt, Gp = LtX @ R, LpX @ R
        g1 = np.sqrt(Gt ** 2 + Gp ** 2)
        o['pgrad'] = max(o['pgrad'], g1.max() / n)
        o['pgrad_near'] = max(o['pgrad_near'], np.where(near, g1, 0.0).max() / n)
        g2 = norm22(LtX @ Rt, LtX @ Rp, LpX @ Rt, LpX @ Rp)
        o['phess'] = max(o['phess'], g2.max() / n ** 2)
        o['phess_near'] = max(o['phess_near'], np.where(near, g2, 0.0).max() / n ** 2)
    o['c0'] = c0
    return o


def count_domains(f, decider=False):
    """Nodal domains of grid values f (rows: theta from north to south, columns: phi periodic).
    4-connectivity, periodic in phi, same-sign labels of the first row and of the last row merged.
    With decider=True returns (count, count_decider), where count_decider additionally joins the
    same-sign diagonal pair of every checkerboard 2x2 cell selected by the sign of the bilinear
    saddle value (f00 f11 - f01 f10)/(f00 + f11 - f01 - f10)."""
    pos = f > 0
    lp, npos = ndimage.label(pos)
    ln, nneg = ndimage.label(~pos)
    lab = np.where(pos, lp, ln + npos)
    ntot = npos + nneg
    ea, eb = [], []
    same = pos[:, 0] == pos[:, -1]
    ea.append(lab[same, 0])
    eb.append(lab[same, -1])
    for row in (0, -1):
        rr, pp = lab[row], pos[row]
        for sg in (True, False):
            u = np.unique(rr[pp == sg])
            if u.size > 1:
                ea.append(u[:-1])
                eb.append(u[1:])
    a0 = np.concatenate(ea) - 1
    b0 = np.concatenate(eb) - 1
    g = coo_matrix((np.ones(a0.size), (a0, b0)), shape=(ntot, ntot))
    c4 = connected_components(g, directed=False)[0]
    if not decider:
        return c4
    fr = np.concatenate([f, f[:, :1]], axis=1)
    pr = fr > 0
    lr = np.concatenate([lab, lab[:, :1]], axis=1)
    p00, p01, p10, p11 = pr[:-1, :-1], pr[:-1, 1:], pr[1:, :-1], pr[1:, 1:]
    i, j = np.nonzero((p00 == p11) & (p01 == p10) & (p00 != p01))
    if i.size:
        f00, f01, f10, f11 = fr[i, j], fr[i, j + 1], fr[i + 1, j], fr[i + 1, j + 1]
        sv = (f00 * f11 - f01 * f10) / (f00 + f11 - f01 - f10)
        main = (sv > 0) == (f00 > 0)
        a1 = np.where(main, lr[i, j], lr[i, j + 1]) - 1
        b1 = np.where(main, lr[i + 1, j + 1], lr[i + 1, j]) - 1
        a0, b0 = np.concatenate([a0, a1]), np.concatenate([b0, b1])
        g = coo_matrix((np.ones(a0.size), (a0, b0)), shape=(ntot, ntot))
    return c4, connected_components(g, directed=False)[0]


def nodal_counts(B, U, n, Xi, mult=(12, 24), batch=8, decider=False):
    """N = (#nodal domains) - 1 for f = sum_j Xi[s, j] psi_j, psi_j = columns of U.
    With decider=True returns an (S, 2) array: [4-connectivity count, saddle-decider count]."""
    Nt, Nphi = mult[0] * n, mult[1] * n
    th = (np.arange(Nt) + 0.5) * np.pi / Nt
    P = legendre_table(B.K, np.cos(th))
    cnt = np.empty((Xi.shape[0], 2) if decider else Xi.shape[0], dtype=np.int64)
    for b0 in range(0, Xi.shape[0], batch):
        C = U @ Xi[b0:b0 + batch].T
        f = synth_grid(B, C, P, Nphi)
        for i in range(f.shape[0]):
            cnt[b0 + i] = np.array(count_domains(f[i], decider)) - 1
    return cnt


def default_S(n):
    return 200 if n <= 30 else (100 if n <= 40 else 50)


# ----------------------------------------------------------------------------------------
def task_checks(args):
    out('== CHECKS ==  start', pt_stamp())
    from scipy.special import sph_harm_y
    rng = np.random.default_rng(1)
    for K, d in [(24, 2), (64, 3), (74, 3)]:
        t, w, phi = quad_grid(K, d)
        P = legendre_table(K, t)
        err_t = 0.0
        for m in range(K + 1):
            G = 2 * np.pi * (P[m].T @ (w[:, None] * P[m]))
            err_t = max(err_t, np.abs(G - np.eye(G.shape[0])).max())
        ms = np.arange(-K, K + 1)
        T = np.stack([trig(m, phi)[0] for m in ms], axis=1)
        err_p = np.abs(T.T @ T / phi.size - np.eye(ms.size)).max()
        out(f'orthonormality on quadrature grid K={K} (Nt={t.size}, Nphi={phi.size}): '
            f'max|Gram_theta - I| = {err_t:.2e}, max|Gram_phi - I| = {err_p:.2e}')
    K = 20
    B = Basis(K)
    t, w, phi = quad_grid(K, 3)
    TH, PH = np.meshgrid(np.arccos(t), phi, indexing='ij')
    Phi = basis_at_points(B, TH.ravel(), PH.ravel())
    W = np.repeat(w, phi.size) * (2 * np.pi / phi.size)
    out(f'full Gram check K=20 on quadrature grid: max|B^T W B - I| = '
        f'{np.abs(Phi.T @ (W[:, None] * Phi) - np.eye(B.dim)).max():.2e}')
    K = 74
    B = Basis(K)
    th = np.arccos(rng.uniform(-1, 1, 40))
    ph = rng.uniform(0, 2 * np.pi, 40)
    Phi = basis_at_points(B, th, ph)
    err = 0.0
    for l in range(K + 1):
        for m in range(-l, l + 1):
            Yc = sph_harm_y(l, abs(m), th, ph)
            if m == 0:
                ref = Yc.real
            elif m > 0:
                ref = SQ2 * (-1) ** m * Yc.real
            else:
                ref = SQ2 * (-1) ** (-m) * Yc.imag
            err = max(err, np.abs(Phi[:, l * l + l + m] - ref).max())
    out(f'comparison with scipy.special.sph_harm_y, l<=74, 40 random points: max abs diff = {err:.2e}')
    K = 40
    B = Basis(K)
    c = rng.standard_normal(B.dim)
    th = np.arccos(rng.uniform(-0.95, 0.95, 30))
    ph = rng.uniform(0, 2 * np.pi, 30)
    h = 1e-6
    _, Dt, Dp = basis_at_points(B, th, ph, deriv=True)
    fdt = (basis_at_points(B, th + h, ph) - basis_at_points(B, th - h, ph)) @ c / (2 * h)
    fdp = (basis_at_points(B, th, ph + h) - basis_at_points(B, th, ph - h)) @ c / (2 * h) / np.sin(th)
    sc = np.abs(Dt @ c).max()
    out(f'gradient FD check (K=40, random coefficients): rel err theta {np.abs(Dt @ c - fdt).max() / sc:.2e},'
        f' phi {np.abs(Dp @ c - fdp).max() / sc:.2e}')
    Nt, Nphi = 37, 96
    thg = (np.arange(Nt) + 0.5) * np.pi / Nt
    phg = 2 * np.pi * np.arange(Nphi) / Nphi
    P, dP = legendre_table(K, np.cos(thg), deriv=True)
    f, ft, fp = synth_grid(B, c[:, None], P, Nphi, dP, np.sin(thg))
    TH, PH = np.meshgrid(thg, phg, indexing='ij')
    Phi, Dt, Dp = basis_at_points(B, TH.ravel(), PH.ravel(), deriv=True)
    e = [np.abs(f[0].ravel() - Phi @ c).max(), np.abs(ft[0].ravel() - Dt @ c).max(),
         np.abs(fp[0].ravel() - Dp @ c).max()]
    out(f'grid synthesis (FFT) vs pointwise evaluation, K=40: max diff f {e[0]:.2e}, '
        f'f_theta {e[1]:.2e}, f_phi/sin {e[2]:.2e} (scale {np.abs(Phi @ c).max():.1f})')
    for pot in ['V1', 'V2']:
        B = Basis(30)
        H1 = galerkin_matrix(B, pot)
        H2 = galerkin_matrix(B, pot, extra=12)
        out(f'quadrature exactness {pot}, K=30: max|M(min nodes) - M(min nodes + 12)| = '
            f'{np.abs(H1 - H2).max():.2e};  symmetric: {np.abs(H1 - H1.T).max():.1e}')
    for pot in ['V1', 'V2']:
        for n in [10, 20, 30]:
            r1 = cluster(n, pot, 14)
            r2 = cluster(n, pot, 22)
            dl = np.abs(np.sort(r1['ev']) - np.sort(r2['ev'])).max() if r1['ev'].size == r2['ev'].size else np.nan
            U1 = np.zeros((r2['B'].dim, r1['U'].shape[1]))
            U1[:r1['B'].dim] = r1['U']
            sn = np.linalg.norm(U1 - r2['U'] @ (r2['U'].T @ U1), 2)
            out(f'truncation test {pot} n={n}: K=n+14 vs K=n+22: max|d lambda| = {dl:.2e}, '
                f'max sine between cluster spaces = {sn:.2e}')
    for n in [20, 40]:
        e = np.array([np.sin(1.0) * np.cos(0.7), np.sin(1.0) * np.sin(0.7), np.cos(1.0)])
        Nt, Nphi = 12 * n, 24 * n
        thg = (np.arange(Nt) + 0.5) * np.pi / Nt
        phg = 2 * np.pi * np.arange(Nphi) / Nphi
        TH, PH = np.meshgrid(thg, phg, indexing='ij')
        f = eval_legendre(n, sph_xyz(TH, PH) @ e)
        B = Basis(n)
        coef = (4 * np.pi / (2 * n + 1)) * basis_at_points(B, np.array([1.0]), np.array([0.7]))[0]
        coef[:n * n] = 0.0
        P = legendre_table(n, np.cos(thg))
        fs = synth_grid(B, coef[:, None], P, Nphi)[0]
        out(f'nodal counter test: P_{n}(x.e), e generic: N = {count_domains(f) - 1} (direct), '
            f'{count_domains(fs) - 1} (synthesized), expected {n}; max|synth - direct| = {np.abs(fs - f).max():.1e}')
    out('== CHECKS == end', pt_stamp())


def task_galerkin(args):
    out('== GALERKIN / KERNEL COMPARISON ==  start', pt_stamp())
    ns = [int(x) for x in args.ns.split(',')]
    pots = args.pots.split(',')
    gm = tuple(int(x) for x in args.gmult.split(','))
    vs = {p: vsup(p) for p in pots}
    out('||V||_inf (grid 2000x4000): ' + ', '.join(f'{p}: {vs[p]:.4f}' for p in pots))
    rowsW, rowsA, rowsP, rowsC = [], [], [], []
    for n in ns:
        for pot in pots:
            t0 = time.time()
            r = cluster(n, pot, args.kextra)
            w = window_report(r)
            ap = angles_profile(r)
            t1 = time.time()
            ks = kernel_sup(r, gm, args.nx)
            t2 = time.time()
            rowsW.append((pot, n, r['K'], r['B'].dim, w, vs[pot], r['t_eig']))
            rowsA.append((pot, n, ap))
            rowsC.append((pot, n, ks, t2 - t1))
            out(f'[{pot} n={n} K={r["K"]} dim={r["B"].dim}] window count {w["count"]} (expect {2 * n + 1}),'
                f' spread {w["spread"]:.4f}, ||V|| {vs[pot]:.3f}, first-order spread {w["fo"]:.4f},'
                f' n*max|lam-c-mu| {n * w["dev1"]:.3f}, gaps {w["gap_lo"]:.2f}/{w["gap_hi"]:.2f},'
                f' clusters n-1,n+1 counts {w["cnt_lo"]},{w["cnt_hi"]}; t_build {r["t_build"]:.1f}s t_eig {r["t_eig"]:.1f}s')
            out(f'    max sine {ap["maxsin"]:.5f} (via cosines {ap["maxsin_c"]:.5f}), n*max sine {n * ap["maxsin"]:.4f};'
                f' tail max_(k>=n+11) a_k {ap["tail"]:.1e}, a_K {ap["aK"]:.1e}')
            out('    profile a_{n+o}: ' + ' '.join(f'{o:+d}:{v:.2e}' for o, v in ap['prof'].items()))
            out(f'    kernel: sup|Pi(x,x)-(2n+1)/4pi| {ks["diag"]:.3e} (V0 check {ks["diag0"]:.1e});'
                f' sup|Pi^V-Pi^0| {ks["pair"]:.4f} at dist {ks["pair_dist"]:.3f} (near-pairs {ks["pair_near"]:.4f});'
                f' sup|grad_x diff|/n {ks["pgrad"]:.4f}; sup|grad_x grad_y diff|/n^2 {ks["phess"]:.4f};'
                f' diag: |grad_x Pi(x,y)|_(y=x)|/n {ks["dgrad"]:.3e}, |H_xy - c I|/n^2 {ks["dhess"]:.3e}'
                f' (V0 check {ks["dhess0"]:.1e}); addition thm check {ks["addthm"]:.1e};'
                f' (2n+1)/4pi = {ks["c0"]:.3f}; t {t2 - t1:.1f}s; total {time.time() - t0:.1f}s; {pt_stamp()}')
    out('')
    out('TABLE G1: cluster window check (Galerkin, K = n+%d)' % args.kextra)
    out(' V    n    K   dim  #in-window  2n+1  spread=max|lam-n(n+1)|  ||V||inf  max|eig(Pi_n V Pi_n)|'
        '  n*max|lam_j-n(n+1)-mu_j|  gap_below  gap_above  #clus(n-1)/(2n-1)  #clus(n+1)/(2n+3)  t_eig[s]')
    for pot, n, K, dim, w, v, te in rowsW:
        out(f' {pot} {n:4d} {K:4d} {dim:5d} {w["count"]:8d} {2 * n + 1:7d} {w["spread"]:14.5f} {v:16.4f}'
            f' {w["fo"]:14.5f} {n * w["dev1"]:22.4f} {w["gap_lo"]:14.3f} {w["gap_hi"]:9.3f}'
            f'   {w["cnt_lo"]:5d}/{2 * n - 1:<5d}         {w["cnt_hi"]:5d}/{2 * n + 3:<5d}   {te:8.1f}')
    out('')
    out('TABLE G2: ||Pi^V - Pi^0|| = max sine of principal angles between H_n^V and H_n')
    out(' V    n   max sine   n*max sine   (cosine-based)  ||V||inf')
    for pot, n, ap in rowsA:
        out(f' {pot} {n:4d}  {ap["maxsin"]:.6f}   {n * ap["maxsin"]:.5f}      {ap["maxsin_c"]:.6f}      {vs[pot]:.4f}')
    out('')
    out('TABLE G3: degree profile a_k = ||Pi_k Pi_n^V||, k = n+o (first line a_k, second line n*a_k,'
        ' third line n^2*a_k for o != 0)')
    offs = list(range(-6, 7))
    out(' V    n    ' + ' '.join(f'{o:+9d}' for o in offs) + '   tail(k>=n+11)')
    for pot, n, ap in rowsA:
        out(f' {pot} {n:4d} a ' + ' '.join(f'{ap["prof"][o]:9.2e}' for o in offs) + f'   {ap["tail"]:.1e}')
        out(f' {pot} {n:4d} na' + ' '.join(f'{n * ap["prof"][o]:9.3f}' for o in offs))
        out(f' {pot} {n:4d} n2a' + ' '.join((f'{n * n * ap["prof"][o]:9.2f}' if o else '        -') for o in offs))
    out('')
    out(f'TABLE G4: kernel sup norms. Grid: theta_i=(i+1/2)pi/({gm[0]}n), phi_j=2pi j/({gm[1]}n);'
        f' pairs: x in {args.nx} Fibonacci points + argmax of diag + its antipode, y in grid')
    out('   (2n+1)/4pi is the size of Pi^0(x,x); derivative sizes for Pi^0: |grad_x Pi^0| ~ n^2/(4pi) etc.')
    out(' (G4a: all pairs; dist = geodesic distance of the maximizing pair)')
    out(' V    n  (2n+1)/4pi  sup|Pi^V(x,x)-(2n+1)/4pi|  sup|Pi^V-Pi^0|(x,y)  [dist at sup]  sup|grad_x(Pi^V-Pi^0)|/n'
        '  sup||grad_x grad_y(Pi^V-Pi^0)||/n^2   t[s]')
    for pot, n, ks, tt in rowsC:
        out(f' {pot} {n:4d} {ks["c0"]:8.3f} {ks["diag"]:20.3e} {ks["pair"]:22.5f} {ks["pair_dist"]:14.3f} {ks["pgrad"]:20.5f}'
            f' {ks["phess"]:26.5f}  {tt:8.1f}')
    out(' (G4b: pairs with dist(x,y) <= pi/2 only, and diagonal derivative quantities)')
    out(' V    n  sup_{d<=pi/2}|Pi^V-Pi^0|  sup_{d<=pi/2}|grad_x diff|/n  sup_{d<=pi/2}||grad_x grad_y diff||/n^2'
        '  sup_x|grad_x Pi^V(x,y)|_{y=x}|/n  sup_x||grad_x grad_y Pi^V(x,x) - c_n I||/n^2')
    for pot, n, ks, tt in rowsC:
        out(f' {pot} {n:4d} {ks["pair_near"]:16.5f} {ks["pgrad_near"]:26.5f} {ks["phess_near"]:30.5f}'
            f' {ks["dgrad"]:30.3e} {ks["dhess"]:34.3e}')
    out('   c_n = (2n+1) n(n+1)/(8 pi) = grad_x grad_y Pi^0(x,x) coefficient (Pi^0 has these diagonal quantities = 0 exactly;'
        ' V0 columns of the run log check this numerically).')
    out('== GALERKIN == end', pt_stamp())


def task_nodal(args):
    out('== NODAL COUNTS ==  start', pt_stamp())
    ns = [int(x) for x in args.ns.split(',')]
    pots = args.pots.split(',')
    if 'V0' in pots:
        pots = ['V0'] + [p for p in pots if p != 'V0']
    gm = tuple(int(x) for x in args.gridmult.split(','))
    cm = tuple(int(x) for x in args.convmult.split(','))
    dec = args.decider
    table, tabled, conv, raw = [], [], [], []
    for n in ns:
        S = args.S if args.S > 0 else default_S(n)
        mean0 = mean0d = None
        for pot in pots:
            t0 = time.time()
            r = cluster(n, pot, args.kextra)
            w = window_report(r)
            t1 = time.time()
            rng = np.random.default_rng([args.seed, POT_ID[pot], n])
            Xi = rng.standard_normal((S, 2 * n + 1))
            cc = nodal_counts(r['B'], r['U'], n, Xi, gm, args.batch, dec)
            cnt = cc[:, 0] if dec else cc
            t2 = time.time()
            x = cnt / n ** 2
            if pot == 'V0':
                mean0 = x.mean()
            frac = np.mean(x < 0.8 * mean0) if mean0 is not None else np.nan
            table.append((pot, n, S, x.mean(), x.std(ddof=1), frac, x.min(), x.max(), np.median(x),
                          cnt.mean() / (n * (n + 1)), t2 - t1, w['count']))
            raw.append((pot, n, cc))
            msg = ''
            if dec:
                xd = cc[:, 1] / n ** 2
                if pot == 'V0':
                    mean0d = xd.mean()
                fracd = np.mean(xd < 0.8 * mean0d) if mean0d is not None else np.nan
                tabled.append((pot, n, S, xd.mean(), xd.std(ddof=1), fracd, xd.min(), np.mean(cc[:, 0] != cc[:, 1]),
                               np.mean(cc[:, 0] - cc[:, 1])))
                msg = f' | decider: mean {xd.mean():.5f} sd {xd.std(ddof=1):.5f} min {xd.min():.5f} frac {fracd:.3f}'
            out(f'[{pot} n={n} S={S}] window count {w["count"]}; mean N/n^2 {x.mean():.5f} sd {x.std(ddof=1):.5f}'
                f' min {x.min():.5f} frac<0.8*mean0 {frac:.3f}{msg}; t_eig {t1 - t0:.1f}s t_nodal {t2 - t1:.1f}s;'
                f' {pt_stamp()}')
            if args.nconv > 0:
                nc = min(args.nconv, S)
                t3 = time.time()
                c2 = nodal_counts(r['B'], r['U'], n, Xi[:nc], cm, max(1, args.batch // 4), dec)
                conv.append((pot, n, nc, cc[:nc], c2, time.time() - t3))
                d4 = (c2[:, 0] - cc[:nc, 0]) if dec else (c2 - cc[:nc])
                out(f'    grid convergence ({nc} samples, grid {cm[0]}n x {cm[1]}n): 4-conn diffs {d4.tolist()}'
                    + (f'; decider diffs {(c2[:, 1] - cc[:nc, 1]).tolist()}' if dec else '')
                    + f'; t {time.time() - t3:.1f}s')
    out('')
    out(f'TABLE N1: nodal component counts N(f_n^V) (grid {gm[0]}n x {gm[1]}n, 4-connectivity, periodic in phi,'
        ' polar rows merged)')
    out(' V    n    S   mean N/n^2   sd N/n^2   stderr    frac(N/n^2 < 0.8*mean_V0)   min N/n^2   median   max N/n^2'
        '   mean N/(n(n+1))  t[s]  #eig in window')
    for pot, n, S, m, sd, fr, mn, mx, md, mnn, tt, wc in table:
        out(f' {pot} {n:4d} {S:4d}   {m:.5f}    {sd:.5f}   {sd / np.sqrt(S):.5f}        {fr:.3f}                  {mn:.5f}'
            f'   {md:.5f}   {mx:.5f}      {mnn:.5f}     {tt:6.1f}   {wc}')
    if dec:
        out('')
        out(f'TABLE N3: same samples, saddle-decider count (checkerboard 2x2 cells resolved by the bilinear saddle value)')
        out(' V    n    S   mean N/n^2   sd N/n^2   stderr    frac(N/n^2 < 0.8*mean_V0[decider])   min N/n^2'
            '   frac(N_4conn != N_dec)   mean(N_4conn - N_dec)')
        for pot, n, S, m, sd, fr, mn, fdiff, mdiff in tabled:
            out(f' {pot} {n:4d} {S:4d}   {m:.5f}    {sd:.5f}   {sd / np.sqrt(S):.5f}            {fr:.3f}                    {mn:.5f}'
                f'          {fdiff:.3f}                {mdiff:.3f}')
    if conv:
        out('')
        out(f'TABLE N2: grid convergence (same samples recounted on grid {cm[0]}n x {cm[1]}n)')
        out(' V    n  #samples  4-conn: #discrepant max|dN| mean(dN)' + ('   decider: #discrepant max|dN| mean(dN)' if dec else '')
            + '   N(coarse) -> N(fine) for discrepant 4-conn samples')
        for pot, n, nc, a, b, tt in conv:
            a4, b4 = (a[:, 0], b[:, 0]) if dec else (a, b)
            dd = [(int(u), int(v)) for u, v in zip(a4, b4) if u != v]
            line = f' {pot} {n:4d} {nc:6d}   {len(dd):12d} {np.abs(b4 - a4).max():7d} {np.mean(b4 - a4):8.2f}'
            if dec:
                dD = b[:, 1] - a[:, 1]
                line += f'   {np.sum(dD != 0):17d} {np.abs(dD).max():7d} {np.mean(dD):8.2f}'
            out(line + f'   {dd}')
    if args.rawout:
        with open(args.rawout, 'a') as fh:
            for pot, n, cc in raw:
                if dec:
                    fh.write(f'{pot} n={n} seed={args.seed} grid={gm} N_4conn: ' + ' '.join(str(int(v)) for v in cc[:, 0]) + '\n')
                    fh.write(f'{pot} n={n} seed={args.seed} grid={gm} N_decider: ' + ' '.join(str(int(v)) for v in cc[:, 1]) + '\n')
                else:
                    fh.write(f'{pot} n={n} seed={args.seed} grid={gm} N_4conn: ' + ' '.join(str(int(v)) for v in cc) + '\n')
    out('== NODAL == end', pt_stamp())


def _wls(n, y, se, deg):
    X = np.stack([np.ones_like(n)] + [n ** (-k) for k in range(1, deg + 1)], 1)
    w = 1 / se ** 2
    A = X.T @ (w[:, None] * X)
    beta = np.linalg.solve(A, X.T @ (w * y))
    return beta, np.sqrt(np.diag(np.linalg.inv(A))), np.sum(w * (y - X @ beta) ** 2), len(y) - deg - 1


def task_fit(args):
    """Weighted least-squares fits mean N/n^2 = a + b/n (+ c/n^2) from nodal-task logs
    (statistically independent runs only; per (V, n) the last occurrence is used)."""
    import re
    pat = re.compile(r'^\[(V\d) n=(\d+) S=(\d+)\].*?mean N/n\^2 ([\d.]+) sd ([\d.]+)'
                     r'(?:.*?\| decider: mean ([\d.]+) sd ([\d.]+))?')
    data = {}
    for fn in args.logs.split(','):
        with open(fn) as fh:
            for line in fh:
                m = pat.match(line)
                if m:
                    data[(m.group(1), int(m.group(2)))] = (
                        int(m.group(3)), float(m.group(4)), float(m.group(5)),
                        float(m.group(6)) if m.group(6) else np.nan, float(m.group(7)) if m.group(7) else np.nan)
    out('== FIT of mean N/n^2 ==', pt_stamp())
    for nmin in sorted({int(x) for x in args.fitnmin.split(',')}):
        for ci, cname in [(1, '4-conn'), (3, 'decider')]:
            for pot in ['V0', 'V1', 'V2']:
                keys = sorted(k for k in data if k[0] == pot and k[1] >= nmin and np.isfinite(data[k][ci]))
                if len(keys) < 3:
                    continue
                n = np.array([k[1] for k in keys], float)
                y = np.array([data[k][ci] for k in keys])
                se = np.array([data[k][ci + 1] / np.sqrt(data[k][0]) for k in keys])
                b1, s1, c1, d1 = _wls(n, y, se, 1)
                line = (f' {cname:8s} {pot} n={",".join(str(int(v)) for v in n):18s} a+b/n: a = {b1[0]:.5f} +- {s1[0]:.5f},'
                        f' b = {b1[1]:.4f} +- {s1[1]:.4f}, chi2/dof = {c1:.2f}/{d1}')
                if len(keys) >= 4:
                    b2, s2, c2, d2 = _wls(n, y, se, 2)
                    line += f' | a+b/n+c/n^2: a = {b2[0]:.5f} +- {s2[0]:.5f}, chi2/dof = {c2:.2f}/{d2}'
                out(line)


def main():
    ap = argparse.ArgumentParser(description='Spectral cluster numerics for -Delta + V on S^2.')
    ap.add_argument('--task', required=True, choices=['checks', 'galerkin', 'nodal', 'fit'])
    ap.add_argument('--ns', default='10,20,30')
    ap.add_argument('--pots', default='V1,V2')
    ap.add_argument('--kextra', type=int, default=14, help='K = n + kextra')
    ap.add_argument('--S', type=int, default=0, help='samples per (V,n); 0: 200 (n<=30), 100 (n<=40), 50 (n>40)')
    ap.add_argument('--nconv', type=int, default=0, help='samples re-counted on the twice finer grid')
    ap.add_argument('--seed', type=int, default=20261221)
    ap.add_argument('--gmult', default='4,8', help='kernel grid: Ntheta = a*n, Nphi = b*n')
    ap.add_argument('--nx', type=int, default=400, help='number of Fibonacci points x for pair sups')
    ap.add_argument('--batch', type=int, default=8)
    ap.add_argument('--rawout', default='', help='append raw nodal counts to this file')
    ap.add_argument('--decider', action='store_true', help='also report the saddle-decider nodal count')
    ap.add_argument('--gridmult', default='12,24', help='nodal grid: Ntheta = a*n, Nphi = b*n')
    ap.add_argument('--convmult', default='24,48', help='grid for the convergence check')
    ap.add_argument('--logs', default='', help='fit task: comma-separated nodal-task log files')
    ap.add_argument('--fitnmin', default='30', help='fit task: comma-separated minimal n values')
    args = ap.parse_args()
    out(f'# numpy {np.__version__}, scipy {scipy.__version__}; args: {vars(args)}')
    T0 = time.time()
    {'checks': task_checks, 'galerkin': task_galerkin, 'nodal': task_nodal, 'fit': task_fit}[args.task](args)
    out(f'# total wall time {time.time() - T0:.1f} s')


if __name__ == '__main__':
    main()

"""Explicit multiplier families for the one-junction test of Question q:junction.

Same configuration and targets as qjunction_socp.py: integers 0..r-2 (ranks 1..r-1) below
half-integers r-1/2, r+1/2, ... (ranks r, r+1, ...); zone r/2 <= R < 2r; pieces f_lo (zone
integers, L' = r/2 of them) and f_hi (zone half-integers, L = r of them).

Instead of arbitrary polynomials, H_lo(z) = G_lo(-z) and H_hi(z) = G_hi(-z) are restricted to the
span of a fixed family of shapes that are rescaled with r:
    z^p,  z^p S_N^tau(z),   S_N^tau(z) = sum_{m=1}^N tau(m/N) (z^{-m} - z^m)/m,
with p, N proportional to r and tau in {sharp, linear taper}.  S_N^tau is bounded on T
uniformly in N.  The few complex coefficients are chosen by an SOCP minimizing the maximal
relative error max_zone |R(l) int_I e_l T - u_l| subject to |G_lo| <= exp(-eta|f_hi|), |G_hi| <= 1
on a grid, and optionally G_lo(-1) = 0.  If the optimum stays < 1 and converges as r grows, the
leading-order mechanism of constructor_D.md, section 4, is confirmed at this junction.

Usage: PYTHONPATH=/tmp/pylib python3 qjunction_explicit.py r [kind] [vanish|free] [family]
"""
import sys, time
import numpy as np
import scipy.sparse as sp
from scipy.signal import fftconvolve
import clarabel
from qjunction_socp import config, targets


def hilbert_shape(N, taper):
    """Coefficients of S_N^tau as a dict offset -> coefficient (offsets -N..N)."""
    m = np.arange(1, N + 1, dtype=float)
    if taper == 'sharp':
        tau = np.ones(N)
    elif taper == 'lin':
        tau = 1 - m / (N + 1)
    elif taper == 'cos':
        tau = np.cos(0.5 * np.pi * m / (N + 1)) ** 2
    else:
        raise ValueError(taper)
    c = tau / m
    return np.concatenate([c[::-1], [0.0], -c])          # offsets -N..N


def basis_H(spec, r, K):
    """spec: list of (p_factor, N_factor, taper or None). Returns H-coefficient vectors (len K+1)."""
    out = []
    for (pf, nf, taper) in spec:
        h = np.zeros(K + 1)
        p = int(round(pf * r))
        if taper is None:
            h[p] = 1.0
        else:
            N = int(round(nf * r))
            N = min(N, p)                                   # keep exponents >= 0
            s = hilbert_shape(N, taper)
            h[p - N:p + N + 1] += s
        out.append(h)
    return out


FAMILIES = {
    # (power factor, N factor, taper); powers in units of r; L = r (hi), L' = r/2 (lo)
    'A': dict(hi=[(0, 0, None), (1, 0, None), (1, 1, 'sharp'), (1, 1, 'lin'), (2, 0, None), (2, 1, 'sharp')],
              lo=[(0, 0, None), (0.5, 0, None), (0.5, 0.5, 'sharp'), (1, 0, None), (1, 0.5, 'sharp'), (1.5, 0, None)]),
    'B': dict(hi=[(0, 0, None), (1, 0, None), (1, 1, 'sharp'), (1, 1, 'lin'), (1, 0.5, 'sharp'), (2, 0, None),
                  (2, 1, 'sharp'), (2, 1, 'lin'), (0.5, 0, None), (1.5, 0, None), (3, 0, None)],
              lo=[(0, 0, None), (0.5, 0, None), (0.5, 0.5, 'sharp'), (0.5, 0.5, 'lin'), (1, 0, None), (1, 0.5, 'sharp'),
                  (1, 1, 'sharp'), (1.5, 0, None), (2, 0, None), (0.25, 0, None)]),
    'C': dict(hi=[(0, 0, None), (1, 0, None), (1, 1, 'sharp')],
              lo=[(0, 0, None), (0.5, 0, None)]),
}


def lattice_F(lam_piece, w_piece, x0, n):
    """F(x0 + j) = sum_mu w_mu sinc(x0 + j - mu), j = 0..n-1, in chunks."""
    x = x0 + np.arange(n, dtype=float)
    F = np.zeros(n, dtype=complex)
    step = max(1, 2_000_000 // max(1, len(lam_piece)))
    for s in range(0, n, step):
        F[s:s + step] = np.sinc(x[s:s + step, None] - lam_piece[None, :]) @ w_piece
    return F


def solve(r, kind='altp90', vanish=True, family='A', eta=0.03, Mf=8, verbose=False):
    fam = FAMILIES[family]
    nplus = 8 * r
    lam, R, coset = config(r, nplus)
    u = targets(lam, coset, kind)
    zone = (R >= r / 2) & (R < 2 * r)
    lo = zone & (coset == 0); hi = zone & (coset == 1)
    w = u / R
    maxp = max(pf + (nf if t else 0) for (pf, nf, t) in fam['hi'] + fam['lo'])
    K = int(np.ceil(maxp * r)) + 2
    Hhi = basis_H(fam['hi'], r, K); Hlo = basis_H(fam['lo'], r, K)
    sgn = (-1.0) ** np.arange(K + 1)
    Ghi = [sgn * h for h in Hhi]; Glo = [sgn * h for h in Hlo]   # G(z) = H(-z)
    allp = np.arange(len(lam))
    # moment matrices for all frequencies of the configuration (both cosets are consecutive),
    # columns = basis functions; relative: R * conj(u) * moment
    def piece_cols(piece, Gs):
        cols = np.zeros((len(allp), len(Gs)), dtype=complex)
        for cos_val in (0, 1):
            idx = allp[coset == cos_val]
            x0 = lam[idx[0]]
            n = len(idx) + K + 1
            F = lattice_F(lam[piece], w[piece], x0, n)
            for b, g in enumerate(Gs):
                cols[idx, b] = fftconvolve(F, g[::-1])[K:K + len(idx)]
        return cols
    relall = (R * np.conj(u))[:, None]
    Alo_all = piece_cols(lo, Glo) * relall; Ahi_all = piece_cols(hi, Ghi) * relall
    zl = np.where(zone)[0]
    Alo = Alo_all[zl]; Ahi = Ahi_all[zl]
    nlo, nhi = len(Glo), len(Ghi)
    M = int(Mf * (K + 1))
    # |f_hi(t)| on the grid t = m/M (the frequencies of f_hi are consecutive, so this is an FFT)
    abs_fhi = lambda MM: np.abs(np.fft.fft(np.concatenate([w[hi], np.zeros(MM - hi.sum())])))
    Blo = np.exp(-eta * abs_fhi(M))
    Elo = np.array([np.fft.ifft(np.concatenate([g, np.zeros(M - K - 1)])) * M for g in Glo]).T  # M x nlo
    Ehi = np.array([np.fft.ifft(np.concatenate([g, np.zeros(M - K - 1)])) * M for g in Ghi]).T
    nvar = 1 + 2 * (nlo + nhi)
    # layout: rho, Re x (nlo), Im x (nlo), Re y (nhi), Im y (nhi)
    ix = slice(1, 1 + nlo); jx = slice(1 + nlo, 1 + 2 * nlo)
    iy = slice(1 + 2 * nlo, 1 + 2 * nlo + nhi); jy = slice(1 + 2 * nlo + nhi, nvar)

    def complex_rows(Ax, Ay):
        n = Ax.shape[0]
        Re = np.zeros((n, nvar)); Im = np.zeros((n, nvar))
        Re[:, ix] = Ax.real; Re[:, jx] = -Ax.imag; Im[:, ix] = Ax.imag; Im[:, jx] = Ax.real
        if Ay is not None:
            Re[:, iy] = Ay.real; Re[:, jy] = -Ay.imag; Im[:, iy] = Ay.imag; Im[:, jy] = Ay.real
        return Re, Im
    blocks = []; bvec = []; cones = []
    if vanish:
        z = np.array([h.sum() for h in Hlo])          # H_lo(1) = G_lo(-1)
        zr = np.zeros(nvar); zi = np.zeros(nvar)
        zr[ix] = z; zi[jx] = z
        blocks.append(sp.csr_matrix(np.array([zr, zi]))); bvec.append(np.zeros(2))
        cones.append(clarabel.ZeroConeT(2))
    Re, Im = complex_rows(Alo, Ahi)
    S = np.zeros((3 * len(zl), nvar)); S[0::3, 0] = -1; S[1::3] = -Re; S[2::3] = -Im
    bb = np.zeros(3 * len(zl)); bb[1::3] = -1.0                   # target: rel moment = 1
    blocks.append(sp.csr_matrix(S)); bvec.append(bb); cones += [clarabel.SecondOrderConeT(3)] * len(zl)
    for (E, B, which) in ((Elo, Blo, 'lo'), (Ehi, np.ones(M), 'hi')):
        Re = np.zeros((M, nvar)); Im = np.zeros((M, nvar))
        if which == 'lo':
            Re[:, ix] = E.real; Re[:, jx] = -E.imag; Im[:, ix] = E.imag; Im[:, jx] = E.real
        else:
            Re[:, iy] = E.real; Re[:, jy] = -E.imag; Im[:, iy] = E.imag; Im[:, jy] = E.real
        S = np.zeros((3 * M, nvar)); S[1::3] = -Re; S[2::3] = -Im
        bb = np.zeros(3 * M); bb[0::3] = B
        blocks.append(sp.csr_matrix(S)); bvec.append(bb); cones += [clarabel.SecondOrderConeT(3)] * M
    A = sp.vstack(blocks).tocsc(); b = np.concatenate(bvec)
    q = np.zeros(nvar); q[0] = 1.0
    settings = clarabel.DefaultSettings(); settings.verbose = verbose; settings.max_iter = 300
    t0 = time.time()
    sol = clarabel.DefaultSolver(sp.csc_matrix((nvar, nvar)), q, A, b, cones, settings).solve()
    xv = np.array(sol.x)
    x = xv[ix] + 1j * xv[jx]; y = xv[iy] + 1j * xv[jy]
    relm = Alo @ x + Ahi @ y
    err = np.abs(relm - 1)
    # true sup norms on a finer grid
    Mf2 = 4 * M
    glo = sum(c * g for c, g in zip(x, Glo)); ghi = sum(c * g for c, g in zip(y, Ghi))
    Glo_f = np.fft.ifft(np.concatenate([glo, np.zeros(Mf2 - K - 1)])) * Mf2
    Ghi_f = np.fft.ifft(np.concatenate([ghi, np.zeros(Mf2 - K - 1)])) * Mf2
    Blo_f = np.exp(-eta * abs_fhi(Mf2))
    off = ~zone
    leak = np.abs(Alo_all[off] @ x + Ahi_all[off] @ y)            # = R |int e_l T| off the zone
    wt = np.minimum(R[off] / r, r / R[off]) ** 0.5
    return dict(r=r, K=K, status=str(sol.status), rho0=float(err.max()), x=x, y=y, relm=relm,
                Rz=R[zl], cz=coset[zl], sup_lo=float(np.max(np.abs(Glo_f) / Blo_f)),
                sup_hi=float(np.max(np.abs(Ghi_f))), time=time.time() - t0,
                leak_max=float(leak.max()), leak_theta_half=float((leak / wt).max()),
                leak_far=float(leak[-1]), R_far=float(R[off][-1]))


if __name__ == '__main__':
    r = int(sys.argv[1])
    kind = sys.argv[2] if len(sys.argv) > 2 else 'altp90'
    van = (sys.argv[3] if len(sys.argv) > 3 else 'vanish') == 'vanish'
    fam = sys.argv[4] if len(sys.argv) > 4 else 'A'
    o = solve(r, kind, van, fam)
    print(f"r={r} K={o['K']} kind={kind} vanish={van} family={fam}: status={o['status']} rho0={o['rho0']:.4f} "
          f"sup_lo/bound={o['sup_lo']:.4f} sup_hi={o['sup_hi']:.4f} leak: max R|m|={o['leak_max']:.3f} "
          f"max R|m|/min(R/r,r/R)^0.5={o['leak_theta_half']:.3f} R|m| at R={o['R_far']:.0f}: {o['leak_far']:.3f} "
          f"time={o['time']:.1f}s", flush=True)
    np.set_printoptions(precision=3, suppress=True, linewidth=150)
    print('  x (lo) =', o['x']); print('  y (hi) =', o['y'])

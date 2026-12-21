"""Numerical test of Question q:junction (an L^1 junction estimate) at jump 1/2.

Configuration: Gamma^- = {0,1,...,r-2} (integers, ranks 1..r-1) and
Gamma^+ = {r-2+3/2+k : k=0..nplus-1} (half-integers, ranks r, r+1, ...).
The junction rank is r (rank of min Gamma^+), the zone is r/2 <= R < 2r, and for
r a power of 2 the two dyadic pieces of the zone are exactly
   f_lo = sum_{Gamma^- cap zone} u/R e_{-lambda},   f_hi = sum_{Gamma^+ cap zone} u/R e_{-lambda}.
We look for G_lo, G_hi analytic polynomials of degree <= K with
   |G_lo| <= exp(-eta |f_hi|),  |G_hi| <= 1   (on a grid of M points of T),
and T = f_lo G_lo + f_hi G_hi, minimizing
   rho0 = max_{lambda in zone} |R(lambda) int_I e_lambda T - u_lambda|
subject to the leakage bound |R(lambda) int_I e_lambda T| <= C min(R/r, r/R)^theta off the zone.
This is a second-order cone program, solved with Clarabel (installed in /tmp/pylib).

Usage: PYTHONPATH=/tmp/pylib python3 qjunction_socp.py r K_factor targets [C theta eta nplus_factor]
targets: alt+1, alt-1, alt+i, alt-i (u = e(lambda/2) times a run phase), altp<degrees>, one, rand<seed>
"""
import sys, time
import numpy as np
import scipy.sparse as sp
import clarabel


def config(r, nplus):
    lo = np.arange(0, r - 1, dtype=float)                 # ranks 1..r-1
    hi = (r - 2) + 1.5 + np.arange(nplus, dtype=float)    # ranks r..r+nplus-1
    lam = np.concatenate([lo, hi])
    R = np.arange(1, len(lam) + 1, dtype=float)
    coset = np.concatenate([np.zeros(len(lo)), np.ones(len(hi))])
    return lam, R, coset


def targets(lam, coset, kind):
    if kind.startswith('altp'):
        ph = np.exp(1j * np.pi * float(kind[4:]) / 180)
        u = np.exp(1j * np.pi * lam)
        return np.where(coset == 1, ph * u, u)
    if kind.startswith('alt'):
        ph = {'alt+1': 1, 'alt-1': -1, 'alt+i': 1j, 'alt-i': -1j}[kind]
        u = np.exp(1j * np.pi * lam)            # e(lambda/2)
        u = np.where(coset == 1, ph * u, u)
        return u
    if kind == 'one':
        return np.ones(len(lam), dtype=complex)
    if kind.startswith('rand'):
        rng = np.random.default_rng(int(kind[4:] or 0))
        return np.exp(2j * np.pi * rng.random(len(lam)))
    raise ValueError(kind)


def moment_matrix(lam_test, mu, w, K):
    """A[i,k] = sum_mu w_mu sinc(lam_i - mu + k)."""
    A = np.zeros((len(lam_test), K + 1), dtype=complex)
    D = lam_test[:, None] - mu[None, :]
    for k in range(K + 1):
        A[:, k] = np.sinc(D + k) @ w
    return A


def solve(r, Kf=4, kind='alt+1', C=np.inf, theta=0.5, eta=0.03, nplus_f=6, Mf=8, verbose=False,
          vanish=False):
    nplus = nplus_f * r
    lam, R, coset = config(r, nplus)
    u = targets(lam, coset, kind)
    zone = (R >= r / 2) & (R < 2 * r)
    lo_piece = zone & (coset == 0)
    hi_piece = zone & (coset == 1)
    w = u / R
    K = int(Kf * r)
    M = int(Mf * (K + 1))
    t = np.arange(M) / M
    # |f_hi| on the grid
    fhi = np.exp(-2j * np.pi * np.outer(t, lam[hi_piece])) @ w[hi_piece]
    Blo = np.exp(-eta * np.abs(fhi))
    Bhi = np.ones(M)
    Alo = moment_matrix(lam, lam[lo_piece], w[lo_piece], K)
    Ahi = moment_matrix(lam, lam[hi_piece], w[hi_piece], K)
    n1 = K + 1
    nvar = 1 + 4 * n1
    # variable layout: [rho, Re x, Im x, Re y, Im y]
    ix = slice(1, 1 + n1); jx = slice(1 + n1, 1 + 2 * n1)
    iy = slice(1 + 2 * n1, 1 + 3 * n1); jy = slice(1 + 3 * n1, 1 + 4 * n1)
    rows = []; b = []; cones = []
    # moment rows: m = Alo x + Ahi y ; Re m = ReAlo xr - ImAlo xi + ReAhi yr - ImAhi yi
    for i in range(len(lam)):
        Re = np.zeros(nvar); Im = np.zeros(nvar)
        Re[ix] = Alo[i].real; Re[jx] = -Alo[i].imag; Re[iy] = Ahi[i].real; Re[jy] = -Ahi[i].imag
        Im[ix] = Alo[i].imag; Im[jx] = Alo[i].real; Im[iy] = Ahi[i].imag; Im[jy] = Ahi[i].real
        Re *= R[i]; Im *= R[i]
        if zone[i]:
            first = np.zeros(nvar); first[0] = -1.0
            rows += [first, -Re, -Im]; b += [0.0, -u[i].real, -u[i].imag]
            cones.append(3)
        elif np.isfinite(C):
            bound = C * min(R[i] / r, r / R[i]) ** theta
            rows += [np.zeros(nvar), -Re, -Im]; b += [bound, 0.0, 0.0]
            cones.append(3)
    Amom = sp.csr_matrix(np.array(rows))
    # sup-norm rows: G(t) = sum_k x_k e(k t)
    ck = np.cos(2 * np.pi * np.outer(t, np.arange(n1)))
    sk = np.sin(2 * np.pi * np.outer(t, np.arange(n1)))
    blocks = []; bb = []
    for (ir, ii, B) in ((ix, jx, Blo), (iy, jy, Bhi)):
        ReG = np.zeros((M, nvar)); ImG = np.zeros((M, nvar))
        ReG[:, ir] = ck; ReG[:, ii] = -sk
        ImG[:, ir] = sk; ImG[:, ii] = ck
        Z = np.zeros((M, nvar))
        S = np.empty((3 * M, nvar))
        S[0::3] = Z; S[1::3] = -ReG; S[2::3] = -ImG
        blocks.append(sp.csr_matrix(S))
        bvec = np.zeros(3 * M); bvec[0::3] = B
        bb.append(bvec)
        cones += [3] * M
    zrows = []
    if vanish:
        # G_lo(-1) = 0: sum_k (-1)^k x_k = 0 (real and imaginary parts)
        zr = np.zeros(nvar); zi = np.zeros(nvar)
        sgn = (-1.0) ** np.arange(n1)
        zr[ix] = sgn; zi[jx] = sgn
        zrows = [zr, zi]
    A = sp.vstack(([sp.csr_matrix(np.array(zrows))] if zrows else []) + [Amom] + blocks).tocsc()
    bvec = np.concatenate(([np.zeros(len(zrows))] if zrows else []) + [np.array(b)] + bb)
    q = np.zeros(nvar); q[0] = 1.0
    P = sp.csc_matrix((nvar, nvar))
    settings = clarabel.DefaultSettings()
    settings.verbose = verbose
    settings.max_iter = 200
    settings.tol_gap_abs = 1e-7; settings.tol_gap_rel = 1e-7; settings.tol_feas = 1e-7
    conesC = ([clarabel.ZeroConeT(len(zrows))] if zrows else []) + [clarabel.SecondOrderConeT(3) for _ in cones]
    t0 = time.time()
    solver = clarabel.DefaultSolver(P, q, A, bvec, conesC, settings)
    sol = solver.solve()
    x = np.array(sol.x)
    xc = x[ix] + 1j * x[jx]; yc = x[iy] + 1j * x[jy]
    mom = Alo @ xc + Ahi @ yc
    err = np.abs(R * mom - u)
    out = dict(r=r, K=K, kind=kind, C=C, theta=theta, eta=eta, status=str(sol.status),
               rho0=float(err[zone].max()), time=time.time() - t0, x=xc, y=yc,
               lam=lam, R=R, zone=zone, coset=coset, u=u, mom=mom)
    # true sup norms on a 16x finer grid, relative to the bounds
    tf = np.arange(16 * M) / (16 * M)
    Gx = np.exp(2j * np.pi * np.outer(tf, np.arange(n1))) @ xc
    Gy = np.exp(2j * np.pi * np.outer(tf, np.arange(n1))) @ yc
    fhif = np.exp(-2j * np.pi * np.outer(tf, lam[hi_piece])) @ w[hi_piece]
    out['supratio_lo'] = float(np.max(np.abs(Gx) / np.exp(-eta * np.abs(fhif))))
    out['supratio_hi'] = float(np.max(np.abs(Gy)))
    off = ~zone
    out['leak_max'] = float(np.max(np.abs(R[off] * mom[off]) / np.minimum(R[off] / r, r / R[off]) ** theta)) if off.any() else 0.0
    return out


if __name__ == '__main__':
    r = int(sys.argv[1]); Kf = float(sys.argv[2]); kind = sys.argv[3]
    C = float(sys.argv[4]) if len(sys.argv) > 4 else np.inf
    theta = float(sys.argv[5]) if len(sys.argv) > 5 else 0.5
    eta = float(sys.argv[6]) if len(sys.argv) > 6 else 0.03
    nf = int(sys.argv[7]) if len(sys.argv) > 7 else 6
    van = len(sys.argv) > 8 and sys.argv[8] == 'vanish'
    o = solve(r, Kf, kind, C, theta, eta, nf, vanish=van)
    print(f"r={r} K={o['K']} kind={kind} C={C} theta={theta} eta={eta} nplus={nf}r vanish={van}: status={o['status']} "
          f"rho0={o['rho0']:.4f} sup(lo)/bound={o['supratio_lo']:.4f} sup(hi)={o['supratio_hi']:.4f} "
          f"leak/C-weight max={o['leak_max']:.3f} time={o['time']:.1f}s", flush=True)

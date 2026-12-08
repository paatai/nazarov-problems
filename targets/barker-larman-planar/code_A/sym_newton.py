"""Numerical search for a non-symmetric planar convex body K (containing the unit disc B)
whose tangent-chord function ell_K is invariant under the rotation by 2*pi/s, while K itself
is not.  Then (K, R_{2pi/s} K) has equal chord lengths on every line tangent to B.

Body: reflection-symmetric, radial function rho(phi) = sum_{m=0}^{M} c_m cos(m phi).
Resonant disc: rho = sec(beta), beta = pi*p/q (q even); kernel mode m0 = q/2 is fixed: c_{m0} = delta.
Equations: cosine coefficients of ell at all m not divisible by s (1 <= m <= Mres) vanish.
Jacobian by central finite differences (numpy's complex arccos is not complex-step safe).
Gauss-Newton with min-norm steps.

Usage: python sym_newton.py p q s M delta [delta2 ...]
Evidence only (numerics), see constructor_A.md.
"""
import sys
import numpy as np

H_CS = 1e-30
WPOW = 4.0


def ell_from_coeffs(c, G):
    """Return ell on the grid theta_j = 2 pi j / G for the even body rho = sum c_m cos(m phi).
    Works for complex c (complex-step)."""
    M = len(c) - 1
    m = np.arange(M + 1)
    th = 2 * np.pi * np.arange(G) / G

    def rho_and_d(phi):
        cm = np.cos(np.outer(phi, m))
        sm = np.sin(np.outer(phi, m))
        return cm @ c, -(sm * m) @ c

    # solve a(phi) = phi + arccos(1/rho(phi)) = theta, first in real arithmetic
    cr = c.real
    phi = th - np.arccos(1.0 / cr[0]) if cr[0] > 1 else th - 0.5
    for _ in range(60):
        cm = np.cos(np.outer(phi, m)); sm = np.sin(np.outer(phi, m))
        r, dr = cm @ cr, -(sm * m) @ cr
        if np.any(r <= 1):
            raise ValueError("rho <= 1")
        al = np.arccos(1.0 / r)
        dal = dr / (r * np.sqrt(r * r - 1))
        f = phi + al - th
        step = f / (1 + dal)
        phi = phi - step
        if np.max(np.abs(step)) < 1e-15:
            break
    if np.iscomplexobj(c):
        phi = phi.astype(complex)
        for _ in range(3):
            r, dr = rho_and_d(phi)
            al = np.arccos(1.0 / r)
            dal = dr / (r * np.sqrt(r * r - 1))
            phi = phi - (phi + al - th) / (1 + dal)
    r, _ = rho_and_d(phi)
    rr = np.sqrt(r * r - 1)          # r_K(theta_j): cw distance on L_theta
    rr_minus = np.roll(rr[::-1], 1)  # r_K(-theta_j)
    return rr + rr_minus, rr


def cos_coeffs(f, mmax):
    G = len(f)
    F = np.fft.fft(f) / G
    out = 2 * F[: mmax + 1]
    out[0] = F[0]
    return out  # complex if f complex: real part of cos-coefficient is Re(F)*2 for real f


def residual(c, G, eqm):
    ell, _ = ell_from_coeffs(c, G)
    G2 = len(ell)
    F = np.fft.fft(ell) / G2
    # for an even real function the cosine coefficient of order m is 2*Re(F[m]);
    # with complex-step c, F[m] is complex-analytic in c, so take 2*F[m] (no Re) and split later
    return 2 * F[eqm]


def solve(p, q, s, M, delta, c_init=None, G=None, Mres=None, iters=40, verbose=True):
    beta = np.pi * p / q
    m0 = q // 2
    if G is None:
        G = 16 * M
    if Mres is None:
        Mres = M
    eqm = np.array([m for m in range(1, Mres + 1) if m % s != 0])
    unk = np.array([m for m in range(0, M + 1) if m != m0])
    if c_init is None:
        c = np.zeros(M + 1)
        c[0] = 1 / np.cos(beta)
    else:
        c = np.zeros(M + 1)
        k = min(len(c_init), M + 1)
        c[:k] = c_init[:k]
    c[m0] = delta
    hist = []
    for it in range(iters):
        F = residual(c, G, eqm).real
        nr = np.max(np.abs(F))
        hist.append(nr)
        if verbose:
            print(f"  it {it:2d} |res|_inf = {nr:.3e}", flush=True)
        if nr < 1e-14:
            break
        J = np.zeros((len(eqm), len(unk)))
        hfd = 1e-6
        for j, mm in enumerate(unk):
            cp = c.copy(); cp[mm] += hfd
            cmn = c.copy(); cmn[mm] -= hfd
            J[:, j] = (residual(cp, G, eqm).real - residual(cmn, G, eqm).real) / (2 * hfd)
        # smoothness-weighted min-norm step: minimise sum (1+m)^(2*WPOW) dc_m^2 subject to J dc = -F
        Wd = (1.0 + unk) ** WPOW
        stepw, *_ = np.linalg.lstsq(J / Wd[None, :], -F, rcond=1e-13)
        step = stepw / Wd
        # damping if residual increases
        lam = 1.0
        for _ in range(30):
            ct = c.copy()
            ct[unk] += lam * step
            try:
                Ft = residual(ct, G, eqm).real
                if np.max(np.abs(Ft)) < nr or lam < 1e-3:
                    break
            except ValueError:
                pass
            lam /= 2
        c = ct
    sv = np.linalg.svd(J, compute_uv=False) if len(hist) > 1 else None
    return c, hist, sv


def curvature_ok(c, G=4096):
    M = len(c) - 1
    m = np.arange(M + 1)
    phi = 2 * np.pi * np.arange(G) / G
    cm = np.cos(np.outer(phi, m)); sm = np.sin(np.outer(phi, m))
    r = cm @ c; r1 = -(sm * m) @ c; r2 = -(cm * m * m) @ c
    k = r * r + 2 * r1 * r1 - r * r2
    return np.min(k), np.min(r)


def full_residual(c, s, G=8192):
    ell, _ = ell_from_coeffs(c, G)
    F = np.fft.fft(ell) / G
    mm = np.arange(G)
    mask = (mm % s != 0) & (mm > 0) & (mm < G // 2)
    return np.max(np.abs(2 * F[mask])), np.max(np.abs(2 * F[(mm % s == 0) & (mm > 0) & (mm < G // 2)]))


if __name__ == "__main__":
    p, q, s, M, RF = map(int, sys.argv[1:6])
    deltas = [float(x) for x in sys.argv[6:]]
    c_prev = None
    for d in deltas:
        print(f"p={p} q={q} s={s} M={M} Mres={RF*M} delta={d}")
        c, hist, sv = solve(p, q, s, M, d, c_init=c_prev, Mres=RF * M, G=max(16 * M, 8 * RF * M))
        kmin, rmin = curvature_ok(c)
        fr = full_residual(c, s)
        print(f"  final |res| = {hist[-1]:.3e}; full residual (m not div by s) = {fr[0]:.3e}; "
              f"min curvature-numerator = {kmin:.3e}; min rho = {rmin:.4f}")
        print("  |c_m| :", " ".join(f"{abs(x):.1e}" for x in c))
        ellf, _ = ell_from_coeffs(c, 8192)
        Ff = 2 * np.abs(np.fft.fft(ellf) / 8192)
        bad = [m for m in range(1, 200) if m % s != 0]
        print("  residual spectrum |ell_m|, m not div by s:",
              " ".join(f"{m}:{Ff[m]:.1e}" for m in bad[:24]))
        if sv is not None:
            print(f"  smallest singular values of J: {sv[-3:]}")
        np.save(f"coeffs_p{p}_q{q}_s{s}_M{M}_R{RF}_d{d:g}.npy", c)
        c_prev = c

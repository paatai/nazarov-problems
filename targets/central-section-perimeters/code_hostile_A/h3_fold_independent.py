"""Hostile audit, item 7: independent construction of the Theorem C fold bodies and check of per(s) = 2 pi.

Method (different from code_A/revolution_branches.py): unknown slope p = R' on two pieces [z*, z*+eps] (fold, root Phi_-) and
[z*+eps, 1] (smooth, root Phi_+); implicit trapezoid in z for R, the memory term
   E(z) = (2/pi) int_{z*}^z p(w)^2 d_z[z M(w,z)] dw,  M(w,z) = int_0^{pi/2} sin^2 psi / sqrt(R(w)^2 + p(w)^2 (z^2-w^2) sin^2 psi) dpsi,
by the trapezoid rule on each piece (corner at z*+eps is a grid node, one-sided slopes stored), p_{j+1} = Phi_{+-}(z_{j+1}, R_{j+1}, E_{j+1})
solved by fixed-point iteration. Then:
  (i)   per(s) = int_0^{2pi} sqrt(R(s sin t)^2 + s^2 cos^2 t R'(s sin t)^2) dt by adaptive quadrature (scipy.quad, breakpoints at the
        corner crossings), R, R' from per-piece cubic splines of p (R = exact antiderivative), for 300 values of s in (0,1];
  (ii)  the residual of the integral equation G[R](z) = R - 1 + (2z/pi) int p^2 M dw at 50 points (adaptive quadrature);
  (iii) convergence in the number of grid points; non-convexity (zR)' < 0 on the fold; sup|R-1|; sup|R'|.
Also (iv): a profile with the fold placed on the '+' root (i.e. the ball) as a control, and the claim that switching back to Phi_-
later is possible (two folds).
"""
import sys
import numpy as np
from numpy.polynomial.legendre import leggauss
from scipy.integrate import quad
from scipy.interpolate import CubicSpline

xp, wp = leggauss(40)
psi = (xp + 1) * np.pi / 4
wpsi = wp * np.pi / 4
s2, s4 = np.sin(psi) ** 2, np.sin(psi) ** 4


def dzM_total(Rw, pw, w, z):
    """d/dz [z M(w,z)] = M + z dM/dz, vectorized over w."""
    xi = np.maximum(z * z - w * w, 0.0)
    S = np.sqrt(Rw[:, None] ** 2 + (pw[:, None] ** 2 * xi[:, None]) * s2[None, :])
    M = (s2[None, :] / S) @ wpsi
    dM = -z * pw ** 2 * ((s4[None, :] / S ** 3) @ wpsi)
    return M + z * dM


def Mfun(Rw, pw, w, z):
    xi = np.maximum(z * z - w * w, 0.0)
    S = np.sqrt(Rw[:, None] ** 2 + (pw[:, None] ** 2 * xi[:, None]) * s2[None, :])
    return (s2[None, :] / S) @ wpsi


def roots(z, R, E):
    disc = 1 - 2 * z * E / R
    if disc < 0:
        raise ValueError(f"complex roots at z={z}")
    return (R / z) * (-1 + np.sqrt(disc)), (R / z) * (-1 - np.sqrt(disc))


def solve(zs, schedule, N):
    """schedule: list of (z_end, branch) pieces starting at zs; branch '+' or '-'. Returns list of pieces (z, R, p)."""
    pieces = []
    z0, R0 = zs, 1.0
    for (z1, br) in schedule:
        n = max(8, int(round(N * (z1 - z0) / (1 - zs))))
        z = np.linspace(z0, z1, n + 1)
        h = z[1] - z[0]
        R = np.zeros(n + 1); p = np.zeros(n + 1)
        R[0] = R0

        def E_at(zz, j, pj, Rj):
            tot = 0.0
            for (zq, Rq, pq) in pieces:
                wts = np.full(len(zq), zq[1] - zq[0]); wts[0] /= 2; wts[-1] /= 2
                tot += np.sum(wts * pq ** 2 * dzM_total(Rq, pq, zq, zz))
            if j > 0:
                zc = z[:j + 1]; Rc = np.append(R[:j], Rj); pc = np.append(p[:j], pj)
                wts = np.full(j + 1, h); wts[0] /= 2; wts[-1] /= 2
                tot += np.sum(wts * pc ** 2 * dzM_total(Rc, pc, zc, zz))
            return 2 / np.pi * tot

        E0 = E_at(z0, 0, 0.0, R0)
        rp, rm = roots(z0, R0, E0)
        p[0] = rp if br == '+' else rm
        for j in range(n):
            pj, Rj = p[j], R[j]
            for _ in range(60):
                Rn = R[j] + h * (p[j] + pj) / 2
                En = E_at(z[j + 1], j + 1, pj, Rn)
                rp, rm = roots(z[j + 1], Rn, En)
                pn = rp if br == '+' else rm
                if abs(pn - pj) < 1e-14:
                    break
                pj = pn
            p[j + 1] = pn
            R[j + 1] = R[j] + h * (p[j] + pn) / 2
        pieces.append((z, R, p))
        z0, R0 = z1, R[-1]
    return pieces


def make_profile(zs, pieces):
    splines = []
    for (z, R, p) in pieces:
        cs = CubicSpline(z, p)
        anti = cs.antiderivative()
        splines.append((z[0], z[-1], cs, anti, R[0]))

    def RRp(x):
        x = abs(x)
        if x <= zs:
            return 1.0, 0.0
        for (a, b, cs, anti, R0) in splines:
            if x <= b + 1e-15:
                return R0 + anti(x) - anti(a), float(cs(x))
        a, b, cs, anti, R0 = splines[-1]
        return R0 + anti(b) - anti(a), float(cs(b))
    return RRp, [sp[1] for sp in splines]


def per(s, RRp, corners):
    def f(t):
        R, Rp = RRp(s * np.sin(t))
        return np.sqrt(R * R + (s * np.cos(t) * Rp) ** 2)
    brk = [np.arcsin(c / s) for c in corners if c < s]
    val, err = quad(f, 0, np.pi / 2, points=brk if brk else None, limit=400, epsabs=1e-13, epsrel=1e-13)
    return 4 * val


def G_resid(z, RRp, zs):
    R, _ = RRp(z)
    if z <= zs:
        return R - 1.0

    def integrand(w):
        Rw, pw = RRp(w)
        return pw ** 2 * Mfun(np.array([Rw]), np.array([pw]), np.array([w]), z)[0]
    val, _ = quad(integrand, zs, z, limit=400, epsabs=1e-13, epsrel=1e-12)
    return R - 1 + 2 * z / np.pi * val


def report(zs, eps, N, schedule=None, label=""):
    if schedule is None:
        schedule = [(zs + eps, '-'), (1.0, '+')]
    pieces = solve(zs, schedule, N)
    RRp, ends = make_profile(zs, pieces)
    corners = [zs] + ends[:-1]
    svals = np.linspace(0, 1, 301)[1:]
    errs = np.array([per(s, RRp, corners) - 2 * np.pi for s in svals])
    zg = np.linspace(zs, 1, 51)[1:]
    gres = max(abs(G_resid(z, RRp, zs)) for z in zg)
    allR = np.concatenate([P[1] for P in pieces]); allp = np.concatenate([P[2] for P in pieces])
    allz = np.concatenate([P[0] for P in pieces])
    zRp = allR + allz * allp
    print(f"{label} z*={zs} eps={eps} N={N}: max_s|per-2pi|={np.max(np.abs(errs)):.2e} (at s={svals[np.argmax(np.abs(errs))]:.3f}); "
          f"max|G|={gres:.2e}; sup|R-1|={np.max(np.abs(allR-1)):.4f}; min R={allR.min():.4f}; max R={allR.max():.4f}; "
          f"min (zR)'={zRp.min():+.4f}; max|R'|={np.max(np.abs(allp)):.3f}; R(1)={allR[-1]:.5f}", flush=True)
    return pieces


if __name__ == "__main__":
    for N in [200, 400, 800]:
        report(0.5, 0.05, N)
    report(0.3, 0.01, 800)
    report(0.8, 0.01, 800)
    report(0.5, 0.1, 800)
    report(0.5, 0.002, 1600)
    print("control: all '+' (must give the unit sphere)")
    report(0.5, 0.05, 400, schedule=[(1.0, '+')], label="[control]")
    print("two folds (branch switches - + - +)")
    try:
        report(0.4, 0.02, 800, schedule=[(0.42, '-'), (0.7, '+'), (0.72, '-'), (1.0, '+')], label="[two folds]")
    except ValueError as e:
        print("  two folds:", e)
    print("fold attached directly at z*=0.05 (near the equator)")
    report(0.05, 0.005, 1600)

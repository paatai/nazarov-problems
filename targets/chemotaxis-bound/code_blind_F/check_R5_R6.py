"""Light numerical evidence for blind_reconstruction_F.md (evidence only, not proof).

(1) R6: E_1 tau_{r1} = phi(1) = int_{r1}^1 M(z)/m(z) dz, M(z) = int_z^infty m, compared with
    the analytic bound of Section R6 of the report.
(2) R5: sqrt(v) * D_v(r1, rho) for v in [8/gamma, 1/100], rho in [r1 - 0.036 sqrt(v), r1],
    computed with a conservative implicit finite-volume scheme for u = e^{H(0)} q_v(r1, .),
    i.e. du/dt = m^{-1} (m u')' (weight m = r e^{H}); compared with c3 = 0.075.
(3) R1 constants: the Gamma-density window constant c0 (claimed >= 0.0195) and the
    absolute constant C16 = sup_{gamma >= 100} eps16(gamma) of the tail/lag step (Section R4).
"""
import numpy as np
from scipy import integrate, linalg, special

R1 = 2 ** -0.5


def H_minus_H0(r, g):
    """H(r) - H(0) for the potential (4.11)."""
    r = np.asarray(r, dtype=float)
    out = np.zeros_like(r)
    mid = (r > R1) & (r <= 1)
    out[mid] = -(g / 2) * ((r[mid] ** 2 - R1 ** 2) / 2 - R1 ** 2 * np.log(r[mid] / R1))
    h1 = -(g / 2) * ((1 - R1 ** 2) / 2 - R1 ** 2 * np.log(1 / R1))
    big = r > 1
    out[big] = h1 - (g / 4) * np.log(r[big])
    return out


def E1_tau(g):
    def logm(y):
        return np.log(y) + H_minus_H0(np.array([y]), g)[0]

    lm1 = logm(1.0)  # int_1^infty m = 4 m(1)/(gamma-8)

    def M_over_m(z):
        lz = logm(z)
        f = lambda y: np.exp(logm(y) - lz)
        pts = [z + k / np.sqrt(g) for k in (1, 3, 10) if z + k / np.sqrt(g) < 1]
        val, _ = integrate.quad(f, z, 1.0, points=pts or None, limit=400)
        return val + np.exp(lm1 - lz) * 4 / (g - 8)

    pts = [R1 + k / g for k in (1, 10, 100) if R1 + k / g < 1]
    val, _ = integrate.quad(M_over_m, R1, 1.0, points=pts, limit=400)
    return val


def E1_tau_bound(g):
    k = g * (1 + R1) / 2
    return (2 * np.sqrt(2) * np.exp(1 / k) * np.sqrt(2 * np.pi) * k ** -1.5
            + np.log(g / (4 * np.sqrt(2))) / k + 4 * (1 - R1) / (g - 8))


def radial_kernel_check(g, h, dt, vs):
    """Return list of (v, min_rho sqrt(v) D_v(r1, rho), sqrt(v) D_v(r1, r1))."""
    rmax = 1.0
    rr = np.linspace(R1, 3.0, 20001)
    hh = H_minus_H0(rr, g)
    rmax = rr[np.argmax(hh < -600)] if np.any(hh < -600) else 3.0
    N = int(np.ceil(rmax / h))
    rc = (np.arange(N) + 0.5) * h
    rf = np.arange(1, N) * h
    mc = rc * np.exp(H_minus_H0(rc, g))
    mf = rf * np.exp(H_minus_H0(rf, g))
    # (Mdiag + dt K) u_new = Mdiag u_old, K tridiagonal with face weights mf/h
    Md = mc * h
    w = mf / h
    diag = Md.copy()
    diag[:-1] += dt * w
    diag[1:] += dt * w
    ab = np.zeros((3, N))
    ab[0, 1:] = -dt * w
    ab[1] = diag
    ab[2, :-1] = -dt * w
    u = np.zeros(N)
    i0 = int(R1 // h)
    u[i0] = 1.0 / (mc[i0] * h)
    t = 0.0
    out = []
    for v in sorted(vs):
        nsteps = int(round((v - t) / dt))
        for _ in range(nsteps):
            u = linalg.solve_banded((1, 1), ab, Md * u, check_finite=False)
        t += nsteps * dt
        sel = (rc >= R1 - 0.036 * np.sqrt(t)) & (rc <= R1)
        D = u[sel] * np.exp(H_minus_H0(rc[sel], g))
        out.append((t, np.sqrt(t) * D.min(), np.sqrt(t) * u[i0]))
    return out


def gamma_window_c0(mu):
    """min over y0 in [2 mu T', 2 mu T'(1+1/mu)], t in [T'(1-mu^-1/2), T'] of f_{T0}(t) T'/gamma^{1/2}."""
    gam = 8 * mu
    Tp = 1.0  # scale invariant: f(t) T' depends only on y0/T', t/T'
    best = np.inf
    for y0 in np.linspace(2 * mu * Tp, 2 * mu * Tp * (1 + 1 / mu), 21):
        t = np.linspace(Tp * (1 - mu ** -0.5), Tp, 401)
        x = y0 / (2 * t)
        logg = (mu - 1) * np.log(x) - x - special.gammaln(mu)
        f = np.exp(logg) * x / t
        best = min(best, (f * Tp / np.sqrt(gam)).min())
    return best


def eps16(g):
    k = g * (1 + R1) / 2
    vstar = k / np.sqrt(g) - np.sqrt(2)
    t = 1 / 16 - 16 / g ** 2
    a1 = R1 + g ** -0.5
    x = vstar * t - (1 - a1)
    if x <= 0:
        return np.inf
    top = (1 - a1) * vstar / np.expm1(g / 4 - 1 - vstar)
    return 0.0915 * g ** 2 * (top + 0.5 * np.exp(-x ** 2 / (4 * t)))


if __name__ == "__main__":
    print("R6: gamma, E_1 tau * gamma/log gamma (quadrature), analytic bound * gamma/log gamma")
    for g in [100, 1e3, 1e4, 1e5, 1e6]:
        e = E1_tau(g)
        print(f"  {g:9.0f}  {e * g / np.log(g):.4f}  {E1_tau_bound(g) * g / np.log(g):.4f}")

    print("R1: Gamma-window constant c0 (claimed >= 0.0195 for mu >= 16)")
    for mu in [16, 50, 125, 1250, 12500, 1.25e5]:
        print(f"  mu={mu:9.0f}  c0_num={gamma_window_c0(mu):.4f}")

    gs = np.concatenate([np.linspace(100, 2000, 1901), np.geomspace(2000, 1e7, 400)])
    vals = np.array([eps16(g) for g in gs])
    print(f"R4: sup eps16 over gamma in [100, 1e7] = {vals.max():.1f} at gamma = {gs[vals.argmax()]:.0f};"
          f" eps16(1e7) = {vals[-1]:.3e}")

    print("R5: gamma, v, min_rho sqrt(v) D_v(r1,rho) on [r1-0.036 sqrt v, r1], sqrt(v) D_v(r1,r1)")
    for g, h, dt in [(1e3, 2e-4, 1e-6), (1e4, 1e-4, 5e-7)]:
        vs = np.geomspace(8 / g, 1e-2, 6)
        for v, mn, dg in radial_kernel_check(g, h, dt, vs):
            print(f"  {g:7.0f}  {v:.5f}  {mn:.4f}  {dg:.4f}")

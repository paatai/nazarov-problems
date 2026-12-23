# Curated by Paata Ivanisvili
"""Evidence only: search for non-elliptic solutions of K_delta = lambda K, p = q = 1.

h(t) = 1 + sum_{k=2}^N a_k cos(2k t)  (a_0 = 1 and a_1 = 0 use up the dilations and, to first
order, the diagonal linear maps).  Residual: area cut off by the line <x,e(t)> = lambda h(t), minus
its mean over t, divided by lambda (so that it does not become trivially small for small lambda).
Least squares from smoothed random unconditional polygons (and square, rhombus, hexagon, octagon);
convexity h+h'' > 0 is enforced by a penalty.
An ellipse with a_1 = 0 is the disc; so by P1 the only zero of the residual is a = 0 or, up to the
linear normalisation, the support function of an ellipse.
"""
import sys
import time
import numpy as np
from scipy.optimize import least_squares

N = 9
K = 2 * np.arange(2, N + 1)
M = 36
T = (np.arange(M) + 0.5) * (np.pi / 2) / M
FINE = np.linspace(-np.pi, 2 * np.pi, 6001)
CF, SF = np.cos(np.outer(FINE, K)), np.sin(np.outer(FINE, K))


def funcs(a, th):
    c, s = np.cos(np.multiply.outer(th, K)), np.sin(np.multiply.outer(th, K))
    return 1 + c @ a, -(s * K) @ a, -(c * K ** 2) @ a


def residual(a, lam, pen=True):
    hF, h1F, h2F = 1 + CF @ a, -(SF * K) @ a, -(CF * K ** 2) @ a
    rho = hF + h2F
    bad = np.minimum(rho - 0.02, 0)
    rho_c = np.maximum(rho, 0.02)
    # boundary points from the (clipped) curvature radius: x' = rho (-sin, cos)
    dt = FINE[1] - FINE[0]
    ix = np.concatenate([[0], np.cumsum(0.5 * dt * (-(rho_c * np.sin(FINE))[1:] - (rho_c * np.sin(FINE))[:-1]))])
    iy = np.concatenate([[0], np.cumsum(0.5 * dt * ((rho_c * np.cos(FINE))[1:] + (rho_c * np.cos(FINE))[:-1]))])
    i0 = np.argmin(np.abs(FINE))
    i1 = np.argmin(np.abs(FINE - np.pi / 2))
    x = ix - ix[i1]
    y = iy - iy[i0]
    sec = np.concatenate([[0], np.cumsum(0.5 * (x[:-1] * y[1:] - x[1:] * y[:-1]))])
    out = np.empty(M)
    for j, t in enumerate(T):
        lin = x * np.cos(t) + y * np.sin(t)
        ht = np.interp(t, FINE, lin)
        lev = lin - lam * ht
        it = np.searchsorted(FINE, t)
        iu = it
        seg = lev[: it + 1]
        iu = np.nonzero(seg < 0)[0][-1]
        fu = lev[iu] / (lev[iu] - lev[iu + 1])
        iv = it + np.nonzero(lev[it:] < 0)[0][0]
        fv = lev[iv - 1] / (lev[iv - 1] - lev[iv])
        ux, uy = x[iu] + fu * (x[iu + 1] - x[iu]), y[iu] + fu * (y[iu + 1] - y[iu])
        vx, vy = x[iv - 1] + fv * (x[iv] - x[iv - 1]), y[iv - 1] + fv * (y[iv] - y[iv - 1])
        su = sec[iu] + fu * (sec[iu + 1] - sec[iu])
        sv = sec[iv - 1] + fv * (sec[iv] - sec[iv - 1])
        out[j] = sv - su - 0.5 * (ux * vy - uy * vx)
    r = (out - out.mean()) / lam
    if pen:
        return np.concatenate([r, 3.0 * bad[::60]])
    return r


def smooth_coeffs(P):
    """Fourier coefficients (frequencies 0,2,4,...,2N) of h_P * Fejer kernel, P = vertices in the first
    quadrant of an unconditional polygon.  The Fejer kernel is >= 0, so the result is a support function."""
    th = np.arange(4096) * 2 * np.pi / 4096
    h = np.max(np.abs(np.outer(P[:, 0], np.cos(th))) + np.abs(np.outer(P[:, 1], np.sin(th))), axis=0)
    c = np.fft.rfft(h).real / 4096
    fr = 2 * np.arange(0, N + 1)
    co = c[fr] * (1 - fr / (2 * N + 2))
    co[1:] *= 2
    return co


def start_from_polygon(P):
    """scale the second axis so that the coefficient of cos(2t) vanishes, and normalise a_0 = 1."""
    lo, hi = 1e-2, 1e2
    for _ in range(80):
        m = np.sqrt(lo * hi)
        if smooth_coeffs(P * np.array([1.0, m]))[1] > 0:
            lo = m
        else:
            hi = m
    co = smooth_coeffs(P * np.array([1.0, np.sqrt(lo * hi)]))
    return co[2:] / co[0]


def random_start(rng):
    m = rng.integers(1, 5)
    P = rng.random((m, 2)) ** rng.choice([0.4, 1.0, 2.0])
    if rng.random() < 0.7:
        P = np.vstack([P, [P[:, 0].max() * rng.uniform(1, 1.5), 0], [0, P[:, 1].max() * rng.uniform(1, 1.5)]])
    return start_from_polygon(P)


SPECIAL = {
    "square": np.array([[1.0, 1.0]]),
    "rhombus": np.array([[1.0, 0.0], [0.0, 1.0]]),
    "hexagon": np.array([[1.0, 0.0], [0.5, np.sqrt(3) / 2]]),
    "octagon": np.array([[1.0, np.sqrt(2) - 1], [np.sqrt(2) - 1, 1.0]]),
}


if __name__ == "__main__":
    budget = float(sys.argv[1]) if len(sys.argv) > 1 else 150
    rng = np.random.default_rng(7)
    t0 = time.time()
    print("residual of the disc:", [float(np.abs(residual(np.zeros(len(K)), l)).max()) for l in (0.1, 0.4, 0.7)])
    lams = [0.08, 0.2, 0.4, 0.6]

    def solve(a0, lam):
        sol = least_squares(residual, a0, args=(lam,), max_nfev=30, x_scale=1.0 / K ** 2)
        x = sol.x
        if np.abs(residual(x, lam, False)).max() > 1e-5:
            x = least_squares(residual, x, args=(lam,), max_nfev=400, x_scale=1.0 / K ** 2, xtol=1e-14, ftol=1e-14).x
        return np.abs(residual(a0, lam, False)).max(), np.abs(residual(x, lam, False)).max(), np.abs(x).max(), np.abs(CF @ a0).max()

    for name, P in SPECIAL.items():
        a0 = start_from_polygon(P)
        for lam in lams:
            r0, r1, am, d0 = solve(a0, lam)
            print(f"start {name:8s} lambda={lam}: sup|h-1| at start {d0:.3f}, residual {r0:.2e} -> {r1:.2e}, |a| at the end {am:.1e}")
    stats = {l: [] for l in lams}
    while time.time() - t0 < budget:
        a0 = random_start(rng)
        for lam in lams:
            stats[lam].append(solve(a0, lam))
    for lam in lams:
        s = np.array(stats[lam])
        conv = s[:, 1] < 1e-5
        print(f"lambda={lam}: starts {len(s)} (sup|h-1|: median {np.median(s[:, 3]):.3f}, max {s[:, 3].max():.3f}), "
              f"converged {conv.sum()}, largest |a| among converged {s[conv, 2].max() if conv.any() else float('nan'):.1e}, "
              f"not converged {(~conv).sum()}, their smallest residual {s[~conv, 1].min() if (~conv).any() else float('nan'):.2e}")

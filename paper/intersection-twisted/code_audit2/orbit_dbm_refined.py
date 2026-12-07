"""Paper audit 2 copy of code/orbit_dbm.py with the grid size read from NGRID (convergence check).

Orbits of ball + thin cylinder bodies in R^3 under I, with exact Banach-Mazur distance to B_3 (evidence only).

Section 8.2 of the paper. Bodies are origin-symmetric and invariant under rotations about e3; the radial function rho is
stored on a Chebyshev-type grid of the colatitude gamma in [0, pi/2]. For u at colatitude alpha the great circle u^perp is
theta(s) with cos(gamma(s)) = sin(alpha) cos(s), so
    rho_{IK}(alpha) = (1/2) int_0^{2 pi} rho(gamma(s))^2 ds = 2 int_0^{pi/2} rho(gamma(s))^2 ds.
After each step the radial function is divided by its mean (beta and d_BM are invariant under dilations).

Exact d_BM(K, B_3): d_BM(K, B_3) = inf{s : E subset K subset sE, E a centred ellipsoid}. For E = {x : x^T M x <= 1} the
conditions E subset K and K subset sE are linear in M, so the feasible set of M is convex and invariant under the symmetry
group of K; averaging over the group gives an optimal M = diag(1, 1, t) up to scaling. Hence
    d_BM(K, B_3) = min_{t > 0} max_g [rho(g) sqrt(q_t(g))] / min_g [rho(g) sqrt(q_t(g))],  q_t(g) = sin^2 g + t cos^2 g,
with g the colatitude. The ratio is quasiconvex in t; a scan in log t followed by golden-section refinement finds the minimum.

Initial body: B_3 union the cylinder Z(r, ell) = {|x'| <= r, |x_3| <= ell} with ell = E0 / (1.5 r^2), i.e. E0 = |Z(r, ell)| / |B_3|.
Usage: python3 orbit_dbm.py r E0 [E0 ...]      e.g.  python3 orbit_dbm.py 0.03 0.925 0.95   (single-threaded, ~10 s)
"""
import os
import sys
import time

os.environ["OMP_NUM_THREADS"] = "1"
os.environ["OPENBLAS_NUM_THREADS"] = "1"
os.environ["MKL_NUM_THREADS"] = "1"

import numpy as np

N = M = int(os.environ.get("NGRID", "6000"))
k = np.arange(N + 1)
G = (np.pi / 2) * (1 - np.cos(np.pi * k / N)) / 2           # colatitude grid on [0, pi/2]
s = (np.pi / 2) * (1 - np.cos(np.pi * np.arange(M + 1) / M)) / 2
ws = np.zeros(M + 1)
ws[1:] += np.diff(s) / 2
ws[:-1] += np.diff(s) / 2
wg = np.zeros(N + 1)
wg[1:] += np.diff(G) / 2
wg[:-1] += np.diff(G) / 2
SING, COSG = np.sin(G), np.cos(G)
SIN2, COS2 = SING ** 2, COSG ** 2
BETA_BALL = 3 * np.pi ** 2 / 4


def evalrho(logrho, gam):
    return np.exp(np.interp(gam, G, logrho))


def I(rho):
    logrho = np.log(rho)
    out = np.empty_like(rho)
    cs = np.cos(s)
    for i in range(0, N + 1, 500):
        al = G[i:i + 500]
        cg = np.clip(np.sin(al)[:, None] * cs[None, :], 0.0, 1.0)
        gam = np.arccos(cg)
        out[i:i + 500] = 2 * (evalrho(logrho, gam) ** 2 * ws[None, :]).sum(axis=1)
    return out


def vol(rho):
    return (4 * np.pi / 3) * (rho ** 3 * SING * wg).sum()


def ratio(rho, logt):
    v = rho * np.sqrt(SIN2 + np.exp(logt) * COS2)
    return v.max() / v.min()


def dbm_axi(rho):
    grid = np.linspace(-30.0, 30.0, 601)
    vals = np.array([ratio(rho, lt) for lt in grid])
    j = int(np.argmin(vals))
    a, b = grid[max(j - 1, 0)], grid[min(j + 1, len(grid) - 1)]
    phi = (np.sqrt(5) - 1) / 2
    c, d = b - phi * (b - a), a + phi * (b - a)
    fc, fd = ratio(rho, c), ratio(rho, d)
    for _ in range(80):
        if fc < fd:
            b, d, fd = d, c, fc
            c = b - phi * (b - a)
            fc = ratio(rho, c)
        else:
            a, c, fc = c, d, fd
            d = a + phi * (b - a)
            fd = ratio(rho, d)
    lt = 0.5 * (a + b)
    return min(ratio(rho, lt), vals[j])


def main():
    r = float(sys.argv[1])
    t0 = time.time()
    print("# checks: spheroid with axis ratio 3 and the cylinder B_2 x [-1, 1]")
    sph = 1.0 / np.sqrt(SIN2 + COS2 / 9.0)
    cyl = np.minimum(1.0 / np.maximum(SING, 1e-300), 1.0 / np.maximum(COSG, 1e-300))
    print(f"#   d_BM(spheroid, B_3) = {dbm_axi(sph):.6f} (exact 1);  d_BM(cylinder, B_3) = {dbm_axi(cyl):.6f}"
          f" (exact sqrt 2 = {np.sqrt(2):.6f});  beta(ball) on the grid = {vol(I(np.ones(N + 1))) / vol(np.ones(N + 1)) ** 2:.9f}"
          f" (exact {BETA_BALL:.9f})")
    for E0 in [float(e) for e in sys.argv[2:]]:
        ell = E0 / (1.5 * r * r)
        rho = np.maximum(1.0, np.minimum(ell / np.maximum(COSG, 1e-300), r / np.maximum(SING, 1e-300)))
        print(f"\n# ball + cylinder: r={r}, ell={ell:.3f}, target E0={E0};"
              f" lower bound min(ell/2, 1/(3r)) = {min(ell / 2, 1 / (3 * r)):.3f} for d_BM at j = 0")
        print(f"{'j':>3s} {'beta(I^j K)':>12s} {'d_BM(I^j K, B_3)':>17s} {'max rho / min rho':>18s}")
        for j in range(14):
            d = dbm_axi(rho)
            rn = I(rho)
            beta = vol(rn) / vol(rho) ** 2
            print(f"{j:3d} {beta:12.6f} {d:17.3f} {rho.max() / rho.min():18.3f}", flush=True)
            rho = rn / rn.mean()
    print(f"# elapsed {time.time() - t0:.1f} s")


if __name__ == "__main__":
    main()

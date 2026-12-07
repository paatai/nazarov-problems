"""Hostile-audit numerics (evidence only) for N107 / constructor A, Section 7.2(c).

Recomputes the axisymmetric ball + thin cylinder orbits of code_A/orbit_axi.py (same transform, imported) and reports, at each
step, the EXACT Banach-Mazur distance to B_3 (up to the grid) instead of the inertia-position upper bound D_j.

For K invariant under rotations about e3 and under x -> -x, the set of quadratic forms M with E_M subset K subset s E_M is
convex and invariant under the symmetry group, so an optimal centred ellipsoid can be taken of the form
M = diag(1, 1, t). Hence
    d_BM(K, B_3) = min_{t > 0}  max_g [rho(g) sqrt(q_t(g))] / min_g [rho(g) sqrt(q_t(g))],   q_t(g) = sin^2 g + t cos^2 g,
with g the colatitude in [0, pi/2]. The ratio is quasiconvex in t (its sublevel sets are convex in M), so a coarse scan in
log t followed by golden-section refinement finds the minimum.

Usage: python3 dbm_orbit.py r E0 [E0 ...]
"""
import os
import sys
import time

os.environ["OMP_NUM_THREADS"] = "1"
os.environ["OPENBLAS_NUM_THREADS"] = "1"
os.environ["MKL_NUM_THREADS"] = "1"

import numpy as np

sys.dont_write_bytecode = True  # code_A/ is read-only for the audit
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "code_A"))
import orbit_axi as oa  # noqa: E402

SIN2, COS2 = oa.SING ** 2, oa.COSG ** 2


def ratio(rho, logt):
    v = rho * np.sqrt(SIN2 + np.exp(logt) * COS2)
    return v.max() / v.min()


def dbm_axi(rho):
    grid = np.linspace(-30.0, 30.0, 601)
    vals = np.array([ratio(rho, lt) for lt in grid])
    k = int(np.argmin(vals))
    a, b = grid[max(k - 1, 0)], grid[min(k + 1, len(grid) - 1)]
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
    return min(ratio(rho, lt), vals[k]), lt


def main():
    r = float(sys.argv[1])
    t0 = time.time()
    for E0 in [float(e) for e in sys.argv[2:]]:
        ell = E0 / (1.5 * r * r)
        rho = np.maximum(1.0, np.minimum(ell / np.maximum(oa.COSG, 1e-300), r / np.maximum(oa.SING, 1e-300)))
        print(f"\n# ball + cylinder: r={r}, ell={ell:.3f}, target E0={E0}; (b1) bound min(ell/2, 1/(3r)) = "
              f"{min(ell / 2, 1 / (3 * r)):.3f}")
        print(f"{'j':>3s} {'beta_j':>12s} {'D_j (upper)':>12s} {'d_BM exact':>11s} {'opt b/a':>10s} {'max rho/ball':>13s}")
        for j in range(14):
            _, D, mx = oa.diagnostics(rho)
            d, lt = dbm_axi(rho)
            rn = oa.I(rho)
            beta = oa.vol(rn) / oa.vol(rho) ** 2
            print(f"{j:3d} {beta:12.6f} {D:12.3f} {d:11.3f} {np.exp(-lt / 2):10.3f} {mx:13.3f}", flush=True)
            rho = rn / rn.mean()
    print(f"# elapsed {time.time() - t0:.1f} s")


if __name__ == "__main__":
    main()

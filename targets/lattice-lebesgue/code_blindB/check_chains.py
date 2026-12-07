"""Numerical sanity checks for blind_reconstruction_B.md (evidence only).

Part A: B1.  For sets W satisfying (H) in a primitive direction pi, compute exactly the C0-free quantity
    S(lam, b) = sum_{j=2}^{floor(lam*s0)} ln(1 + N_j) / (j + 1),
N_j = number of lattice points of lam*W + b on the level pi.k = m0 + j, and compare with the bounds proved:
    S >= (1/3) [ (L - L1)^2 / (2 gamma) - gamma pi^2 / 6 ]   (lam*s0 >= 2, L >= L1),
    S >= L^2 / (48 gamma)                                   (lam >= lam0).
Part B: Lemma Y, d = 2.  For random convex polygons K containing a disc of radius rho, compute
    T = sum_{j=2}^{floor(H)} ln(1 + N_j) / (j + 1)   (levels x1 = m0 + j above the bottom of K)
and compare with (1/12) ((ln rho - beta2)_+)^2, beta2 = ln 4 + pi sqrt(2/3).
Part C: direct Riemann-sum evaluation of the Wiener norm of Z^2 cap lam*W for two cusps.
"""
import math
import sys

import numpy as np

RNG = np.random.default_rng(12345)


def count_int_in(lo, hi):
    """Number of integers in [lo, hi] (vectorised)."""
    return np.maximum(np.floor(hi) - np.ceil(lo) + 1.0, 0.0)


def part_a():
    print("Part A: B1 chain, W = {0 < pi.x <= 1, |tau.x| <= |tau| (pi.x)^gamma}, kappa = 1, s0 = 1")
    worst_ratio_i = math.inf
    worst_ratio_ii = math.inf
    for pi in [(1, 0), (2, 1), (3, -5)]:
        p1, p2 = pi
        tau = (-p2, p1)
        D = math.hypot(p1, p2)
        g, x0, y0 = math.gcd(abs(p1), abs(p2)), None, None
        # Bezout: find k_m with pi.k_m = m via one solution of pi.k = 1
        for a in range(-10, 11):
            for c in range(-10, 11):
                if p1 * a + p2 * c == 1:
                    x0, y0 = a, c
                    break
            if x0 is not None:
                break
        assert g == 1 and x0 is not None
        for gamma in [1.0, 1.5, 2.0, 3.0]:
            kappa, s0 = 1.0, 1.0
            L1 = math.log(D * (2.0 / s0) ** gamma / kappa)
            lam0 = max(math.exp(2 * L1), math.exp(6 * gamma))
            lams = sorted(set([10.0 ** e for e in np.arange(1.0, 7.01, 0.5)] + [lam0 * 1.0001]))
            for lam in lams:
                if lam > 2.0e7:
                    continue
                for _ in range(3):
                    b = RNG.uniform(-5, 5, size=2)
                    mstar = lam * 0.0 + (p1 * b[0] + p2 * b[1])  # u_- = 0
                    m0 = math.floor(mstar)
                    J = int(math.floor(lam * s0))
                    if J < 2:
                        continue
                    j = np.arange(2, J + 1, dtype=np.float64)
                    m = m0 + j
                    s = (m - mstar) / lam
                    # points k = m*(x0,y0) + t*tau, need |tau.(k - b)| <= |tau| lam s^gamma
                    tk = (tau[0] * x0 + tau[1] * y0) * m - (tau[0] * b[0] + tau[1] * b[1])
                    R = D * lam * s ** gamma
                    tt = D * D
                    N = count_int_in((-tk - R) / tt, (-tk + R) / tt)
                    S = float(np.sum(np.log1p(N) / (j + 1.0)))
                    L = math.log(lam)
                    if lam * s0 >= 2 and L >= L1:
                        bound_i = (1 / 3) * ((L - L1) ** 2 / (2 * gamma) - gamma * math.pi ** 2 / 6)
                        if bound_i > 0:
                            worst_ratio_i = min(worst_ratio_i, S / bound_i)
                        assert S >= bound_i - 1e-9, (pi, gamma, lam, S, bound_i)
                    if lam >= lam0:
                        bound_ii = L * L / (48 * gamma)
                        worst_ratio_ii = min(worst_ratio_ii, S / bound_ii)
                        assert S >= bound_ii, (pi, gamma, lam, S, bound_ii)
            print(f"  pi={pi} gamma={gamma}: lam0={lam0:.3g}; checked lam in [10, {min(max(lams), 2e7):.3g}]")
    print(f"  min S/bound(i) over cases with bound(i) > 0: {worst_ratio_i:.3f}  (must be >= 1)")
    print(f"  min S/bound(ii) over cases with lam >= lam0: {worst_ratio_ii:.3f}  (must be >= 1)")


def polygon_slices(V, xs):
    """For a convex polygon with vertices V (counter-clockwise), return [ymin, ymax] of the slices x1 = xs."""
    lo = np.full(xs.shape, np.inf)
    hi = np.full(xs.shape, -np.inf)
    n = len(V)
    for k in range(n):
        (ax, ay), (bx, by) = V[k], V[(k + 1) % n]
        if ax == bx:
            continue
        t = (xs - ax) / (bx - ax)
        ok = (t >= 0) & (t <= 1)
        y = ay + t * (by - ay)
        lo = np.where(ok, np.minimum(lo, y), lo)
        hi = np.where(ok, np.maximum(hi, y), hi)
    return lo, hi


def part_b():
    print("Part B: Lemma Y (d = 2), random convex polygons with inradius >= rho")
    beta2 = math.log(4) + math.pi * math.sqrt(2 / 3)
    worst = math.inf
    trials = 0
    for _ in range(400):
        rho = 10 ** RNG.uniform(1.8, 5.0)
        length = rho * 10 ** RNG.uniform(0.0, 2.0)  # elongation up to 100
        ang = RNG.uniform(0, math.pi)
        kind = RNG.integers(0, 2)
        if kind == 0:  # rectangle of width 2 rho, length 2*length, rotated
            P = np.array([[-length, -rho], [length, -rho], [length, rho], [-length, rho]])
        else:  # triangle containing the disc of radius rho at 0 (circumscribed around the disc)
            phis = np.sort(RNG.uniform(0, 2 * math.pi, size=3))
            while np.max(np.diff(np.r_[phis, phis[0] + 2 * math.pi])) >= math.pi - 0.05:
                phis = np.sort(RNG.uniform(0, 2 * math.pi, size=3))
            # tangent lines n_k . x = rho, vertices = intersections of consecutive tangents
            nrm = np.c_[np.cos(phis), np.sin(phis)]
            P = []
            for k in range(3):
                A = np.array([nrm[k], nrm[(k + 1) % 3]])
                P.append(np.linalg.solve(A, [rho, rho]))
            P = np.array(P)
        c, s = math.cos(ang), math.sin(ang)
        Rm = np.array([[c, -s], [s, c]])
        shift = RNG.uniform(-3, 3, size=2)
        V = P @ Rm.T + shift
        # counter-clockwise order not needed for slicing
        u_minus = V[:, 0].min()
        z1 = shift[0]
        H = z1 - u_minus
        m0 = math.floor(u_minus)
        J = int(math.floor(H))
        if J < 2 or J > 3_000_000:
            continue
        j = np.arange(2, J + 1, dtype=np.float64)
        xs = m0 + j
        lo, hi = polygon_slices([tuple(v) for v in V], xs)
        N = count_int_in(lo, hi)
        T = float(np.sum(np.log1p(N) / (j + 1.0)))
        bound = ((max(math.log(rho) - beta2, 0.0)) ** 2) / 12.0
        trials += 1
        if bound > 0:
            worst = min(worst, T / bound)
        assert T >= bound, (rho, length, ang, kind, T, bound)
    print(f"  {trials} polygons; min T/bound over cases with bound > 0: {worst:.3f} (must be >= 1)")


def wiener_norm_2d(points, over=8):
    """Riemann-sum approximation of int_{T^2} |sum_{k in points} e(k.x)| dx on a grid oversampling the degree."""
    pts = np.asarray(points)
    pts = pts - pts.min(axis=0)
    n1, n2 = pts.max(axis=0) + 1
    N1 = int(2 ** math.ceil(math.log2(over * n1)))
    N2 = int(2 ** math.ceil(math.log2(over * n2)))
    grid = np.zeros((N1, N2), dtype=np.complex128)
    grid[pts[:, 0], pts[:, 1]] = 1.0
    F = np.fft.fft2(grid)
    return float(np.mean(np.abs(F)))


def part_c():
    print("Part C: direct Wiener norms (evidence only); cusp W_g = {0 < x1 <= 1, |x2| <= x1^g}")
    for g in [1.0, 2.0]:
        print(f"  g = {g}")
        for lam in [16, 32, 64, 128, 256]:
            k1 = np.arange(1, lam + 1)
            pts = []
            for a in k1:
                R = lam * (a / lam) ** g
                for c in range(-int(math.floor(R)), int(math.floor(R)) + 1):
                    pts.append((a, c))
            v = wiener_norm_2d(pts, over=8)
            print(f"    lam={lam:4d} |A|={len(pts):7d}  ||A||={v:9.4f}  ||A||/ln^2(lam)={v / math.log(lam) ** 2:.4f}")


if __name__ == "__main__":
    part_a()
    part_b()
    if "--skip-c" not in sys.argv:
        part_c()

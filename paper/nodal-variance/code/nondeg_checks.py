"""Numerical checks of the two-point determinant s_n(rho) and of its planar limit.

Evidence only (Section 8 of the note); nothing here is used in the proofs.

s_n is computed from the block formula of Lemma 6.1(b),
    s_n(rho) = det G_4(rho) * (1 - g(theta)^2),   theta = rho/nu,
in high-precision arithmetic whose working precision grows as rho -> 0, where
det G_4 ~ rho^8.  s_inf is the same expression for the random plane wave:
k = J_0, k' = -J_1, k'' = -J_0 + J_1/rho, g = 2 J_1(rho)/rho.

Grid minima are refined by golden-section search, and interval endpoints are
always evaluated, so that a minimum attained at an endpoint is not missed.

Usage:  python3 nondeg_checks.py > nondeg_checks_output.txt
"""
import mpmath as mp

mp.mp.dps = 40
C1 = mp.mpf(25) / 445906944  # c_1 of Corollary 6.5
RHO1 = mp.mpf("0.0441")  # rho_1 of Lemma 6.4


def legendre_all(n, x):
    """P_n(x), P_n'(x), P_n''(x) by division-free recurrences."""
    P = [mp.mpf(1), x]
    D = [mp.mpf(0), mp.mpf(1)]
    DD = [mp.mpf(0), mp.mpf(0)]
    for k in range(1, n):
        P.append(((2 * k + 1) * x * P[k] - k * P[k - 1]) / (k + 1))
        D.append(D[k - 1] + (2 * k + 1) * P[k])
        DD.append(DD[k - 1] + (2 * k + 1) * D[k])
    return P[n], D[n], DD[n]


def kernel_data(n, rho):
    """k, k', k'', g at distance rho (degree n), at the current precision."""
    nu = mp.sqrt(n * (n + 1))
    th = rho / nu
    c, s = mp.cos(th), mp.sin(th)
    P, dP, ddP = legendre_all(n, c)
    return P, -s / nu * dP, (s * s * ddP - c * dP) / nu ** 2, 2 * dP / nu ** 2


def _det_s(k, k1, k2, g):
    half = mp.mpf(1) / 2
    G4 = mp.matrix([[1, 0, k, k1],
                    [0, half, -k1, -k2],
                    [k, -k1, 1, 0],
                    [k1, -k2, 0, half]])
    return mp.det(G4) * (1 - g * g)


def _extra_digits(rho):
    return int(12 * max(0.0, -float(mp.log10(rho)))) + 20


def s_n(n, rho):
    rho = mp.mpf(rho)
    with mp.workdps(mp.mp.dps + _extra_digits(rho)):
        return +_det_s(*kernel_data(n, rho))


def s_inf(rho):
    rho = mp.mpf(rho)
    with mp.workdps(mp.mp.dps + _extra_digits(rho)):
        j0, j1 = mp.besselj(0, rho), mp.besselj(1, rho)
        return +_det_s(j0, -j1, -j0 + j1 / rho, 2 * j1 / rho)


def odd_ratio(n, rho):
    """(1 - g^2) / (rho^2/21), cf. Lemma 6.2."""
    rho = mp.mpf(rho)
    with mp.workdps(mp.mp.dps + _extra_digits(rho)):
        g = kernel_data(n, rho)[3]
        return +((1 - g * g) * 21 / rho ** 2)


def rho_beta(n, rho):
    """rho * (k^2 + 4k'^2 + 4k''^2 + 4 q^2) with q = g/2, cf. Lemma 6.6."""
    k, k1, k2, g = kernel_data(n, mp.mpf(rho))
    return rho * (k * k + 4 * k1 * k1 + 4 * k2 * k2 + g * g)


def extremum(F, a, b, npts, log=False, sign=1):
    """Minimum (sign=1) or maximum (sign=-1) of F on [a, b]: grid with endpoints + golden section."""
    G = lambda x: sign * F(x)
    a, b = mp.mpf(a), mp.mpf(b)
    if log:
        grid = [a * (b / a) ** (mp.mpf(i) / (npts - 1)) for i in range(npts)]
    else:
        grid = [a + (b - a) * mp.mpf(i) / (npts - 1) for i in range(npts)]
    vals = [G(x) for x in grid]
    i = min(range(npts), key=lambda j: vals[j])
    if i in (0, npts - 1):
        return sign * vals[i], grid[i]
    lo, hi = grid[i - 1], grid[i + 1]
    r = (mp.sqrt(5) - 1) / 2
    x1, x2 = hi - r * (hi - lo), lo + r * (hi - lo)
    f1, f2 = G(x1), G(x2)
    for _ in range(60):
        if f1 < f2:
            hi, x2, f2 = x2, x1, f1
            x1 = hi - r * (hi - lo)
            f1 = G(x1)
        else:
            lo, x1, f1 = x1, x2, f2
            x2 = lo + r * (hi - lo)
            f2 = G(x2)
    x = (lo + hi) / 2
    return sign * min(G(x), vals[i]), x


if __name__ == "__main__":
    tested = list(range(3, 31)) + [40, 60, 100, 200, 400, 800]
    print("Condition (ND_n): minima of s_n(rho)/min(rho,1)^10 on [0.0441, 3] (400 log-spaced points)")
    print("and of s_n on [3, pi nu/2] (mesh < 0.2); s_n(pi nu - rho) = s_n(rho) covers the rest.")
    for n in tested:
        nu = mp.sqrt(n * (n + 1))
        m1, r1 = extremum(lambda r: s_n(n, r) / min(r, 1) ** 10, RHO1, 3, 400, log=True)
        L = mp.pi * nu / 2 - 3
        m2, r2 = extremum(lambda r: s_n(n, r), 3, mp.pi * nu / 2, max(400, int(5 * L) + 2))
        print(f"  n={n:4d}:  {mp.nstr(m1, 5):>11} at rho = {mp.nstr(r1, 5):<8} {mp.nstr(m2, 4):>9} at rho = {mp.nstr(r2, 5)}")
    print("  s_n(1) for n = 100, 400, 800, 6400: "
          + ", ".join(mp.nstr(s_n(n, 1), 6) for n in [100, 400, 800, 6400]))
    print()

    print("Lemma 6.2: min over rho in (0, sqrt 6] of (1 - g^2)/(rho^2/21)")
    worst = min((extremum(lambda r: odd_ratio(n, r), "1e-3", mp.sqrt(6), 300, log=True) + (n,)
                 for n in tested), key=lambda x: x[0])
    print(f"  {mp.nstr(worst[0], 5)} at n = {worst[2]}, rho = {mp.nstr(worst[1], 5)}")
    print("Corollary 6.5: min over rho in [1e-4, 0.0441] of s_n/(c_1 rho^10)")
    worst = min((extremum(lambda r: s_n(n, r) / (C1 * r ** 10), "1e-4", RHO1, 120, log=True) + (n,)
                 for n in tested), key=lambda x: x[0])
    print(f"  {mp.nstr(worst[0], 5)} at n = {worst[2]}, rho = {mp.nstr(worst[1], 5)}")
    print("Lemma 6.6: max over rho in [40, pi nu/2] of rho * beta (the lemma uses 14.49)")
    with mp.workdps(20):
        best = max((extremum(lambda r: rho_beta(n, r), 40, mp.pi * mp.sqrt(n * (n + 1)) / 2,
                             max(400, int(5 * mp.pi * n / 2)), sign=-1) + (n,)
                    for n in [25, 26, 30, 40, 60, 100, 200, 400, 800]), key=lambda x: x[0])
    print(f"  {mp.nstr(best[0], 5)} at n = {best[2]}, rho = {mp.nstr(best[1], 5)}")
    print()

    print("Random plane wave: minima of s_inf")
    print(f"  s_inf(1) = {mp.nstr(s_inf(1), 8)}")
    for a, b in [(1, 5), (5, 20), (20, 60), (60, 200)]:
        m, r = extremum(s_inf, a, b, 40 * (b - a) + 1)
        print(f"  min over [{a},{b}] = {mp.nstr(m, 5)} at rho = {mp.nstr(r, 5)}")

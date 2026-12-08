"""Hostile audit N146: independent checks of Theorem 3 of constructor_B_N146.md (evidence only).

mu_m = m delta_0 + rho, rho = lambda_K - m nu~ with density (1/(pi x)) sqrt((x-m^2)/(1-x)) on K = [m^2, 1].
Independent of the constructor's code: (A) raw-variable tanh-sinh quadrature of U^rho, split at the evaluation
point, with the constant C_m = log(4/(1-m^2)) - m*A derived by hand from Fact E (U^{lambda_K'}(0) = log((m^-2-1)/4) + A);
(B) the closed form u = a - m b only for comparison; (C) inclusions (7.1) and consequences (a), (b) on a grid,
using bisection on the quadrature-free closed form after (A) has validated it; (D) an atomic (polynomial) discretisation.
"""
import mpmath as mp

mp.mp.dps = 30


def dens(s, m):
    return mp.sqrt(max(s - m * m, 0) / (1 - s)) / (mp.pi * s)


def U_rho(y, m):
    a, b = m * m, mp.mpf(1)
    f = lambda s: mp.log(abs(y - s)) * dens(s, m)
    if a < y < b:
        return mp.quad(f, [a, y, b])
    return mp.quad(f, [a, b])


def A_of(m):
    return mp.acosh((1 + m * m) / (1 - m * m))


def u_quad(y, m):
    C = mp.log(4 / (1 - m * m)) - m * A_of(m)
    return m * mp.log(y) + U_rho(y, m) + C


def u_closed(x, m):
    x0 = m * m
    if x >= x0:
        return mp.mpf(0)
    a = mp.acosh((1 + x0 - 2 * x) / (1 - x0))
    tp = (2 * x0 - x * (1 + x0)) / (x * (1 - x0))
    return a - m * mp.acosh(tp)


def x_level(t, m):
    lo, hi = mp.log(m * m) - 2 * t / m - 20, mp.log(m * m)
    for _ in range(200):
        mid = (lo + hi) / 2
        if u_closed(mp.e ** mid, m) <= -t:
            lo = mid
        else:
            hi = mid
    return mp.e ** lo


if __name__ == "__main__":
    print("(A) mass of rho (should be 1-m) and u_quad vs closed form / zero on K")
    worst = mp.mpf(0)
    for m in [mp.mpf("0.5"), mp.mpf("0.2"), mp.mpf("0.05")]:
        mass = mp.quad(lambda s: dens(s, m), [m * m, 1])
        print(f"  m={mp.nstr(m,3)}: mass(rho)={mp.nstr(mass,20)}  1-m={mp.nstr(1-m,20)}")
        for y in [m * m * mp.mpf("1e-6"), m * m / 50, m * m / 3, m * m * mp.mpf("0.9"), m * m * mp.mpf("0.999"),
                  m * m * mp.mpf("1.001"), (1 + m * m) / 2, mp.mpf("0.97")]:
            uq, uc = u_quad(y, m), u_closed(y, m)
            worst = max(worst, abs(uq - uc))
            print(f"    y={mp.nstr(y,6):>12s} u_quad={mp.nstr(uq,15):>22s} closed={mp.nstr(uc,15):>22s} diff={mp.nstr(uq-uc,3)}")
    print(f"  worst |u_quad - closed| = {mp.nstr(worst,3)}")

    print("(B) incomplete-polynomial density check: rho/(1-m) vs (1/(pi(1-m)x))sqrt((x-m^2)/(1-x)) is the same formula;"
          " max of u on fine grid of (0,m^2) (must be < 0):")
    mp.mp.dps = 80
    for m in [mp.mpf("0.5"), mp.mpf("0.1"), mp.mpf("0.003")]:
        # u ~ -const (m^2-x)^{3/2} at m^2 (f(0)=f'(0)=f''(0)=0), so m^2-x >= 1e-20 m^2 is resolvable at 80 digits
        pts = [m * m * (1 - mp.mpf(10) ** (-k / mp.mpf(4))) for k in range(1, 81)]
        pts += [m * m * mp.mpf(j) / 2000 for j in range(1, 2000)]
        vals = [(mp.re(u_closed(x, m)), x) for x in pts]
        mx, xm = max(vals)
        y = m * m * (1 - mp.mpf(10) ** -20)
        print(f"  m={mp.nstr(m,3)}: max of u over 2079 points of (0,m^2) (m^2-x down to 1e-20 m^2): {mp.nstr(mx,6)}"
              f" at 1-x/m^2={mp.nstr(1 - xm/(m*m),3)}; u/(m^2-x)^1.5 at 1-x/m^2=1e-20: {mp.nstr(mp.re(u_closed(y, m))/(m*m-y)**1.5,6)}")
    mp.mp.dps = 30

    print("(C) inclusions (7.1) and bounds (a), (b) on a grid")
    bad = 0
    tot = 0
    worst_a = mp.mpf(0)
    worst_b = mp.mpf(0)
    for m in [mp.mpf(s) for s in ["0.5", "0.3", "0.1", "0.03", "0.01", "0.001"]]:
        for t in [mp.mpf(s) for s in ["0.001", "0.01", "0.1", "0.5", "1", "3", "10"]]:
            xt = x_level(t, m)
            lo = m * m * mp.e ** (-4 - t / m)
            hi = mp.mpf(16) / 3 * m * m * mp.e ** (-t / m)
            tot += 1
            if not (lo <= xt <= hi):
                bad += 1
                print("   VIOLATION (7.1):", m, t, lo, xt, hi)
        for c in [mp.mpf(s) for s in ["0.1", "0.5", "0.9"]]:
            for d in [mp.mpf(s) for s in ["0.01", "0.3", "1", "5"]]:
                xE, xc = x_level(d, m), x_level(c * d, m)
                ra = xc / (mp.mpf(16) / 3 * mp.e ** (4 * c) * m ** (2 * (1 - c)) * xE ** c)
                worst_a = max(worst_a, ra)
                if m * (4 + 2 * mp.log(1 / m)) <= d:
                    rb = xc / (1200 * (d / mp.log(1 / xE)) ** (2 * (1 - c)) * xE ** c)
                    worst_b = max(worst_b, rb)
    print(f"  (7.1): {tot} (m,t) pairs, violations: {bad}")
    print(f"  (a): max of LHS/RHS = {mp.nstr(worst_a,6)} (must be <= 1)")
    print(f"  (b): max of LHS/RHS = {mp.nstr(worst_b,6)} (must be <= 1)")

    print("(D) atomic discretisation: n atoms, m n at 0, (1-m)n at mid-quantiles of rho/(1-m); compare level points")
    import numpy as np
    for mf, n in [(0.1, 4000), (0.05, 20000)]:
        k0 = int(round(mf * n))
        N = n - k0
        # rho([m^2, s]) = (2/pi)(phi - m arctan(tan(phi)/m)), s = m^2 + (1-m^2) sin^2 phi
        Fphi = lambda ph: (2 / np.pi) * (ph - mf * np.arctan(np.tan(ph) / mf)) / (1 - mf)
        target = (np.arange(N) + 0.5) / N
        lo, hi = np.zeros(N), np.full(N, np.pi / 2)
        for _ in range(60):
            mid = (lo + hi) / 2
            below = Fphi(mid) < target
            lo = np.where(below, mid, lo)
            hi = np.where(below, hi, mid)
        qsf = mf * mf + (1 - mf * mf) * np.sin((lo + hi) / 2) ** 2

        def un(x):
            return (k0 * np.log(x) + np.sum(np.log(np.abs(x - qsf)))) / n

        grid_in = np.geomspace(1e-200, mf * mf, 3000, endpoint=False)
        grid_K = np.linspace(mf * mf, 1, 3000)
        vin = np.array([un(x) for x in grid_in])
        vK = np.array([un(x) for x in grid_K])
        Mx = max(vin.max(), vK.max())
        print(f"  m={mf}, n={n}: max on (0,m^2) minus max on K = {vin.max() - vK.max():.3e} (should be < 0)")
        Cm = float(mp.log(4 / (1 - mp.mpf(mf) ** 2)) - mf * A_of(mp.mpf(mf)))
        sel = grid_in < 0.9 * mf * mf
        dif = max(abs(vin[i] + Cm - float(u_closed(mp.mpf(grid_in[i]), mp.mpf(mf)))) for i in range(0, 3000, 7) if sel[i])
        print(f"    un-renormalised: max |discrete potential + C_m - u_m| on (0, 0.9 m^2) = {dif:.3e}; "
              f"discrete max on [0,1] + C_m = {Mx + Cm:.3e} (continuous max = 0)")
        for t in [0.05, 0.2, 0.5, 1.0]:
            xt_disc = grid_in[vin - Mx <= -t].max()
            xt_cont = float(x_level(mp.mpf(t), mp.mpf(mf)))
            print(f"    t={t}: discrete level point {xt_disc:.5g}, continuous x_t {xt_cont:.5g}, ratio {xt_disc / xt_cont:.4f}")

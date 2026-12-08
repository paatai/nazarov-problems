r"""Audit 2: independent numerical checks of Section 4 (examples), Theorem 1.1(b), Theorem 1.4(a) and Lemma 3.1.

(1) The family is computed from the Green-function form u_m = g(.,inf) - m g(.,0), Omega_m = C^ \ [m^2,1]
    (Joukowski formulas, g(.,0) via z -> 1/z), and compared with a direct quadrature of U^{mu_m} + C_m,
    mu_m = m delta_0 + nu_m, d nu_m = sqrt(x-m^2)/(pi x sqrt(1-x)) dx, at real and complex points.
(2) x_t(m) is found by bisection in log x on the Green form; Proposition 4.10 is tested by sign changes,
    and r = f_m/(s_m^c L_m^{-2(1-c)}) is compared with B = (e^4/4)^c (delta+3)^{2(1-c)} and with (2 delta/e)^{2(1-c)}.
(3) Step 2 (every s <= (4/27)e^{-2 delta} occurs), Theorem 1.1(a) on the family, Theorem 1.4(a) examples.
(4) Lemma 3.1 on random discrete admissible potentials with compact K = F_delta(u) cap I (grid).
"""
import random
import mpmath as mp
import numpy as np

mp.mp.dps = 40
E = mp.e


def g_slit(z, a, b):
    """Green function of C^ \\ [a,b] with pole at infinity."""
    w = (2 * z - a - b) / (b - a)
    r = w + mp.sqrt(w - 1) * mp.sqrt(w + 1)
    return mp.log(abs(r))


def u_green(z, m):
    m = mp.mpf(m)
    return g_slit(z, m * m, 1) - m * g_slit(1 / z, 1, 1 / (m * m))


def u_real(x, m):
    """u_m on (0, m^2) from the Green form, real arithmetic (acosh of the Joukowski argument)."""
    m = mp.mpf(m)
    return mp.acosh((1 + m * m - 2 * x) / (1 - m * m)) - m * mp.acosh((2 / x - 1 - 1 / (m * m)) / (1 / (m * m) - 1))


def u_quad(z, m):
    m = mp.mpf(m)
    Cm = mp.log(4 / (1 - m * m)) - m * mp.log((1 + m) / (1 - m))
    # t = 1 - v^2 removes the 1/sqrt(1-t) singularity; density becomes 2 sqrt(1-m^2-v^2)/(pi (1-v^2)) dv
    vmax = mp.sqrt(1 - m * m)
    f = lambda v: mp.log(abs(z - (1 - v * v))) * 2 * mp.sqrt(1 - m * m - v * v) / (mp.pi * (1 - v * v))
    pts = [0, vmax]
    if mp.im(z) == 0 and m * m < mp.re(z) < 1:
        pts = [0, mp.sqrt(1 - mp.re(z)), vmax]
    Unu = mp.quad(f, pts)
    mass = mp.quad(lambda v: 2 * mp.sqrt(1 - m * m - v * v) / (mp.pi * (1 - v * v)), [0, vmax])
    return m * mp.log(abs(z)) + Unu + Cm, mass


def x_t(t, m):
    """unique x in (0,m^2) with u_m(x) = -t, by bisection in y = log x."""
    m = mp.mpf(m); t = mp.mpf(t)
    hi = 2 * mp.log(m)
    lo = hi - t / m - 10
    while u_real(mp.exp(lo), m) > -t:
        lo = hi - 2 * (hi - lo)
    for _ in range(400):
        mid = (lo + hi) / 2
        if u_real(mp.exp(mid), m) > -t:
            hi = mid
        else:
            lo = mid
        if hi - lo < mp.mpf(10) ** (-32) * (1 + abs(lo)):
            break
    return (lo + hi) / 2  # log x_t


def A_m(m):
    m = mp.mpf(m)
    R = (1 + m) / (1 - m)
    return 4 * m * m / (1 - m) ** 2 * R ** (-(1 + m) / m)


def part1():
    print("(1) Green-function form vs direct quadrature of U^{mu_m} + C_m")
    worst, worst_mass, worst_zero = 0, 0, 0
    for m in ("0.5", "0.2", "0.05"):
        m = mp.mpf(m)
        for x in (m * m * mp.mpf("1e-6"), m * m * mp.mpf("0.01"), m * m / 3, m * m * mp.mpf("0.97")):
            uq, mass = u_quad(mp.mpc(x, 0), m)
            worst = max(worst, abs(uq - u_real(x, m)), abs(uq - u_green(mp.mpc(x, 0), m)))
            worst_mass = max(worst_mass, abs(mass - (1 - m)))
        for x in (m * m, (m * m + 1) / 2, mp.mpf("0.999")):
            uq, _ = u_quad(mp.mpc(x, 0), m)
            worst_zero = max(worst_zero, abs(uq))
        for z in (mp.mpc("0.3", "0.2"), mp.mpc("-0.7", "0.05"), mp.mpc("2", "-1"), mp.mpc(m * m / 2, m * m / 5)):
            uq, _ = u_quad(z, m)
            worst = max(worst, abs(uq - u_green(z, m)))
    print(f"    max |quadrature - Green form| (real points in (0,m^2) and complex points) = {mp.nstr(worst, 3)}")
    print(f"    max |nu_m(C) - (1-m)| = {mp.nstr(worst_mass, 3)};  max |u_m| on sample points of [m^2,1] = {mp.nstr(worst_zero, 3)}")
    mono = True
    for m in ("0.5", "0.1", "0.01"):
        m = mp.mpf(m)
        ys = [2 * mp.log(m) - mp.mpf(j) / 7 * (40 / m) for j in range(1, 60)][::-1]
        vals = [u_real(mp.exp(y), m) for y in ys]
        mono &= all(v2 > v1 for v1, v2 in zip(vals, vals[1:])) and vals[-1] < 0
    print(f"    u_m strictly increasing and negative on a log-grid of (0,m^2): {mono}")
    return worst < 1e-25 and worst_mass < 1e-25 and worst_zero < 1e-25 and mono


def part2():
    print("(2) Proposition 4.10 and Theorem 1.1(b) on u_m (B = (e^4/4)^c (delta+3)^{2(1-c)}, lim = (2 delta/e)^{2(1-c)})")
    cs = ["0.05", "0.25", "0.5", "0.75", "0.95"]
    ds = ["0.001", "0.01", "0.1", "1", "5", "30", "100"]
    ms = ["0.5", "0.3", "0.1", "0.03", "0.01", "0.001", "0.0001", "0.000001"]
    cache = {}
    def lx(t, m):
        key = (str(t), str(m))
        if key not in cache:
            cache[key] = x_t(mp.mpf(t), mp.mpf(m))
        return cache[key]
    prop_ok, maxrB, maxmL, kappa_ok = True, mp.mpf(0), -mp.inf, True
    rows = []
    for c in cs:
        c = mp.mpf(c)
        for d in ds:
            d = mp.mpf(d)
            B = (E ** 4 / 4) ** c * (d + 3) ** (2 * (1 - c))
            lim = (2 * d / E) ** (2 * (1 - c))
            for m in ms:
                m = mp.mpf(m)
                ls, lf = lx(d, m), lx(c * d, m)
                for t, l in ((d, ls), (c * d, lf)):
                    lo = mp.log(A_m(m)) - t / m
                    up = min(2 * mp.log(m) - t / m, lo + 12 * mp.exp(-t / m))
                    tol = mp.mpf(10) ** -30 * (1 + abs(l))  # bisection precision in log x
                    prop_ok &= (l >= lo - tol) and (l <= up + tol)
                L = -ls
                logr = lf - c * ls + 2 * (1 - c) * mp.log(L)
                r = mp.exp(logr)
                maxrB = max(maxrB, r / B)
                maxmL = max(maxmL, m * L - d)
                if ls <= -2:
                    kap = 4 ** (-c) * mp.exp(-2 / d) / 32
                    # Theorem 1.1(a) with delta_0 = delta and E = F_delta(u_m): f_m >= kappa phi(s_m)
                    kappa_ok &= lf >= mp.log(kap) + c * ls - 2 * (1 - c) * mp.log(L)
                rows.append((c, d, m, r, B, lim))
    print(f"    Proposition 4.10 two-sided bounds hold at all {len(cache)} computed x_t: {prop_ok}")
    print(f"    over {len(rows)} triples (c, delta, m): max r/B = {mp.nstr(maxrB, 4)} (must be <= 1); "
          f"max (m L_m - delta) = {mp.nstr(maxmL, 4)} (paper: < 3)")
    print(f"    Theorem 1.1(a) (delta_0 = delta) holds on all triples with s_m <= e^-2: {kappa_ok}")
    print("    convergence of r to the limit as m -> 0 (selected rows):")
    print("       c   delta         m              r              lim          B")
    for (c, d, m, r, B, lim) in rows:
        if str(d) in ("0.01", "1.0", "100.0") and str(c) in ("0.25", "0.75") and m in (mp.mpf("0.5"), mp.mpf("0.01"), mp.mpf("0.000001")):
            print(f"    {mp.nstr(c, 3):>5s} {mp.nstr(d, 3):>6s} {mp.nstr(m, 3):>9s} {mp.nstr(r, 8):>14s} {mp.nstr(lim, 8):>14s} {mp.nstr(B, 5):>10s}")
    lim_err = max(abs(r / lim - 1) for (c, d, m, r, B, lim) in rows if m == mp.mpf("0.000001") and d <= 5)
    print(f"    max |r/lim - 1| at m = 1e-6, delta <= 5: {mp.nstr(lim_err, 3)}")
    # threshold of Step 2
    thr_ok = True
    for d in ds:
        d = mp.mpf(d)
        thr_ok &= lx(d, mp.mpf("0.5")) >= mp.log(mp.mpf(4) / 27) - 2 * d
    print(f"    s_(1/2) >= (4/27) e^(-2 delta) for all delta in {ds}: {thr_ok}")
    return prop_ok and maxrB <= 1 and maxmL < 3 and kappa_ok and thr_ok


def part3():
    print("(3) Step 2: solving s_m = s in m (bisection), and Theorem 1.4(a)")
    ok = True
    for c, d in (("0.5", "1"), ("0.1", "0.05"), ("0.9", "20")):
        c, d = mp.mpf(c), mp.mpf(d)
        smax = mp.mpf(4) / 27 * mp.exp(-2 * d)
        for ls_target in (mp.log(smax), mp.log(smax) - 5, mp.mpf(-50), mp.mpf(-2000)):
            if ls_target > mp.log(smax):
                continue
            lo, hi = mp.mpf("1e-8"), mp.mpf("0.5")
            for _ in range(120):
                mid = (lo + hi) / 2
                if x_t(d, mid) > ls_target:
                    hi = mid
                else:
                    lo = mid
            m = (lo + hi) / 2
            ls, lf = x_t(d, m), x_t(c * d, m)
            B = (E ** 4 / 4) ** c * (d + 3) ** (2 * (1 - c))
            r = mp.exp(lf - c * ls + 2 * (1 - c) * mp.log(-ls))
            good = abs(ls - ls_target) < 1e-20 and r <= B
            ok &= good
            print(f"    c={mp.nstr(c,2)} delta={mp.nstr(d,3)} log s={mp.nstr(ls_target,6)}: m={mp.nstr(m,8)}, "
                  f"|log s_m - log s|={mp.nstr(abs(ls-ls_target),2)}, r={mp.nstr(r,5)} <= B={mp.nstr(B,5)}: {good}")
    worst = 0
    for c in ("0.01", "0.3", "0.99"):
        c = mp.mpf(c)
        for a in ("0.4", "0.1", "0.001", "0.00001"):
            a = mp.mpf(a)
            n = int(mp.ceil(mp.log(1 / c) / mp.log((1 - a) / (1 - 2 * a))))
            n = max(n, 1)
            q = (1 - a) ** n
            d = -mp.log(1 - q) / n
            xt = lambda t: 1 - (1 - mp.exp(-n * t)) ** (mp.mpf(1) / n)
            ok &= abs(xt(d) - a) < 1e-28 and xt(c * d) <= 2 * a
            worst = max(worst, xt(c * d) / a)
    print(f"    Theorem 1.4(a): F_delta = [0,a] and |F_(c delta)| <= 2a for c in {{0.01,0.3,0.99}}, "
          f"a in {{0.4,...,1e-5}}; max |F_(c delta)|/a = {mp.nstr(worst, 5)}")
    return ok


def part4():
    print("(4) Lemma 3.1 on random discrete admissible potentials (grid of 200001 points on [0,1])")
    rng = np.random.default_rng(20261208)
    xs = np.linspace(0.0, 1.0, 200001)
    h = xs[1] - xs[0]
    worst, n_cases = -np.inf, 0
    for trial in range(40):
        n = int(rng.integers(3, 25))
        pts = np.concatenate([rng.uniform(0, 1, n // 2), rng.uniform(-0.3, 1.3, n - n // 2)]) \
            + 1j * np.concatenate([np.zeros(n // 2), rng.uniform(-0.2, 0.2, n - n // 2)])
        w = rng.dirichlet(np.ones(n)) * rng.uniform(0.5, 1.0)
        U = np.zeros_like(xs)
        for p, wt in zip(pts, w):
            with np.errstate(divide="ignore"):
                U += wt * np.log(np.abs(xs - p))
        U -= np.max(U[np.isfinite(U)])
        for delta in (0.5, 2.0):
            Fd = U <= -delta
            if Fd.sum() < 50:
                continue
            idx = np.flatnonzero(Fd)
            for _ in range(3):
                i0 = int(rng.choice(idx))
                ell = rng.uniform(0.005, 0.2)
                a, b = max(0.0, xs[i0] - ell * rng.uniform(0, 1)), None
                b = min(1.0, a + ell)
                ell = b - a
                inI = (xs >= a) & (xs <= b)
                k = h * np.count_nonzero(Fd & inI)
                if k <= 20 * h:
                    continue
                R = rng.uniform(2 * ell, max(2 * ell, 1.0))
                M = 2 * np.sqrt(R)
                theta = np.log((R - ell) / ell) / np.log(4 * (R - ell) / k)
                bound = M - (M + delta) * theta
                worst = max(worst, np.max(U[inI & np.isfinite(U)]) - bound)
                n_cases += 1
    print(f"    {n_cases} cases: max over I of u - (M - (M+delta) theta) = {worst:.4f} (must be <= 0)")
    return worst <= 0


if __name__ == "__main__":
    oks = [part1(), part2(), part3(), part4()]
    print("all audit-2 example checks passed:", all(oks))

# Auditor 1: independent recomputation of the numbers in Remark 8.1 and Appendix A of main.tex,
# implemented from the formulas printed in Sections 5.1-5.4 of the paper (not from code/constants_budget.py).
# Test function h(z) = (1-|z|^2)_+^3/12, Delta h = (1-s)(3s-1), s = |z|^2, G = 1, R_0 = 1.01.
# Single-threaded; run:  python3 budget_check.py   (needs numpy, scipy, mpmath)
import os

for v in ("OMP_NUM_THREADS", "OPENBLAS_NUM_THREADS", "MKL_NUM_THREADS"):
    os.environ.setdefault(v, "1")
import math
import mpmath as mp
import numpy as np
from scipy.integrate import quad
from scipy.special import spence

mp.mp.dps = 40
G, R0 = mp.mpf(1), mp.mpf("1.01")
z2, z3 = mp.zeta(2), mp.zeta(3)
sX2 = mp.pi * z3 / 4
sX = mp.sqrt(sX2)
sh2 = sX2 * 2 * mp.pi / 15
C1 = mp.pi * (R0 + mp.sqrt(2)) ** 2
c4 = 2 * mp.exp((z2 * G**2 + 1) / 2)
c5 = 2 * mp.exp(z2 * C1 * G**2 / 8 + mp.mpf(1) / 2)


def eps_lat(l):
    S = mp.fsum(mp.exp(-l * l * j * j / 2) for j in range(1, 13))
    return (1 + 2 * S) ** 2 - 1


def params(lam):
    l = mp.sqrt(6 * mp.log(1 / lam))
    d = lam ** (mp.mpf(1) / 8)
    return l, 2 * l, lam ** (-mp.mpf(1) / 2), d, (1 + d) / d


def conds_I(lam):
    l, w, L, d, q = params(lam)
    e = eps_lat(l)
    lg = mp.log(1 / lam)
    return [
        lam <= mp.e ** -2,
        l >= 3,
        2 * q * lam * l**2 * G <= mp.mpf(1) / 2,
        l * G / L <= mp.mpf(1) / 2,
        16 * mp.sqrt(lam) * l <= 1,
        12 * e * L**2 / l**2 + 2 * e * L * G / l <= mp.mpf(1) / 2,
        12 * e * L**2 / l**2 + 4 * L * G * lam**2 * (lg + mp.mpf("2.1")) / l <= mp.mpf(1) / 2,
        e <= mp.mpf("4.05") * lam**3,
    ]


def etas(lam):
    l, w, L, d, q = params(lam)
    lg = mp.log(1 / lam)
    e1 = 8 * C1 * (mp.mpf("12.15") * lam ** mp.mpf(1.5) / l + 2 * z2 * G**2 * lam ** (mp.mpf(3) / 8) * l**3
                   + mp.mpf("4.05") * lam ** mp.mpf(2.5) * l * G)
    e2 = C1 * (mp.mpf("6.1") * lam / l**2 + G * lam * (lg + mp.mpf("2.1")))
    e3 = mp.pi * G**2 * C1 * lam**10 / (L * w)
    e4 = 138 * c4 ** mp.mpf(1.25) * C1 * mp.sqrt(lam) * l**3
    e5 = (2 * lg + 2) * G * C1 * w * lam ** mp.mpf(1.5)
    e6 = (G**2 * sX2 * (2 * mp.sqrt(2 * mp.pi * R0**2 * C1 * w / L) + 2 * C1 * w / L)
          + mp.pi**3 * G**2 * C1 * lam**12 / (3 * L * w) + C1 * G**2 * (6 * sX * lam + 8 * lam**2))
    return [e1, e2, e3, e4, e5, e6]


def eta_I(lam):
    return lam ** (mp.mpf(1) / 8) + 4 / sh2 * sum(etas(lam))


def eta_II(lam):
    return 138 * c5 ** mp.mpf(1.25) / sh2 * (3 * mp.log(1 / lam)) ** mp.mpf(1.5) * mp.sqrt(lam)


def conds_II(r):
    lp = mp.sqrt(6 * mp.log(r))
    e = eps_lat(lp)
    return [lp >= 3, r >= 8 * lp, lp * G / r <= mp.mpf(1) / 2,
            3 * C1 * e * r**2 / lp**2 + C1 * e * G * r / (2 * lp) <= 1]


def bisect(pred, good, bad, n=200):
    for _ in range(n):
        mid = mp.sqrt(good * bad) if good > 0 and bad > 0 else (good + bad) / 2
        if pred(mid):
            good = mid
        else:
            bad = mid
    return good


def A_corr(t):
    # A(t) = int Delta h(x) Delta h(x + t e_1) dm(x); the angular integral is done in closed form.
    def inner(rho):
        a, b = rho * rho + t * t, 2 * rho * t
        P0, P1, P2 = -3 * a * a + 4 * a - 1, -6 * a * b + 4 * b, -3 * b * b
        if b == 0:
            cs = math.inf if a < 1 else -math.inf
        else:
            cs = (1 - a) / b
        if cs >= 1:
            I0, I1, I2 = 2 * math.pi, 0.0, math.pi
        elif cs <= -1:
            return 0.0
        else:
            ph = math.acos(cs)
            I0, I1, I2 = 2 * (math.pi - ph), -2 * math.sin(ph), (math.pi - ph) - math.sin(2 * ph) / 2
        return (1 - rho * rho) * (3 * rho * rho - 1) * (P0 * I0 + P1 * I1 + P2 * I2) * rho

    brk = [x for x in (abs(1 - t),) if 0 < x < 1]
    return quad(inner, 0, 1, points=brk or None, limit=400, epsabs=1e-13, epsrel=1e-12)[0]


def k_cov(u):
    return 0.25 * spence(1 - math.exp(-u * u))


def Vr_over_r2(r):
    f = lambda u: A_corr(u / r) * k_cov(u) * u
    top = min(2 * r, 9.0)
    pts = [x for x in (r * 1e-3, 1.0, 2.0, 4.0) if x < top]
    return 2 * math.pi * quad(f, 0, top, points=pts, limit=400, epsabs=1e-13, epsrel=1e-11)[0]


if __name__ == "__main__":
    print("s_h^2 = %.6f   (pi^2 zeta(3)/30 = %.6f)" % (sh2, mp.pi**2 * z3 / 30))
    print("C1 = %.4f  c4 = %.4f  c5 = %.3f  c4^(5/4) = %.3f  c5^(5/4) = %.2f" % (C1, c4, c5, c4**1.25, c5**1.25))
    kint = 2 * math.pi * quad(lambda u: k_cov(u) * u, 0, 12, limit=200, epsabs=1e-15)[0]
    print("int k dm = %.12f   pi zeta(3)/4 = %.12f" % (kint, float(sX2)))
    print("A(0) = %.10f   2 pi/15 = %.10f" % (A_corr(0.0), 2 * math.pi / 15))

    # lambda_0: scan a fine log grid, then bisect at the first failure from below.
    grid = [mp.mpf(10) ** (-mp.mpf(k) / 64) for k in range(64 * 2, 64 * 40)]
    ok = [all(conds_I(x)) for x in grid]
    first_ok = next(i for i, v in enumerate(ok) if v)
    assert all(ok[first_ok:]), "conditions (V1)-(V4) not monotone on the grid"
    lam0 = bisect(lambda x: all(conds_I(x)), grid[first_ok], grid[first_ok - 1])
    print("lambda_0 (sup of lambda with V1-V4, l>=3, lambda<=e^-2, eps_l<=4.05 lambda^3) = %.4e" % lam0)
    for x in (grid[first_ok - 1], lam0):
        print("   at lambda=%.4e: %s" % (x, conds_I(x)))

    # r_0': all four conditions of Section 5.2, scanned on a fine grid, then bisected.
    rg = [mp.mpf(5) + mp.mpf(j) / 20 for j in range(20 * 400)] + [mp.mpf(10) ** (mp.mpf(j) / 50) for j in range(140, 400)]
    okr = [all(conds_II(x)) for x in rg]
    j0 = next(i for i, v in enumerate(okr) if v)
    assert all(okr[j0:]), "Regime II conditions not monotone on the grid"
    r0p = bisect(lambda x: not all(conds_II(x)), rg[j0 - 1], rg[j0]) if j0 > 0 else rg[0]
    print("Regime II conditions hold for all grid points r >= %.3f (threshold %.4f); paper: r_0' = 38" % (rg[j0], r0p))

    for lam in (mp.mpf("1e-20"), mp.mpf("1e-25")):
        e = etas(lam)
        print("lambda=%s: eta_I=%.4g eta_II=%.4g  lam^(1/8)=%.3g  (4/s_h^2)eta_i = %s"
              % (mp.nstr(lam, 3), eta_I(lam), eta_II(lam), lam ** 0.125, ", ".join("%.2e" % (4 / sh2 * x) for x in e)))

    lgrid = [mp.mpf(10) ** (-mp.mpf(k) / 64) for k in range(int(-64 * mp.log10(lam0)) + 1, 64 * 120)] + [lam0]
    rat = [(max(eta_I(x), eta_II(x)) / x ** (mp.mpf(1) / 8), x) for x in lgrid]
    Cmax = max(rat)
    print("C = sup max(eta_I, eta_II)/lambda^(1/8) over lambda <= lambda_0 (grid) = %.4g at lambda = %.3e" % Cmax)
    thr = bisect(lambda x: max(eta_I(x), eta_II(x)) <= mp.mpf("0.03"), mp.mpf("1e-40"), mp.mpf("1e-20"))
    print("largest lambda with max(eta_I, eta_II) <= 0.03: %.4e ;  C*lambda^(1/8) <= 0.03 needs lambda <= %.3e"
          % (thr, (mp.mpf("0.03") / Cmax[0]) ** 8))

    print("V_r/r^2 by quadrature (Lemma 2.2(c)) and ratio to s_h^2:")
    for r in (2, 2.6, 3, 5, 8, 10, 30, 38, 100):
        v = Vr_over_r2(r)
        print("   r=%6.1f  V_r/r^2 = %.5f   V_r/(s_h^2 r^2) = %.4f" % (r, v, v / float(sh2)))
    rs = np.concatenate([np.linspace(2.6, 40, 80), np.geomspace(40, 2000, 40)])
    vals = [Vr_over_r2(r) / float(sh2) for r in rs]
    print("   grid r in [2.6, 2000]: min ratio %.4f, nondecreasing: %s" % (min(vals), all(np.diff(vals) >= -1e-9)))

    tau = np.linspace(1e-6, 1 / 15, 2000)
    eta = tau**2 / 16
    b1 = -tau**2 / 2 + eta / 2 * (1 + (1 + tau) ** 2)
    b2 = -1.5 * tau**2 + eta / 2 * ((1 + 2 * tau) ** 2 + (1 + tau) ** 2)
    b3 = 0.5 + 3 * tau + 2.5 * tau**2 + eta / 2 * (1 + tau) ** 2
    print("Lemma 6.1: max b1/tau^2 = %.4f (<= -0.4), max b2/tau^2 = %.4f (<= -1.4), max (b3-1/2-3tau)/tau^2 = %.4f (<= 3)"
          % ((b1 / tau**2).max(), (b2 / tau**2).max(), ((b3 - 0.5 - 3 * tau) / tau**2).max()))

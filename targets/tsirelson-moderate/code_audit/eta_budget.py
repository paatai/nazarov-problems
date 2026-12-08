# Hostile audit, N077: explicit evaluation (evidence only) of the error budget of constructor_A.md, Section 4, for
# h(z) = (1-|z|^2)_+^3 / 12  (C^2, Delta h = (1-s)(3s-1), s=|z|^2, so G = max|Delta h| = 1, R_0 = 1.01).
# The ratio Lambda_r(lambda)/(lambda^2 V_r/2) for c*h at lambda equals that for h at c*lambda, so normalizing G=1 loses nothing.
# Also: V_r/r^2 for this h (to fix r_0), the conditions (V1)-(V5) defining lambda_0, eta_I(lambda) from (4.2), eta_II(r) from (4.3),
# and a sympy check of the Hoelder identities and the algebra of Section 6.
# Single-threaded; run: OMP_NUM_THREADS=1 python3 eta_budget.py
import math
import numpy as np
import mpmath as mp
import sympy as sp

zeta2, zeta3 = math.pi**2 / 6, float(mp.zeta(3))
sigX2 = math.pi * zeta3 / 4
sigX = math.sqrt(sigX2)
G, R0 = 1.0, 1.01
dh = lambda s: np.where(s < 1, (1 - s) * (3 * s - 1), 0.0)
normdh2 = math.pi * 2 / 15  # pi * int_0^1 (1-s)^2 (3s-1)^2 ds
sh2 = sigX2 * normdh2
C1 = math.pi * (R0 + math.sqrt(2)) ** 2
c4 = 2 * math.exp((zeta2 * G * G + 1) / 2)
c5 = 2 * math.exp(zeta2 / 8 * C1 * G * G + 0.5)


def eps_l(l):
    # theta^2 - 1 with theta = 1 + 2s, written as 4s + 4s^2 to avoid cancellation
    a = l * l / 2
    s = sum(math.exp(-a * j * j) for j in range(1, 40))
    return 4 * s + 4 * s * s


def params(lam):
    ell = math.sqrt(6 * math.log(1 / lam))
    w, L, d = 2 * ell, lam ** -0.5, lam ** 0.125
    q = (1 + d) / d
    return ell, w, L, d, q


def conditions(lam):
    ell, w, L, d, q = params(lam)
    e = eps_l(ell)
    lg = math.log(1 / lam)
    return {
        "lam<=e^-2": lam <= math.exp(-2), "ell>=3": ell >= 3, "4ell<=L": 4 * ell <= L,
        "V1": 2 * q * lam * ell**2 * G <= 0.5, "V2": 2 * lam * G <= 1 / 16, "V3": ell * G / L <= 0.5,
        "V4": 16 * lam**0.5 * ell <= 1,
        "V5a": 12 * e * L * L / ell**2 + 2 * e * L * G / ell <= 0.5,
        "V5b": 12 * e * L * L / ell**2 + 4 * L * G * lam**2 * (lg + 2.1) / ell <= 0.5,
        "eps_l<=4.05lam^3": e <= 4.05 * lam**3,
    }


def etas(lam):
    ell, w, L, d, q = params(lam)
    lg = math.log(1 / lam)
    e1 = 8 * C1 * (12.15 * lam**1.5 / ell + 2 * zeta2 * G**2 * lam**0.375 * ell**3 + 4.05 * lam**2.5 * ell * G)
    e2 = C1 * (6.1 * lam / ell**2 + G * lam * (lg + 2.1))
    e3 = 4 * math.pi * G**2 * C1 * lam**10 / (L * w)
    e4 = 138 * c4**1.25 * C1 * lam**0.5 * ell**3
    e5 = (2 * lg + 2) * G * C1 * w * lam**1.5
    e6 = (G**2 * sigX2 * (2 * math.sqrt(2 * math.pi * R0**2 * C1 * w / L) + 2 * C1 * w / L)
          + math.pi**3 / 3 * G**2 * C1 * lam**12 / (L * w) + C1 * G**2 * (6 * sigX * lam + 8 * lam**2))
    es = [e1, e2, e3, e4, e5, e6]
    return lam**0.125 + 8 / sh2 * sum(es), es


def variance_ratio():
    # V_r / r^2 = int A(|y|/r) k(y) dm(y), A(t) = int Delta h(x) Delta h(x + t e_1) dm(x), k(y) = Li2(e^{-|y|^2})/4
    n = 801
    x = np.linspace(-1.05, 1.05, n)
    hx = x[1] - x[0]
    X, Y = np.meshgrid(x, x, indexing="ij")
    D0 = dh(X**2 + Y**2)
    ts = np.linspace(0, 2.1, 211)
    A = np.array([np.sum(D0 * dh((X + t) ** 2 + Y**2)) * hx * hx for t in ts])
    rho = np.linspace(0, 8, 4001)
    kk = np.array([float(mp.polylog(2, mp.e ** (-p * p))) / 4 for p in rho])
    print("  A(0) = %.5f (exact ||Delta h||^2 = %.5f)" % (A[0], normdh2))
    for r in [0.5, 1, 2, 3, 5, 10, 30]:
        Ar = np.interp(rho / r, ts, A, right=0.0)
        val = np.trapezoid(2 * math.pi * rho * Ar * kk, rho)
        print("  r=%-5s V_r/r^2 = %.5f   s_h^2 = %.5f   ratio = %.4f" % (r, val, sh2, val / sh2))


def sympy_checks():
    print("== sympy: Hoelder identities and Section 6 algebra")
    d = sp.symbols("delta", positive=True)
    p, q = 1 + d, (1 + d) / d
    print("  1/p+1/q-1 =", sp.simplify(1 / p + 1 / q - 1), "; p/q-delta =", sp.simplify(p / q - d), "; q/p-1/delta =", sp.simplify(q / p - 1 / d))
    print("  delta/2 - 1/(2(q-1)) =", sp.simplify(d / 2 - 1 / (2 * (q - 1))), "; 1/q - delta/2 = ", sp.factor(sp.simplify(1 / q - d / 2)), "(>=0 iff delta<=1)")
    t, e = sp.symbols("tau eta", positive=True)
    E1 = t + sp.Rational(1, 2) * ((1 + e) - (1 - e) * (1 + t) ** 2)
    E2 = -t * (1 + 3 * t) + sp.Rational(1, 2) * ((1 + e) * (1 + 2 * t) ** 2 - (1 - e) * (1 + t) ** 2)
    E3 = (1 + t) * (1 + 3 * t) - (1 - e) * (1 + t) ** 2 / 2
    print("  E1 =", sp.expand(E1), "\n  E2 =", sp.expand(E2), "\n  E3 =", sp.expand(E3))
    worst = [-1e9, -1e9, -1e9]
    for tv in np.linspace(1e-6, 0.0693, 300):
        ev = (tv / 4) ** 2  # tau = 4 sqrt(eta')
        worst[0] = max(worst[0], float(E1.subs({t: tv, e: ev})) - (-0.5 * tv**2 + 2.5 * ev))
        worst[1] = max(worst[1], float(E2.subs({t: tv, e: ev})) - (-1.5 * tv**2 + 6.5 * ev))
        worst[2] = max(worst[2], float(E3.subs({t: tv, e: ev})) - (0.5 + 12 * math.sqrt(ev) + 42 * ev))
    print("  max over tau in (0, 4*sqrt(3e-4)] of [E1 - bound, E2 - bound, E3 - bound] =", worst, "(all must be <= 0)")
    print("  E1 bound at tau=4sqrt(eta'): -tau^2/2+5eta'/2 =", sp.simplify((-t**2 / 2 + sp.Rational(5, 2) * e).subs(t, 4 * sp.sqrt(e))))
    print("  E2 bound at tau=4sqrt(eta'): -3tau^2/2+13eta'/2 =", sp.simplify((-sp.Rational(3, 2) * t**2 + sp.Rational(13, 2) * e).subs(t, 4 * sp.sqrt(e))))
    s3, dn = sp.symbols("zeta3 normdh", positive=True)
    sig2 = s3 / (16 * sp.pi)
    print("  gef-units: 1/(2 sigma^2 ||Dh||^2) - 8pi/(zeta3 ||Dh||^2) =", sp.simplify(1 / (2 * sig2 * dn**2) - 8 * sp.pi / (s3 * dn**2)))
    print("  s_h^2 = (pi zeta3/4)||Dh||^2 equals (2 pi sigma ||Dh||)^2:", sp.simplify(sp.pi * s3 / 4 * dn**2 - (2 * sp.pi) ** 2 * sig2 * dn**2) == 0)


if __name__ == "__main__":
    print("== test function h=(1-|z|^2)^3/12: G=%.0f R0=%.2f ||Dh||^2=%.5f s_h^2=%.5f C1=%.4f c4=%.4f c5=%.4e" % (G, R0, normdh2, sh2, C1, c4, c5))
    variance_ratio()
    print("== conditions (V1)-(V5) on a log grid of lambda")
    grid = [10.0 ** (-k / 4) for k in range(4, 4 * 80)]
    ok_from = None
    for lam in grid:
        c = conditions(lam)
        if all(c.values()):
            if ok_from is None:
                ok_from = lam
        else:
            if ok_from is not None:
                print("  NON-MONOTONE: fails again at", lam, [k for k, v in c.items() if not v])
                ok_from = None
    print("  all conditions hold for every grid lambda <= lambda_0 = %.3e" % ok_from)
    prev = grid[grid.index(ok_from) - 1]
    print("  at the previous grid point %.3e failing:" % prev, [k for k, v in conditions(prev).items() if not v])
    print("== eta_I(lambda) from (4.2) [rel. error bound in Regime I]")
    for k in [4, 6, 8, 10, 15, 20, 25, 30, 40, 50, 60, 80]:
        lam = 10.0**-k
        tot, es = etas(lam)
        print("  lambda=1e-%-3d eta_I=%.3e  [lam^1/8=%.2e, 8/s_h^2*eta_1..6 = %s]" % (k, tot, lam**0.125, " ".join("%.1e" % (8 / sh2 * x) for x in es)))
    print("== eta_II(r) from (4.3) [rel. error bound in Regime II] and r_0' conditions")
    for r in [1e2, 1e3, 1e4, 1e6, 1e8, 1e10]:
        lp = math.sqrt(6 * math.log(r))
        e = eps_l(lp)
        conds = lp >= 3 and r >= 8 * lp and lp * G / r <= 0.5 and 3 * C1 * e * r * r / lp**2 + C1 * e * G * r / (2 * lp) <= 1
        print("  r=%.0e eta_II=%.3e  r_0' conditions hold: %s" % (r, 138 * c5**1.25 * (6 * math.log(r)) ** 1.5 / (sh2 * r), conds))
    sympy_checks()

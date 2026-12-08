# Evidence only. (1) Numerical checks of the elementary constants used in the paper (Lemmas 2.2, 2.3, 2.5, 3.1, 3.5).
# (2) The explicit error budget of Section 5 for the test function h(z) = (1-|z|^2)_+^3/12:
#     Delta h = (1-s)(3s-1), s = |z|^2, G = 1, R_0 = 1.01, ||Delta h||_2^2 = 2 pi/15.
# Single-threaded; run:  python3 constants_budget.py   (needs numpy, mpmath)
import math
import mpmath as mp
import numpy as np

mp.mp.dps = 30
Z2, Z3, EG = math.pi**2 / 6, float(mp.zeta(3)), 0.5772156649015329


def eps_l(l):
    # eps_l = theta(l^2/2)^2 - 1 = 4S + 4S^2 with S = sum_{j>=1} e^{-l^2 j^2/2} (avoids cancellation)
    S = sum(math.exp(-(l * l / 2) * j * j) for j in range(1, 31))
    return 4 * S + 4 * S * S


def checks():
    print("== elementary constants")
    w = [0.0, 0.0, 0.0]
    for e in [10.0 ** (-k / 4) for k in range(3, 33)] + [0.5]:
        e2 = mp.mpf(e) ** 2
        ce = mp.quad(lambda x: mp.log(1 + e2 / x) * mp.e ** (-x), [0, e2, 1, mp.inf])
        m2 = mp.quad(lambda x: mp.log(1 + e2 / x) ** 2 * mp.e ** (-x), [0, e2, 1, mp.inf])
        w[0] = max(w[0], float(ce / (e2 * (2 * mp.log(1 / mp.mpf(e)) + 2))))
        w[1] = max(w[1], float(m2 / (5 * e2)))
    for a in [10.0 ** (-k / 4) for k in range(3, 41)] + [0.25]:
        am = mp.mpf(a)
        v = mp.log(mp.quad(lambda x: mp.sqrt(1 + am / x) * mp.e ** (-x), [0, am, 1, mp.inf]))
        w[2] = max(w[2], float(v / (am * (mp.log(1 / am) / 2 + 2.07))))
    print("  Lemma 3.1(a),(b),(c): worst ratio (value/bound) = %.3f, %.3f, %.3f   (must be <= 1)" % tuple(w))
    r = [eps_l(l) * math.exp(l * l / 2) for l in np.linspace(3, 12, 901)]
    print("  Lemma 2.3: eps_3 = %.5f;  max over l in [3,12] of eps_l e^{l^2/2} = %.4f  (<= 4.05)" % (eps_l(3), max(r)))
    xs = np.linspace(-0.5, 0.5, 2001)
    xs = xs[xs != 0]
    phi = np.array([math.lgamma(1 + x) + EG * x for x in xs])
    print("  Lemma 2.5: max phi(x)/(zeta(2) x^2) on |x|<=1/2 = %.3f  (<= 1)" % max(phi / (Z2 * xs**2)))
    ik = math.pi / 4 * float(mp.quad(lambda s: mp.polylog(2, mp.e ** (-s)), [0, 1, mp.inf]))
    print("  Lemma 2.2: int k dm = %.12f,  pi zeta(3)/4 = %.12f" % (ik, math.pi * Z3 / 4))
    print("  Lemma 3.5: 8 (4/e)^3 / 6 = %.4f  (<= 4.3)" % (8 * (4 / math.e) ** 3 / 6))


G, R0 = 1.0, 1.01
NDH2 = 2 * math.pi / 15
SX2 = math.pi * Z3 / 4
SX = math.sqrt(SX2)
SH2 = SX2 * NDH2
C1 = math.pi * (R0 + math.sqrt(2)) ** 2
C4 = 2 * math.exp((Z2 * G**2 + 1) / 2)
C5 = 2 * math.exp(Z2 / 8 * C1 * G**2 + 0.5)


def dh(s):
    return np.where(s < 1, (1 - s) * (3 * s - 1), 0.0)


def variance_ratio(rs):
    # V_r / r^2 = int A(|y|/r) k(y) dm(y),  A(t) = int Delta h(x) Delta h(x + t e_1) dm(x),  k(y) = Li_2(e^{-|y|^2})/4
    x = np.linspace(-1.05, 1.05, 701)
    hx = x[1] - x[0]
    X, Y = np.meshgrid(x, x, indexing="ij")
    D0 = dh(X**2 + Y**2)
    ts = np.linspace(0, 2.1, 211)
    A = np.array([np.sum(D0 * dh((X + t) ** 2 + Y**2)) * hx * hx for t in ts])
    rho = np.linspace(0, 8, 2001)
    kk = np.array([float(mp.polylog(2, mp.e ** (-p * p))) / 4 for p in rho])
    out = []
    for r in rs:
        Ar = np.interp(rho / r, ts, A, right=0.0)
        out.append(np.trapezoid(2 * math.pi * rho * Ar * kk, rho) / SH2)
    return A[0], out


def params(lam):
    l = math.sqrt(6 * math.log(1 / lam))
    return l, 2 * l, lam**-0.5, lam**0.125, 1 + lam**-0.125, eps_l(l)


def conditions(lam):
    l, w, L, d, q, el = params(lam)
    lg = math.log(1 / lam)
    return (lam <= math.exp(-2) and l >= 3 and 2 * q * lam * l * l * G <= 0.5 and l * G / L <= 0.5
            and 16 * lam**0.5 * l <= 1
            and 12 * el * L * L / l**2 + 2 * el * L * G / l <= 0.5
            and 12 * el * L * L / l**2 + 4 * L * G * lam**2 * (lg + 2.1) / l <= 0.5)


def etas(lam):
    l, w, L, d, q, el = params(lam)
    lg = math.log(1 / lam)
    e1 = 8 * C1 * (12.15 * lam**1.5 / l + 2 * Z2 * G**2 * lam**0.375 * l**3 + 4.05 * lam**2.5 * l * G)
    e2 = C1 * (6.1 * lam / l**2 + G * lam * (lg + 2.1))
    e3 = math.pi * G**2 * C1 * lam**10 / (L * w)
    e4 = 138 * C4**1.25 * C1 * lam**0.5 * l**3
    e5 = (2 * lg + 2) * G * C1 * w * lam**1.5
    e6 = (G**2 * SX2 * (2 * math.sqrt(2 * math.pi * R0**2 * C1 * w / L) + 2 * C1 * w / L)
          + math.pi**3 / 3 * G**2 * C1 * lam**12 / (L * w) + C1 * G**2 * (6 * SX * lam + 8 * lam**2))
    return lam**0.125 + 4 / SH2 * (e1 + e2 + e3 + e4 + e5 + e6), [e1, e2, e3, e4, e5, e6]


def eta_II_r(r):
    return 138 * C5**1.25 * (6 * math.log(r)) ** 1.5 / (SH2 * r)


def eta_II_lam(lam):
    return 138 * C5**1.25 * (3 * math.log(1 / lam)) ** 1.5 * lam**0.5 / SH2


def r0prime_ok(r):
    lp = math.sqrt(6 * math.log(r))
    e = eps_l(lp)
    return lp >= 3 and r >= 8 * lp and lp * G / r <= 0.5 and 3 * C1 * e * r * r / lp**2 + C1 * e * G * r / (2 * lp) <= 1


def budget():
    print("== test function h=(1-|z|^2)_+^3/12: G=%g R0=%g ||Dh||^2=%.5f s_h^2=%.5f C1=%.3f c4=%.3f c5=%.1f"
          % (G, R0, NDH2, SH2, C1, C4, C5))
    rs = [1, 2, 2.5, 2.6, 2.7, 2.8, 3, 5, 8, 10, 30]
    a0, vr = variance_ratio(rs)
    print("  ||Dh||^2 by quadrature = %.5f" % a0)
    print("  V_r/(s_h^2 r^2): " + "  ".join("r=%g: %.3f" % (r, v) for r, v in zip(rs, vr)))
    print("  V_r/r^2:         " + "  ".join("r=%g: %.4f" % (r, v * SH2) for r, v in zip(rs, vr)))
    grid = [10.0 ** (-k / 8) for k in range(8, 8 * 80)]
    lam0 = None
    for lam in grid:
        if conditions(lam):
            lam0 = lam if lam0 is None else lam0
        elif lam0 is not None:
            print("  conditions fail again at %.3e (non-monotone)" % lam)
            lam0 = None
    print("  conditions of Section 5.1 hold for all grid lambda <= lambda_0 = %.2e" % lam0)
    for k in [5, 10, 15, 20, 25, 30, 40]:
        tot, es = etas(10.0**-k)
        print("  lambda=1e-%d: eta_I=%.3e  (lambda^1/8=%.1e; 4/s_h^2*eta_1..6 = %s)  Regime II bound=%.1e"
              % (k, tot, 10.0 ** (-k / 8), " ".join("%.1e" % (4 / SH2 * x) for x in es), eta_II_lam(10.0**-k)))
    lam3 = max(l for l in grid if l <= lam0 and etas(l)[0] <= 0.03 and eta_II_lam(l) <= 0.03)
    print("  both bounds <= 0.03 for lambda <= %.1e (grid)" % lam3)
    rp = next(r for r in range(3, 10**4) if all(r0prime_ok(x) for x in range(r, r + 2000)))
    print("  Regime II conditions hold for integer r in [%d, %d] (r_0' = %d for this h)" % (rp, rp + 1999, rp))
    print("  r-form of the Regime II bound: " + "  ".join("r=1e%d: %.2e" % (k, eta_II_r(10.0**k)) for k in [4, 6, 8, 10, 12]))
    ch = max(max(etas(l)[0], eta_II_lam(l)) / l**0.125 for l in grid if l <= lam0)
    print("  C_h = sup_{lambda<=lambda_0} max(eta_I, Regime II bound)/lambda^{1/8} = %.2e" % ch)


if __name__ == "__main__":
    checks()
    budget()

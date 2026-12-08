# Paper audit 2 (evidence only). Independent re-derivation of the numerical constants of main.tex, coded from the paper's
# formulas (not from code/constants_budget.py):
#   (1) Lemma 3.1(a)-(c) with scipy quadrature; eps_ell by a direct 2D lattice sum; Lemma 2.6; Lemma 3.5 constant;
#   (2) Lemma 6.1: the three polynomial inequalities on the whole parameter region (exact rational arithmetic on a fine grid
#       and the monotonicity argument);
#   (3) V_r / r^2 for h = (1-|z|^2)_+^3/12 by the Fourier-Bessel formula V_r = r^2 int |FT(Delta h)(eta)|^2 khat(eta/r) d eta,
#       khat(xi) = (pi/4) sum_n n^-3 exp(-pi^2 |xi|^2 / n)   (independent of the real-space quadrature of the paper);
#   (4) the error budget of Section 5 (eta_1..eta_6, eta_I, eta_II, lambda_0, r_0', C) for that h;
#   (5) Lemma 4.2(a): exact value of the double sum over a 5x5 block array versus the bound |B| 8 pi L e^{-w^2/2}/w.
# Single-threaded; run: OMP_NUM_THREADS=1 python3 recheck_constants.py
import os
for v in ("OMP_NUM_THREADS", "OPENBLAS_NUM_THREADS", "MKL_NUM_THREADS"):
    os.environ.setdefault(v, "1")
import math
from fractions import Fraction as Fr
import numpy as np
from scipy import integrate, special

Z2, Z3, EG = math.pi ** 2 / 6, 1.2020569031595942, 0.5772156649015329


def lemma31():
    wa = wb = wc = 0.0
    for e in [10.0 ** (-k / 8) for k in range(3, 70)] + [0.5, 0.45, 0.4]:
        if e > 0.5:
            continue
        b = e * e
        f = lambda x: math.log1p(b / x) * math.exp(-x)
        g = lambda x: math.log1p(b / x) ** 2 * math.exp(-x)
        ca = sum(integrate.quad(f, lo, hi, limit=400, epsabs=0, epsrel=1e-11)[0] for lo, hi in [(0, b), (b, 1), (1, 60)])
        cb = sum(integrate.quad(g, lo, hi, limit=400, epsabs=0, epsrel=1e-11)[0] for lo, hi in [(0, b), (b, 1), (1, 60)])
        wa = max(wa, ca / (b * (2 * math.log(1 / e) + 2)))
        wb = max(wb, cb / (5 * b))
    for a in [10.0 ** (-k / 8) for k in range(4, 90)] + [0.25, 0.24, 0.22]:
        if a > 0.25:
            continue
        h = lambda x: math.sqrt(1 + a / x) * math.exp(-x)
        m = sum(integrate.quad(h, lo, hi, limit=400, epsabs=0, epsrel=1e-11)[0] for lo, hi in [(0, a), (a, 1), (1, 60)])
        wc = max(wc, math.log(m) / (a * (0.5 * math.log(1 / a) + 2.07)))
    # the intermediate claim in (c): e^{-a} + (a/2)(log(1/a)+0.22) + 2 sqrt2 a <= 1 + a(log(1/a)/2 + 2.064)
    wi = max((math.exp(-a) + a / 2 * (math.log(1 / a) + 0.22) + 2 * math.sqrt(2) * a - 1) / (a * (0.5 * math.log(1 / a) + 2.064))
             for a in np.geomspace(1e-12, 0.25, 4000))
    print("Lemma 3.1 (a),(b),(c): worst value/bound = %.4f %.4f %.4f; intermediate step of (c): %.4f (all must be <= 1)"
          % (wa, wb, wc, wi))
    print("  E_1(1) = %.5f (<= 0.22);  1+log^2 2+2log2+2 = %.4f (<= 4.87)" % (special.exp1(1.0), 1 + math.log(2) ** 2 + 2 * math.log(2) + 2))


def eps_direct(l, M=12):
    s = 0.0
    for i in range(-M, M + 1):
        for j in range(-M, M + 1):
            if i or j:
                s += math.exp(-l * l * (i * i + j * j) / 2)
    return s


def misc():
    r = max(eps_direct(l) * math.exp(l * l / 2) for l in np.linspace(3, 10, 141))
    print("Lemma 2.4: eps_3 = %.6f, max_{l in [3,10]} eps_l e^{l^2/2} = %.5f (claims <= 0.045, <= 4.05)" % (eps_direct(3), r))
    xs = np.linspace(-0.5, 0.5, 4001)
    xs = xs[np.abs(xs) > 1e-9]
    ph = np.array([math.lgamma(1 + x) + EG * x for x in xs])
    print("Lemma 2.6: min phi = %.2e (>= 0), max phi/(zeta(2)x^2) = %.4f (<= 1)" % (ph.min(), (ph / (Z2 * xs ** 2)).max()))
    x = 0.045
    print("Lemma 2.5: log((1+x)/(1-x))/(3x) at x=0.045: %.4f (<= 1)" % (math.log((1 + x) / (1 - x)) / (3 * x)))
    print("Lemma 3.5: 8(4/e)^3 = %.3f (<= 25.5), /6 = %.4f (<= 4.3)" % (8 * (4 / math.e) ** 3, 8 * (4 / math.e) ** 3 / 6))


def lemma61():
    # E1 = -t^2/2 + (eta/2)(1+(1+t)^2) <= -0.4 t^2 ; E2 = -3t^2/2 + (eta/2)((1+2t)^2+(1+t)^2) <= -1.4 t^2 ;
    # lower: 1/2+3t+5t^2/2+(eta/2)(1+t)^2 <= 1/2+3t+3t^2.  Each left side is increasing in eta and (after dividing by t^2)
    # increasing in t, so the worst case is eta = t^2/16, t = 1/15; we also scan a rational grid.
    worst = [Fr(-10), Fr(-10), Fr(-10)]
    for i in range(1, 61):
        t = Fr(i, 900)
        for j in range(0, 11):
            eta = Fr(j, 10) * t * t / 16
            e1 = (-t * t / 2 + eta / 2 * (1 + (1 + t) ** 2)) / (t * t)
            e2 = (-3 * t * t / 2 + eta / 2 * ((1 + 2 * t) ** 2 + (1 + t) ** 2)) / (t * t)
            e3 = (Fr(5, 2) * t * t + eta / 2 * (1 + t) ** 2) / (t * t)
            worst = [max(worst[0], e1), max(worst[1], e2), max(worst[2], e3)]
    print("Lemma 6.1: max E1/t^2 = %.4f (<= -0.4), max E2/t^2 = %.4f (<= -1.4), max lower-bound t^2-coefficient = %.4f (<= 3)"
          % tuple(float(w) for w in worst))
    # algebraic identities used in the proof (checked at random rationals)
    import random
    random.seed(1)
    ok = True
    for _ in range(200):
        t, eta = Fr(random.randint(1, 99), 1000), Fr(random.randint(0, 99), 10 ** 5)
        ok &= (t + (1 + eta) / 2 - (1 - eta) * (1 + t) ** 2 / 2) == (-t * t / 2 + eta / 2 * (1 + (1 + t) ** 2))
        ok &= (-t * (1 + 3 * t) + (1 + eta) * (1 + 2 * t) ** 2 / 2 - (1 - eta) * (1 + t) ** 2 / 2) == \
              (-3 * t * t / 2 + eta / 2 * ((1 + 2 * t) ** 2 + (1 + t) ** 2))
        ok &= ((1 - eta) * (1 + t) ** 2 / 2 - (1 + t) * (1 + 3 * t)) == -(Fr(1, 2) + 3 * t + Fr(5, 2) * t * t + eta / 2 * (1 + t) ** 2)
    print("Lemma 6.1: the three algebraic identities hold exactly at 200 random rational points:", ok)


# ---------- test function h = (1-|z|^2)_+^3/12 ----------
G, R0 = 1.0, 1.01
NDH2 = 2 * math.pi / 15
SX2 = math.pi * Z3 / 4
SX = math.sqrt(SX2)
SH2 = SX2 * NDH2
C1 = math.pi * (R0 + math.sqrt(2)) ** 2
C4 = 2 * math.exp((Z2 * G ** 2 + 1) / 2)
C5 = 2 * math.exp(Z2 / 8 * C1 * G ** 2 + 0.5)


def dh_hat(eta):
    # Fourier transform (e^{-2 pi i <x,xi>}) of the radial function (1-s)(3s-1), s=|x|^2<1: 2 pi int_0^1 f(p) J0(2 pi eta p) p dp
    f = lambda p: (1 - p * p) * (3 * p * p - 1) * special.j0(2 * math.pi * eta * p) * p
    return 2 * math.pi * integrate.quad(f, 0, 1, limit=200)[0]


def vr_over_r2(rs):
    etas = np.linspace(0, 12, 2401)
    F2 = np.array([dh_hat(e) ** 2 for e in etas])
    n = np.arange(1, 4001)[:, None]
    res = []
    for r in rs:
        kh = (math.pi / 4) * np.sum(n ** -3.0 * np.exp(-math.pi ** 2 * (etas[None, :] / r) ** 2 / n), axis=0)
        res.append(integrate.simpson(2 * math.pi * etas * F2 * kh, x=etas))
    norm = integrate.simpson(2 * math.pi * etas * F2, x=etas)
    return norm, res


def budget():
    norm, vr = vr_over_r2([2, 2.6, 3, 5, 8, 10, 30, 38, 100])
    print("h test: ||Dh||^2 (Plancherel) = %.5f vs 2pi/15 = %.5f; s_h^2 = %.5f; C1=%.3f c4=%.3f c5=%.2f" % (norm, NDH2, SH2, C1, C4, C5))
    print("  V_r/r^2 (Fourier-Bessel): " + "  ".join("r=%g: %.4f" % (r, v) for r, v in zip([2, 2.6, 3, 5, 8, 10, 30, 38, 100], vr)))
    print("  V_r/(s_h^2 r^2):          " + "  ".join("r=%g: %.3f" % (r, v / SH2) for r, v in zip([2, 2.6, 3, 5, 8, 10, 30, 38, 100], vr)))

    def par(lam):
        l = math.sqrt(6 * math.log(1 / lam))
        return l, 2 * l, lam ** -0.5, lam ** 0.125, (1 + lam ** 0.125) / lam ** 0.125, eps_direct(l, 4)

    def V(lam):
        l, w, L, d, q, el = par(lam)
        lg = math.log(1 / lam)
        return [l >= 3, 2 * q * lam * l * l * G <= 0.5, l * G / L <= 0.5, 16 * lam ** 0.5 * l <= 1,
                12 * el * L * L / l ** 2 + 2 * el * L * G / l <= 0.5,
                12 * el * L * L / l ** 2 + 4 * L * G * lam ** 2 * (lg + 2.1) / l <= 0.5]

    def eta(lam):
        l, w, L, d, q, el = par(lam)
        lg = math.log(1 / lam)
        e = [8 * C1 * (12.15 * lam ** 1.5 / l + 2 * Z2 * G ** 2 * lam ** 0.375 * l ** 3 + 4.05 * lam ** 2.5 * l * G),
             C1 * (6.1 * lam / l ** 2 + G * lam * (lg + 2.1)),
             math.pi * G ** 2 * C1 * lam ** 10 / (L * w),
             138 * C4 ** 1.25 * C1 * lam ** 0.5 * l ** 3,
             (2 * lg + 2) * G * C1 * w * lam ** 1.5,
             G ** 2 * SX2 * (2 * math.sqrt(2 * math.pi * R0 ** 2 * C1 * w / L) + 2 * C1 * w / L)
             + math.pi ** 3 * G ** 2 * C1 * lam ** 12 / (3 * L * w) + C1 * G ** 2 * (6 * SX * lam + 8 * lam ** 2)]
        return lam ** 0.125 + 4 / SH2 * sum(e), e

    def etaII(lam):
        return 138 * C5 ** 1.25 / SH2 * (3 * math.log(1 / lam)) ** 1.5 * lam ** 0.5

    grid = np.geomspace(1e-120, math.exp(-2), 6000)
    okv = [all(V(x)) for x in grid]
    # largest lambda_0 such that all grid points below it satisfy (V1)-(V4)
    lam0 = None
    for x, o in zip(grid, okv):
        if o:
            lam0 = x
        else:
            break
    print("  (V1)-(V4) and l>=3 hold on the whole grid below lambda_0 = %.3e" % lam0)
    for k in [20, 25]:
        print("  eta_I(1e-%d) = %.4f, eta_II(1e-%d) = %.2e" % (k, eta(10.0 ** -k)[0], k, etaII(10.0 ** -k)))
    sub = grid[grid <= lam0]
    Cval = max(max(eta(x)[0], etaII(x)) / x ** 0.125 for x in sub)
    lam3 = max(x for x in sub if eta(x)[0] <= 0.03 and etaII(x) <= 0.03 and all(eta(y)[0] <= 0.03 for y in sub[sub <= x][-50:]))
    print("  C = sup max(eta_I, eta_II)/lambda^{1/8} = %.3e; max(eta_I, eta_II) <= 0.03 for lambda <= %.2e" % (Cval, lam3))
    print("  eta_I/lambda^{1/8} at 1e-60, 1e-100: %.4f %.4f (-> 1); eta_II/lambda^{1/8} at 1e-60: %.1e (-> 0)"
          % (eta(1e-60)[0] / 1e-60 ** 0.125, eta(1e-100)[0] / 1e-100 ** 0.125, etaII(1e-60) / 1e-60 ** 0.125))
    sub2 = grid[grid <= 5.6e-5]
    C56 = max(max(eta(x)[0], etaII(x)) / x ** 0.125 for x in sub2)
    print("  with the paper's lambda_0 = 5.6e-5: C = %.3e (paper: 3.9e6)" % C56)
    fine = np.geomspace(4e-25, 1e-24, 2001)
    bad = [x for x in fine if max(eta(x)[0], etaII(x)) > 0.03]
    print("  first lambda in [4e-25, 1e-24] with max(eta_I, eta_II) > 0.03: %.3e; eta_I(5.6e-25) = %.4f, eta_I(6.9e-25) = %.4f"
          % (bad[0], eta(5.6e-25)[0], eta(6.9e-25)[0]))
    print("  monotonicity of eta_I on the grid below lambda_0:", all(np.diff([eta(x)[0] for x in sub]) > 0))

    def r0p(r):
        lp = math.sqrt(6 * math.log(r))
        e = eps_direct(lp, 4) if lp > 0 else 1e9
        return lp >= 3 and r >= 8 * lp and lp * G / r <= 0.5 and 3 * C1 * e * r * r / lp ** 2 + C1 * e * G * r / (2 * lp) <= 1

    first = next(r for r in np.arange(5, 200, 0.01) if all(r0p(x) for x in np.arange(r, 400, 0.05)))
    print("  Regime II conditions hold on the grid [%.2f, 400] (step 0.05); paper: r_0' = 38" % first)


def geometry():
    # exact sum_{k != k'} int_{Q'_k} int_{Q'_k'} e^{-|z-z'|^2/2} for a 5x5 array of blocks, via 1D closed forms
    def I1(a, b, c, d):
        # int_a^b int_c^d e^{-(x-y)^2/2} dy dx
        Phi = lambda u: u * special.ndtr(u) + math.exp(-u * u / 2) / math.sqrt(2 * math.pi)
        s2p = math.sqrt(2 * math.pi)
        return s2p * (Phi(b - c) - Phi(a - c) - Phi(b - d) + Phi(a - d))
    for L, w in [(10.0, 3.0), (20.0, 4.0), (8.0, 2.0)]:
        n = 5
        iv = [(L * k + w / 2, L * k + L - w / 2) for k in range(n)]
        S = 0.0
        for i1 in range(n):
            for j1 in range(n):
                for i2 in range(n):
                    for j2 in range(n):
                        if (i1, j1) != (i2, j2):
                            S += I1(*iv[i1], *iv[i2]) * I1(*iv[j1], *iv[j2])
        bound = n * n * 8 * math.pi * L * math.exp(-w * w / 2) / w
        print("Lemma 4.2(a): L=%g w=%g: exact double sum = %.4e, bound = %.4e, ratio = %.3f (<= 1)" % (L, w, S, bound, S / bound))


if __name__ == "__main__":
    lemma31()
    misc()
    lemma61()
    geometry()
    budget()

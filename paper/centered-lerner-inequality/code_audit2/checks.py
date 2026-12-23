# Curated by Paata Ivanisvili
# Paper audit 2 of paper/centered-lerner-inequality: independent floating point checks.
# One process. Evidence only; nothing in the paper depends on it.
import numpy as np
from math import log, sqrt, pi, e, factorial, exp
from scipy.special import betainc, gammaln
from scipy.integrate import quad

rng = np.random.default_rng(23)


def header(s):
    print("\n== " + s)


# ---------------------------------------------------------------------------
header("1. Lemma 8.3: A_r h(x) computed from the exact law of |y'|")


def tail(d, lam):
    """P(xi_1 > lam) for a uniform point of the unit sphere of R^d."""
    return 0.5 * betainc((d - 1) / 2, 0.5, 1 - lam * lam)


def Arh(n, z, m=4000, mz=4001):
    d, D = n - 1, n - 2
    t = z / sqrt(D)
    ay = sqrt(1 - t * t)
    r = ay / sqrt(d + 2)
    Rs = 1 / (10 * sqrt(d))
    # lambda-grid in the scale d^{-1/2}; the density is 4 d lam P(xi_1 > lam)
    top = min(1.0, 14 / sqrt(d))
    lam = (np.arange(m) + 0.5) * top / m
    dens = 4 * d * lam * tail(d, lam)
    mass = dens.sum() * top / m
    rho = 2 * ay * lam
    # zeta-integral of (1+zeta^2)^{-D/2} over [(t-sqrt3 r)/rho, (t+sqrt3 r)/rho]
    zz = np.linspace(-12 / sqrt(D), 12 / sqrt(D), mz)
    w = np.exp(-0.5 * D * np.log1p(zz * zz))
    lo = (t - sqrt(3) * r) / rho
    hi = (t + sqrt(3) * r) / rho
    inner = np.empty(m)
    dz = zz[1] - zz[0]
    for i in range(m):
        ok = (zz >= lo[i]) & (zz <= hi[i]) & (rho[i] ** 2 * (1 + zz * zz) >= Rs ** 2)
        inner[i] = (w * ok).sum() * dz
    val = (dens * inner).sum() * top / m
    return exp(-(d - 2) * log(ay)) / (2 * sqrt(3) * r) * val, mass


for n in (30, 100, 1000, 10 ** 4, 10 ** 5, 10 ** 6):
    row = [Arh(n, z) for z in (1.1, 1.2, 1.3, 1.4, 1.5)]
    print("n=%8d  A_r h = %s   mass of nu = %.6f" % (n, " ".join("%.4f" % a for a, _ in row), row[0][1]))
print("limit without truncations (pi/6)^(1/2) e^(z^2/2):", " ".join("%.4f" % (sqrt(pi / 6) * exp(z * z / 2)) for z in (1.1, 1.2, 1.3, 1.4, 1.5)))

# ---------------------------------------------------------------------------
header("2. law of |y'|: formula against direct sampling, d = 3, 5, 8")
for d in (3, 5, 8):
    g = rng.normal(size=(400000, d))
    g /= np.linalg.norm(g, axis=1)[:, None]
    u = rng.random(400000) ** (1 / d)
    pts = g * u[:, None]
    pts[:, 0] += 1.0  # ball of radius |y| = 1 around y = e_1
    a = np.linalg.norm(pts, axis=1)
    psi = lambda s: np.exp(-s)
    mc = np.mean(psi(a))  # Psi(rho) = rho^{d-2} e^{-rho} in the formula of the paper
    ex = quad(lambda l: (2 * l) ** (d - 2) * exp(-2 * l) * 4 * d * l * tail(d, l), 0, 1)[0]
    m2 = quad(lambda l: l * l * 4 * d * l * tail(d, l), 0, 1)[0]
    print("d=%d  MC %.5f  formula %.5f   second moment of nu %.6f = 3/(2(d+2)) %.6f" % (d, mc, ex, m2, 3 / (2 * (d + 2))))

# ---------------------------------------------------------------------------
header("3. constants in Lemma 8.3, fact (iv) and the conclusion of Section 8.5")
from scipy.stats import norm
print("0.93 (pi/6)^(1/2) e^0.605 =", 0.93 * sqrt(pi / 6) * exp(0.605), " P(1.1<|Z|<1.5) =", 2 * (norm.cdf(1.5) - norm.cdf(1.1)), " 0.2*0.6*0.13 =", 0.2 * 0.6 * 0.13)
for n in (1000, 3000, 4000, 10 ** 4, 10 ** 5):
    Gam = 20 * n * sqrt(n - 1)
    print("n=%6d  (n-1) log1.01/log Gamma = %.3f   (1-1/4n^2)(1+1/2n)^-n = %.5f" % (n, (n - 1) * log(1.01) / log(Gam), (1 - 1 / (4 * n * n)) * (1 + 1 / (2 * n)) ** (-n)))

# ---------------------------------------------------------------------------
header("4. Section 8.3, Step 2: exponents of eta")
import sympy as sp
n = sp.symbols("n", positive=True)
print("i*eta       :", sp.simplify((-2 - 2 / n) + 1 - (-1 - 2 / n)))
print("tail        :", sp.simplify(-n + (1 + 1 / n) * (n - 2) - (-1 - 2 / n)))
print("numerator   :", sp.simplify(-n + (n - 2) - (-2)))
print("quotient    :", sp.simplify(-2 - (-1 - 2 / n) + (1 - 2 / n)))
print("bracket     : s^(n-2) = 3^(n-2) (eta R)^(2-n), so the exponent of eta is gamma+n-2: ok by hand")

# ---------------------------------------------------------------------------
header("5. Lemma 4.1 in dimension one: |K| phi^{*j} j^{1/2} at 0 and at c_1 sqrt(j), K=[-1,1]")
N = 4001
x = np.linspace(-1, 1, N)
h = x[1] - x[0]
phi = np.full(N, 0.5)
f = phi.copy()
for j in range(1, 65):
    if j in (1, 2, 4, 16, 64):
        c = len(f) // 2
        k = int(0.5 * sqrt(j) / h)
        print("j=%2d  2 f(0) sqrt(j) = %.4f   2 f(sqrt(j)/2) sqrt(j) = %.4f   (Gauss: %.4f, %.4f)" % (j, 2 * f[c] * sqrt(j), 2 * f[min(c + k, len(f) - 1)] * sqrt(j), 2 / sqrt(2 * pi / 3), 2 / sqrt(2 * pi / 3) * exp(-3 / 8)))
    if j < 64:
        from scipy.signal import fftconvolve
        f = fftconvolve(f, phi) * h

# ---------------------------------------------------------------------------
header("6. Theorem 2: truncation at p = n/(n-2), n = 3 (radial, exact averages of f_R)")


def avg_radial(F_rho, rho, x, r):
    """average over the ball B(x,r) in R^3 of a radial function given on the grid rho"""
    drho = rho[1] - rho[0]
    # area of {|y|=s} inside B(x,r): 2 pi s^2 (1 - c), c = (x^2+s^2-r^2)/(2xs) clipped
    c = np.clip((x * x + rho * rho - r * r) / (2 * x * rho), -1, 1)
    return (F_rho * 2 * pi * rho ** 2 * (1 - c)).sum() * drho / (4 * pi * r ** 3 / 3)


for R in (4.0, 16.0, 64.0):
    rho = (np.arange(6000) + 0.5) * R / 6000
    F = np.minimum(1, 1 / rho)
    p = 3.0
    xs = np.geomspace(R, 60 * R, 80)
    Mf = np.array([max(avg_radial(F, rho, xx, r) for r in np.linspace(max(xx - R, 1e-3), xx + R, 60)) for xx in xs])
    num = np.trapezoid(Mf ** p * 4 * pi * xs ** 2, xs)
    den = 4 * pi / 3 + 4 * pi * log(R)
    print("R=%5.0f  ||Mf-f||^3 = %.3f  ||f||^3 = %.3f  ratio %.4f   sup (Mf)|x| on |x|>=R: %.4f" % (R, num, den, (num / den) ** (1 / 3), (Mf * xs).max()))

# ---------------------------------------------------------------------------
header("7. Zbarsky's fourth moment condition for the cube and the cross-polytope (quoted in Section 1.3)")
X = sp.symbols("x1:4", real=True)
r2 = sum(t * t for t in X)
h3 = r2 ** sp.Rational(-1, 2)
S4 = sum(sp.diff(h3, t, 4) for t in X)
e1 = {X[0]: 1, X[1]: 0, X[2]: 0}
dg = {t: 1 / sp.sqrt(3) for t in X}
print("n=3: sum_i d_i^4 |x|^{-1} at e_1: %s, at (1,1,1)/sqrt3: %s" % (sp.simplify(S4.subs(e1)), sp.simplify(S4.subs(dg))))
# E<X,xi>^4 = 3 a |xi|^4 + (E X_1^4 - 3 E X_1^2 X_2^2) sum xi_i^4
print("cube [-1,1]^n: E X_1^4 - 3 (E X_1^2)^2 =", sp.Rational(1, 5) - 3 * sp.Rational(1, 9))
nn = sp.symbols("nn", positive=True)
print("cross-polytope: (E X_1^4 - 3 E X_1^2 X_2^2) (n+1)(n+2)(n+3)(n+4) =", 24 - 3 * 4)
# direct check of A_r |x|^{-1} > |x|^{-1} for the cube in direction (1,1,1), Gauss-Legendre
g, wg = np.polynomial.legendre.leggauss(40)
G = np.array(np.meshgrid(g, g, g)).reshape(3, -1)
W = (wg[:, None, None] * wg[None, :, None] * wg[None, None, :]).reshape(-1) / 8
for r in (0.1, 0.2, 0.3):
    for name, x0 in (("(1,1,1)/sqrt3", np.ones(3) / sqrt(3)), ("e_1", np.array([1.0, 0, 0]))):
        v = (W / np.linalg.norm(x0[:, None] + r * G, axis=0)).sum()
        print("cube, r=%.1f, x=%-14s A_r|x|^{-1} - 1 = %+.3e" % (r, name, v - 1))

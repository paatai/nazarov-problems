# Curated by Paata Ivanisvili
# Paper audit 2 of "A one-sided uncertainty principle for decay in distribution, III" (N130, version 0.96):
# own tests of the explicit constants and of some lemmas, written from main.tex only (check_constants.py was not opened).
import numpy as np
from math import log, pi, e, exp, atan, ceil, sqrt, erfc
rng = np.random.default_rng(11)
trap = np.trapezoid

print("(1) Lemma 2.2, Section 5, Section 8: numerical factors (exponents per N, or numbers)")
print("  Remez: 2*(13/3)=%.3f <= 11;  log(440^3*121^2)=%.3f <= 28;  log(440^2*121^2*44)=%.2f;  log(176^3*121^2)=%.3f <= 30" % (26 / 3, 3 * log(440) + 2 * log(121), 2 * log(440) + 2 * log(121) + log(44), 3 * log(176) + 2 * log(121)))
print("  (5.10): 1+16*3/1.1*101=%.0f <= 5000;  (5.13): 2*3/2*3=%.0f = 9;  256*4/3*2=%.1f <= 700;  (8.5): 1+24*201=%d <= 5000;  (8.6): 4.5 <= 5" % (1 + 48 / 1.1 * 101, 2 * 1.5 * 3, 256 * 4 / 3 * 2, 1 + 24 * 201))
print("  Prop 5.2: 11*sqrt(2)=%.3f < 16, 11*sqrt(8.05)=%.2f < 32, 10/sqrt(.9)=%.2f < 11" % (11 * sqrt(2), 11 * sqrt(8.05), 10 / sqrt(.9)))

print("(2) Lemma 2.4 (kernels)")
for M in (20, 60, 200):
    nu = ceil(M)
    v = np.linspace(1e-9, 1, 400001)
    I = 2 * 2 * nu * trap(np.sinc(v) ** (2 * nu), v)
    x = np.linspace(-60 * nu, 60 * nu, 4000001)
    k0 = .75 * np.sinc(.75 * x) * np.sinc(x / (4 * nu)) ** nu
    ell = trap(np.abs(k0), x)
    N = max(1, int(M / 1000))
    tail = N * log(44) - nu * log(100 * pi / 4)
    mom = [trap(k0 * (x / nu) ** q, x) for q in (0, 1, 2)]
    print("  M=%d: c_nu=%.3f <= 3, l=%.3f <= %.3f, log(tail)/M <= %.3f < -3.5, moments 0,1,2: %.6f %.1e %.1e" % (M, 1 / I, ell, 2 + log(4 * nu), tail / M, mom[0], mom[1], mom[2]))

print("(3) Lemma 6.2 (cut-off), constants of Lemmas 6.6 and 6.9")
for N0 in (8, 30, 200, 2000):
    kap = 1 + log(N0)
    lam = pi / (2 * e * kap)
    l = 1 / (2 * kap * np.arange(1, N0 + 1))

    def logOm(t):
        return np.minimum(0, -np.log(pi * np.outer(np.atleast_1d(t), l) + 1e-300)).sum(1)
    t = np.concatenate([np.linspace(1e-6, N0 / lam, 3000), N0 / lam * np.logspace(0, 2, 500)])
    lo = logOm(t)
    b1 = 1 - lam * t
    b2 = -N0 + N0 * np.log(N0 / (lam * t))
    ok = np.all(lo[t <= N0 / lam] <= b1[t <= N0 / lam] + 1e-9) and np.all(lo[t >= N0 / lam] <= b2[t >= N0 / lam] + 1e-9)

    def hhat(z):
        w = 2j * pi * np.outer(z, l)
        return np.exp(1j * pi * z) * np.prod(np.where(np.abs(w) < 1e-9, 1, np.expm1(w) / w), axis=1)
    r = 10 ** rng.uniform(-2, np.log10(3 * N0 / lam), 4000)
    ph = rng.uniform(0, pi, 4000)
    z = r * np.exp(1j * ph)
    for c, d in ((1, 1.0), (.5, .5)):
        chi = (hhat(4 * z) - hhat(c * z)) / (2j * pi * z)
        worst = np.max(np.abs(chi) / (4 * np.exp(logOm(d * np.abs(z))) + 1e-300) * (np.exp(logOm(d * np.abs(z))) > 1e-13))
        print("  N_0=%d: bounds for Omega %s, max |chi^|/(4 Omega) = %.3f (c=%.1f)" % (N0, ok, worst, c), end=";")
    T = np.linspace(0, 40 * N0 / lam, 2000001) if N0 <= 200 else np.linspace(0, 5 * N0 / lam, 200001)
    print(" 16*int Omega/kappa <= %.2f (80)" % (16 * (e / lam + N0 / (N0 - 1) / lam * exp(-N0)) / kap))
print("  1.01*4e*sqrt2*4*2e/pi = %.1f <= 110; 8*8/7*2e/pi = %.2f <= 16; 1-4pi/30 = %.4f, *8 = %.2f >= 4.6; 4pi/5 = %.3f <= 2.6" % (1.01 * 4 * e * sqrt(2) * 4 * 2 * e / pi, 8 * 8 / 7 * 2 * e / pi, 1 - 4 * pi / 30, 8 * (1 - 4 * pi / 30), 4 * pi / 5))
print("  R_X/S_X <= %.4f <= 1/24 = %.4f; kappa*gamma = %.5f > 0.019; 13.2/(400 pi kappa gamma) = %.3f <= 1; sqrt(2400) = %.2f" % (18 * e / pi / 400, 1 / 24, pi / (60 * e), 13.2 / (400 * pi * pi / (60 * e)), sqrt(2400)))

print("(4) (4.4), harmonic measure: worst ratio [2M mu]/[0.8 omega M/T + 320 omega/C_4 + 1]")
C4 = 320.
for (M, om) in [(50., 50.), (50., 5.), (200., 1.), (200., 200.)]:
    r = C4 * M
    worst = 0
    for xi in (2 * r, 5 * r):
        for eta in (.9 * xi, xi, 1.1 * xi):
            # clusters of length om/v at distances slightly larger than C_4 M/v on the left of -1.2 r, one of them centred at -eta
            pos = [eta]
            v = eta
            for _ in range(3000):
                v += 1.0001 * C4 * M / v + om / v
                pos.append(v)
            v = eta
            while v > 1.2 * r and len(pos) < 9000:
                v -= 1.0001 * C4 * M / v * 1.01 + om / v
                pos.append(v)
            pos = np.array([p for p in pos if p > 1.2 * r])
            half = om / pos / 2
            for T in np.logspace(-3, log(M) / log(10), 40):
                tt = T / xi
                mu = ((np.arctan((pos + half - eta) / tt) - np.arctan((pos - half - eta) / tt)) / pi).sum() + atan(tt / (eta - 1.2 * r)) / pi
                worst = max(worst, 2 * M * mu / (.8 * om * M / T + 320 * om / C4 + 1))
    print("  M=%g omega=%g: %.3f (<=1)" % (M, om, worst))

print("(5) Plancherel identity in Step 4 of Proposition 4.1")
y = np.linspace(-6, 8, 14001)
dy = y[1] - y[0]
H = (np.exp(-(y - 1) ** 2) * (1 + .5j * y) * (y > -2)).astype(complex)
g = lambda t: 2 ** .25 * np.exp(-pi * t ** 2)
for (xi, t) in [(-.7, .3), (-2., .8)]:
    xs = np.linspace(-7, 9, 1601)
    V = np.array([(H * g(y - x) * np.exp(-2j * pi * y * xi)).sum() * dy for x in xs])
    lhs = trap(np.abs(V) ** 2 * np.exp(-4 * pi * xs * t), xs)
    et = np.linspace(xi - 5, xi + 5, 2001)
    F = np.array([(H * np.exp(-2 * pi * y * t - 2j * pi * y * q)).sum() * dy for q in et])
    rhs = sqrt(2) * exp(2 * pi * t * t) * trap(np.abs(F) ** 2 * np.exp(-2 * pi * (et - xi) ** 2), et)
    print("  xi=%.1f t=%.1f: %.6f = %.6f" % (xi, t, lhs, rhs))

print("(6) Proposition 7.1: sigma=%.5f, 0.9 sigma=%.5f >= 0.023, 6 eps-0.023=%.3f, -3 eps=%.3f, 3/(pi sigma)=%.1f" % (atan(1 / 6) / (2 * pi), .9 * atan(1 / 6) / (2 * pi), .006 - .023, -.003, 3 / (pi * atan(1 / 6) / (2 * pi))))
epsM, eta = 30., 2.
X = epsM / (2 * pi * eta)
ell = sqrt(epsM / pi) / eta
from scipy.special import erfc as Erfc
w = lambda x: .5 * (Erfc(sqrt(pi) * (np.abs(x) - X) / ell) - Erfc(sqrt(pi) * (np.abs(x) + X) / ell))
print("  1-w(X/2)=%.2e <= e^{-eps M/16}=%.2e;  w(2X)=%.2e <= e^{-eps M/4}=%.2e" % (1 - w(X / 2), exp(-epsM / 16), w(2 * X), exp(-epsM / 4)))
x = np.linspace(-6 * X, 6 * X, 60001)
for s in (0., .5, 1., 1.5):
    val = abs(trap(w(x) * np.exp(-2j * pi * x * (s + 1j * eta)), x))
    print("  |w^(%.0f+i eta)|=%.4e <= %.4e (quadrature error about %.0e)" % (s, val, 2 * X * exp(2 * epsM - pi * ell ** 2 * s * s), 1e-15 * trap(w(x) * np.exp(2 * pi * eta * x), x)))

print("(7) Section 8: predecessors, multiplicities")
for j in range(1, 7):
    cnt = {}
    for m0 in range(1, 2 ** (j + 3)):
        m = m0
        for _ in range(j):
            m = max(1, m // 2)
        cnt[m] = cnt.get(m, 0) + 1
    assert cnt[1] == 2 ** (j + 1) - 1 and all(cnt[m] == 2 ** j for m in range(2, 7))
d = np.arange(-4000, 4001)
print("  number of j-th predecessors of [-2L_j,-L_j]: 2^{j+1}-1, of the others 2^j; max sum of minima %.3f <= 6" % max(np.minimum(1, 1 / np.maximum((d + s) ** 2, 1e-12)).sum() for s in np.linspace(0, 1, 101)))

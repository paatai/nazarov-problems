"""Independent recomputation (paper audit 1) of the numerical constants of main.tex.

Methods differ from code/: lattice sums are taken directly over Z^2 (no theta factorization), Gaussian one-point
moments are computed by radial quadrature with the Bessel kernel (no Jensen formula), Poisson tails are exact CDFs.
Single-threaded; runs in well under a minute.
"""
import os

os.environ["OMP_NUM_THREADS"] = "1"
os.environ["OPENBLAS_NUM_THREADS"] = "1"

import math
import sys

import numpy as np
from mpmath import mp, mpf, exp, log, sqrt, pi, euler, zeta, loggamma, besseli, quad, findroot, inf, gammainc

mp.dps = 30
BAD = []


def chk(name, ok, msg):
    print(f"[{'ok' if ok else 'FAIL'}] {name}: {msg}")
    if not ok:
        BAD.append(name)


def eps_square(L2, M=40):
    a = mpf(L2) / 2
    return sum(exp(-a * (i * i + j * j)) for i in range(-M, M + 1) for j in range(-M, M + 1) if (i, j) != (0, 0))


def eps_hex(cov, M=40):
    d2 = 2 * mpf(cov) / sqrt(3)
    return sum(exp(-d2 * (i * i + i * j + j * j) / 2) for i in range(-M, M + 1) for j in range(-M, M + 1) if (i, j) != (0, 0))


# Lemma 3.4(a)
e317 = eps_square(3.17)
th = sum(exp(-mpf(1.585) * j * j) for j in range(-40, 41))
chk("Lemma 3.4(a) eps at L^2=3.17", abs(e317 - (th * th - 1)) < mpf(10) ** -25 and e317 < 0.9979,
    f"direct sum {float(e317):.6f}, theta^2-1 agrees; < 0.9979")
e9 = eps_square(9)
chk("Lemma 3.4(a) eps_3", e9 <= 0.045, f"eps_3 = {float(e9):.6f}")
thr = findroot(lambda x: eps_square(x, 25) - 1, 3.16)
chk("Lemma 3.4(a) threshold", abs(thr - mpf("3.16629")) < 5e-6, f"eps_L = 1 at L^2 = {float(thr):.7f}")
worst = max(float(eps_square(2 * a, 25) * exp(a)) for a in np.linspace(4.5, 60, 300))
chk("Lemma 3.4(a) eps_L <= 4.05 e^{-L^2/2}, L >= 3", worst <= 4.05, f"max eps*e^a over a in [4.5,60] = {worst:.5f}")

# Section 6 sentence: Gershgorin for the hexagonal lattice
hthr = findroot(lambda c: eps_hex(c, 25) - 1, 3.15)
chk("Section 6, hexagonal lattice", hthr < thr, f"Gershgorin sum = 1 at covolume {float(hthr):.5f} (square lattice: {float(thr):.5f})")

# Lemma 2.4
xs = [mpf(x) for x in np.linspace(-0.5, 0.5, 401) if abs(x) > 1e-12]
r = [(loggamma(1 + x) + euler * x) / x ** 2 for x in xs]
chk("Lemma 2.4", min(r) >= 0 and max(r) <= zeta(2), f"phi/x^2 in [{float(min(r)):.4f}, {float(max(r)):.4f}], zeta(2) = {float(zeta(2)):.4f}")

# Corollary 3.7 and Remark 3.8
chk("Cor 3.7", 2 / (1 - 0.045) <= 2.1 and math.pi ** 2 / 24 <= 0.42 and 4 * math.pi / 9 * (2.6 * 0.045 + 0.42) <= 0.75
    and 6.75 / math.pi <= 2.2 and 4.05 * 1 / 144 <= 1 / 35.5 and 10.4 * 3.36 <= 35.5,
    f"2/0.955={2/0.955:.4f}, pi^2/24={math.pi**2/24:.4f}, (4pi/9)(0.537)={4*math.pi/9*0.537:.4f}, 6.75/pi={6.75/math.pi:.4f}, 144/4.05={144/4.05:.3f}")
chk("Remark 3.8 / Sec 5.1", 2 * math.log(144 / 1.68 ** 2) < 9 and abs(3.36 * 9 - 30.24) < 1e-12,
    f"2 log(144/1.68^2) = {2*math.log(144/1.68**2):.4f}; 3.36*9 = 30.24")
for k in (1e-3, 1e-10, 1e-50):
    L2 = max(9, 2 * math.log(144 / k ** 2))
    print(f"       L(kappa)^2/log(1/kappa) at kappa={k:g} (R0=G=1): {L2 / math.log(1 / k):.4f}  (tends to 4; Problem 7.2)")

# Section 4.1 and Lemma 4.1 with exact Poisson tails
chk("eq (4.2)", 2 * math.sqrt(2.125) <= 2.92, f"2 sqrt(2.125) = {2*math.sqrt(2.125):.4f}")
okP = True
for rho2 in (8, 20, 100, 400):
    for s in (1.0, rho2 / 9):
        rho = math.sqrt(rho2)
        n0 = math.ceil(rho2 + 3 * rho * math.sqrt(s))
        pge = gammainc(n0, 0, rho2, regularized=True)  # P(Poi(rho2) >= n0) = P(Gamma(n0) <= rho2)
        mu = 4 * n0
        plt = gammainc(n0, mu, inf, regularized=True)  # P(Poi(mu) < n0) = P(Gamma(n0) > mu)
        okP &= pge <= exp(-27 * mpf(s) / 8) and plt <= exp(-9 * mpf(mu) / 32)
chk("Lemma 4.1 (P1),(P2) exact", okP, "P(Poi(rho^2)>=n0) <= e^{-27s/8} and P(Poi(4n0)<n0) <= e^{-9n0/8} on a grid of (rho^2, s)")


# Lemma 4.3(a),(b) by radial quadrature: E g(|b+zeta|) = 2 int g(t) t exp(-(t-|b|)^2) I0e(2t|b|) dt
def radial(g, b):
    if b == 0:
        return quad(lambda t: 2 * g(t) * t * exp(-t * t), [0, 1, inf])
    return quad(lambda t: 2 * g(t) * t * exp(-(t - b) ** 2) * besseli(0, 2 * t * b) * exp(-2 * t * b), [0, b, b + 8, inf])


okA, okB, vmax = True, True, 0
for b in (0, 0.3, 1, 2, 5):
    b = mpf(b)
    m1 = radial(lambda t: log(t), b)
    m2 = radial(lambda t: log(t) ** 2, b)
    formula = -euler / 2 + quad(lambda v: (1 - exp(-v)) / v, [0, b * b]) / 2 if b > 0 else -euler / 2
    okA &= abs(m1 - formula) < mpf(10) ** -12
    var = m2 - m1 ** 2
    vmax = max(vmax, float(var))
    okB &= var <= 2
chk("Lemma 4.3(a)", okA, "radial quadrature agrees with -gamma/2 + Ein(|b|^2)/2 at |b| = 0, .3, 1, 2, 5")
chk("Lemma 4.3(b)", okB, f"max Var log|b+zeta| on that grid = {vmax:.5f} (pi^2/24 = {math.pi**2/24:.5f}) <= 2")
chk("Lemma 4.3(b) constants", math.log(2) ** 2 + (4 / math.e) * (math.log(2) + 0.5) / 4 <= 0.92,
    f"(log2)^2 + (4/e)(log2+1/2)/4 = {math.log(2)**2 + (4/math.e)*(math.log(2)+0.5)/4:.5f}")

# Proposition 4.4, Corollaries 4.5, 4.6
g = float(euler)
chk("Prop 4.4", 1.5 * math.log(2) + g / 2 <= 1.33 and math.log(2) + g / 2 <= 0.99 and 0.99 * 4 * math.pi <= 12.5
    and math.exp(-9 / 8) < 0.5 and 4 * math.sqrt(2) <= 6,
    f"1.5log2+g/2={1.5*math.log(2)+g/2:.5f}, log2+g/2={math.log(2)+g/2:.5f}, 0.99*4pi={0.99*4*math.pi:.4f}, e^(-9/8)={math.exp(-9/8):.4f}")
chk("Cor 4.5", 2.68 + math.log(2) <= 3.4, f"2.68+log2 = {2.68+math.log(2):.4f}")

# Proposition 4.8, Corollary 4.9
chk("Prop 4.8", 64 * math.pi / 9 <= 23 and math.pi ** 4 * math.exp(0.2) / 24 <= 4.96 and 1 - math.exp(-0.2) <= 0.5,
    f"64pi/9={64*math.pi/9:.4f}, pi^4 e^0.2/24={math.pi**4*math.exp(0.2)/24:.4f}")
f = lambda a: a * (1 - a * a * math.exp(2 * a))
fp = [1 - a * a * math.exp(2 * a) * (3 + 2 * a) for a in np.linspace(0, 0.1, 1001)]
chk("Cor 4.9", min(fp) > 0.96 and f(0.1) > 0.096 and 1 - 0.01 * math.exp(0.2) >= 0.9877 and 8 / 0.9877 ** 2 <= 8.21,
    f"min f'={min(fp):.4f}, f(0.1)={f(0.1):.6f}, 1-0.01e^0.2={1-0.01*math.exp(0.2):.6f}, 8/0.9877^2={8/0.9877**2:.4f}")

# Remark 1.5, Corollary 1.4, Problem 7.2
chk("Remark 1.5", round(math.pi / 3.17, 3) == 0.991, f"pi/3.17 = {math.pi/3.17:.5f}")
sig2 = zeta(3) / (16 * pi)
chk("Problem 7.2", abs(1 / (2 * sig2) - 8 * pi / zeta(3)) < 1e-25, f"1/(2 sigma^2) = 8 pi/zeta(3) = {float(8*pi/zeta(3)):.4f}")


# Gram matrices (own implementation), Table 1 spot checks and translation invariance
def gram(L2, n, y=0j):
    Lh = math.sqrt(L2)
    z = np.array([Lh * (j + 1j * k) + y for j in range(n) for k in range(n)])
    return np.exp(np.outer(z, z.conj()) - (np.abs(z)[:, None] ** 2 + np.abs(z)[None, :] ** 2) / 2)


for L2, ns in ((3.17, (12, 24, 40)), (math.pi, (30, 40)), (3.3, (12,))):
    vals = [np.linalg.eigvalsh(gram(L2, n))[0] for n in ns]
    print(f"       lambda_min at L^2 = {L2:.5f}, n = {ns}: " + ", ".join(f"{v:.2e}" for v in vals))
    if abs(L2 - math.pi) < 1e-12:
        print(f"       local exponent between n = 30 and 40: {math.log(vals[0] / vals[1]) / math.log(40 / 30):.3f}")
e0 = np.linalg.eigvalsh(gram(3.3, 12))
e1 = np.linalg.eigvalsh(gram(3.3, 12, 0.37 + 1.21j))
chk("Lemma 3.4(b) translation invariance", np.max(np.abs(e0 - e1)) < 1e-12, f"max eigenvalue difference {np.max(np.abs(e0-e1)):.1e}")

print("\nALL OK" if not BAD else f"\nFAILED: {BAD}")
sys.exit(1 if BAD else 0)

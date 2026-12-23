# Paper audit 2: small numerical checks of formulas and constants (evidence only; a few seconds, one process).
import numpy as np
from math import pi, log, e, ceil, sqrt

rng = np.random.default_rng(161)

# (4.1): sum of the weights
s = pi**2 / 3 - 1
print("sum (1+|n|)^-2 = %.4f < 2.3,  sum w <= %.4f < 1/2" % (s, s**3 / 25))

# Lemma 2.4 (kernel) and the constants at the beginning of the proof of Lemma 3.1
bad = 0
for _ in range(40):
    eta, T = 10 ** rng.uniform(-2, 0), 3 * 10 ** rng.uniform(0, 1)
    eps = eta / (8 * T); L = ceil(2 * pi / eps); M = ceil(T); K = M * L
    ok = M <= 2 * T and L <= 52 * T / eta and K <= 104 * T**2 / eta and eps >= 2 * pi / L * (1 - 1e-12) >= 1 / K
    if L < 4000:
        x = np.linspace(-pi, pi, 40 * L + 1)[:-1] + 1e-9
        D = np.sin(L * x / 2) / (L * np.sin(x / 2)); V = D ** (2 * M); V /= V.mean()
        ok = ok and V.max() <= 2 * pi * L * sqrt(M) and V[np.abs(x) >= eps].max() <= 2 * pi * L * sqrt(M) * 4.0 ** (-M)
    lam = 10 ** rng.uniform(0, 4)
    k = np.arange(-int(3 * T * lam) - 2, int(3 * T * lam) + 3)      # the set {b != 0} is contained in these intervals
    n = np.sum(np.abs(2 * pi * k / lam) <= 2 * T + 2 * eps / lam)
    ok = ok and n <= 2 * T * lam and n * 4 * eps / lam <= eta
    bad += not ok
print("Lemmas 2.4 and 3.1, constants: %d violations in 40 random cases" % bad)

# Fourier series of S_{n,l} and the formula for f_{n,l} before (5.9): test function kappa = hat function (partition of unity)
kap = lambda x: np.maximum(1 - np.abs(x), 0.0)
kc = lambda t: np.where(np.abs(t) < 1e-9, 1.0, (np.sin(t / 2) / np.where(t == 0, 1, t / 2)) ** 2) / (2 * pi)   # inverse transform
err = 0
for D, l in ((2, 1), (4, 3), (8, 5)):
    x = rng.uniform(-10, 10, 200)
    S = sum(kap(x - m) for m in range(-40 * D + l, 40 * D + l + 1, D))
    h = np.arange(-40000, 40001)
    F = np.array([(2 * pi / D * np.sum(kc(2 * pi * h / D) * np.exp(-2j * pi * h * (y - l) / D))).real for y in x])
    err = max(err, np.abs(S - F).max())
print("Fourier series of S_{n,l}: max error %.1e (tail of the series 1e-5)" % err)

# Lemma 6.1: exponents
print("Lemma 6.1: 3*43+48 = %d, %d/6+12 = %.1f <= 43,  12*2+43 = %d,  43+67 = %d, 67+110 = %d" % (3 * 43 + 48, 177, 177 / 6 + 12, 12 * 2 + 43, 43 + 67, 67 + 110))

# Theorem 3(a) with one constant C and all R >= 2: at R = 2 the right side C (log 2)^C is small for every C
C = np.linspace(0.01, 300, 300000)
print("Theorem 3(a): max over C of C (log 2)^C = %.4f = 1/(e |log log 2|) = %.4f;  C = 220 gives %.1e;  log 3 = %.4f > 1" % ((C * log(2) ** C).max(), 1 / (e * abs(log(log(2)))), 220 * log(2) ** 220, log(3)))

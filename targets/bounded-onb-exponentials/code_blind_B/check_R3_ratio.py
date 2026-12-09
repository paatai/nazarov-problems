"""Evidence for R3 and for the Bessel ratio lemma.

(1) Coefficient formula <e^{i Lam t} U_l, U_k>_{W_3} = c_{k-l} - c_{k+l+2}, c_m = i^m J_m(Lam),
    checked against direct quadrature (mpmath, 30 digits).
(2) Projection identity: Pi(cos phi) = [e^{i(l+1)phi} A_{-n-l-1,n-l-1}(phi)
                                       - e^{-i(l+1)phi} A_{l+1-n,n+l+1}(phi)] / (2i sin phi).
(3) R3: sup_I |Pi(e^{i Lam t} U_l)| <= b_3 a(delta) when Lam sin(phi0-delta) >= n+l+1.
(4) Ratio lemma: J_{nu+1}(x)/J_nu(x) < x/((nu+1)+sqrt((nu+1)^2-x^2)) for 0<x<=sqrt(nu^2-1/4).
"""
import numpy as np
import mpmath as mp
from scipy.special import jv

mp.mp.dps = 30
rng = np.random.default_rng(7)
phi0 = np.arccos(1 / 3)
b3 = 3 / (2 * np.sqrt(2))


def a_claim(d):
    return (2 / np.pi) * (np.log(1 / np.tan(d / 4)) + d + np.sqrt(2 * d / np.sin(d / 2)))


def c(m, Lam):
    m = int(m)
    return (1j) ** (abs(m) % 4) * jv(abs(m), Lam)


def A(a, b, Lam, phi):
    return sum(c(k, Lam) * np.exp(1j * k * phi) for k in range(a, b + 1))


# (1) coefficient formula
for (k, l, Lam) in [(0, 0, 2.3), (3, 1, 5.7), (2, 4, 11.0), (5, 5, 0.7)]:
    f = lambda ph: mp.exp(1j * Lam * mp.cos(ph)) * mp.sin((l + 1) * ph) * mp.sin((k + 1) * ph)
    direct = complex(2 / mp.pi * mp.quad(f, [0, mp.pi]))
    formula = c(k - l, Lam) - c(k + l + 2, Lam)
    print(f"coef k={k} l={l} Lam={Lam}: quad={direct:.12f} formula={formula:.12f}")

# (2) projection identity
for (n, l, Lam, phi) in [(4, 1, 6.3, 1.4), (7, 0, 3.1, 2.0), (5, 4, 20.0, 1.25)]:
    lhs = sum((c(k - l, Lam) - c(k + l + 2, Lam)) * np.sin((k + 1) * phi) / np.sin(phi) for k in range(n))
    rhs = (np.exp(1j * (l + 1) * phi) * A(-n - l - 1, n - l - 1, Lam, phi)
           - np.exp(-1j * (l + 1) * phi) * A(l + 1 - n, n + l + 1, Lam, phi)) / (2j * np.sin(phi))
    print(f"proj identity n={n} l={l}: |lhs-rhs|={abs(lhs-rhs):.2e}")

# (3) R3 random test
worst = 0
tg = np.linspace(-1 / 3, 1 / 3, 801)
phig = np.arccos(tg)
for trial in range(3000):
    n = int(rng.integers(1, 60))
    l = int(rng.integers(0, n))
    d = rng.uniform(0.02, phi0 - 0.02)
    Lam = (n + l + 1) / np.sin(phi0 - d) * (1 + abs(rng.normal(0, 0.05)) if trial % 2 else 1.0)
    coef = np.array([c(k - l, Lam) - c(k + l + 2, Lam) for k in range(n)])
    U = np.sin(np.outer(np.arange(1, n + 1), phig)) / np.sin(phig)[None, :]
    P = coef @ U
    ratio = np.max(np.abs(P)) / (b3 * a_claim(d))
    worst = max(worst, ratio)
print("R3: max sup_I|Pi| / (b_3 a(delta)) =", worst)

# (4) ratio lemma
worst = -1
for nu in range(0, 200):
    xmax = np.sqrt(max(nu * nu - 0.25, 0)) if nu > 0 else 0
    if xmax <= 0:
        continue
    for x in np.linspace(xmax / 400, xmax, 400):
        rho = jv(nu + 1, x) / jv(nu, x)
        s = x / ((nu + 1) + np.sqrt((nu + 1) ** 2 - x * x))
        worst = max(worst, rho / s)
print("ratio lemma: max rho/s =", worst, "(must be < 1)")

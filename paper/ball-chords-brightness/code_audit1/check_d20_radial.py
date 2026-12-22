# Curated by Paata Ivanisvili
"""Floating-point test of Step 2 of extension_d20.md: the exact radial solution of -Delta F + c|grad F|^2 = n eta on the
half-sphere (finite volumes for w = (1-exp(-cF))/c, and the closed form with Gamma functions) against the bound h(eta zeta)/(2 zeta)."""
import numpy as np
from scipy.linalg import solve_banded
from scipy.special import loggamma
def fv(n, eta, N=4000):
    c = n - (n + 1) * eta; k = n * c * eta; h = np.pi / 2 / N; x = (np.arange(N) + 0.5) * h
    f = np.sin(np.arange(N + 1) * h) ** (n - 1); s = np.sin(x) ** (n - 1) * h * h; ab = np.zeros((3, N))
    ab[1] = (f[1:] + f[:-1]) / s + k; ab[1, -1] = (2 * f[N] + f[N - 1]) / s[-1] + k
    ab[0, 1:] = -f[1:-1] / s[:-1]; ab[2, :-1] = -f[1:-1] / s[1:]
    return -np.log(1 - c * solve_banded((1, 1), ab, np.full(N, n * eta))[0]) / c
def gam(n, eta):
    c = n - (n + 1) * eta; d = np.sqrt(complex((n - 1) ** 2 / 4 - n * c * eta)); a, b = (n - 1) / 2 + d, (n - 1) / 2 - d
    return -((loggamma((a + 1) / 2) + loggamma((b + 1) / 2)).real - 0.5 * np.log(np.pi) - loggamma(n / 2)) / c
def bound(n, eta):
    z = 1 - eta - eta / n; r = np.sqrt(1 - 4 * eta * z); a, b = (1 + r) / 2, (1 - r) / 2
    return -(a * np.log(a) + b * np.log(b)) / (2 * z)
worst, diff = 9e9, 0
for n in range(6, 20):
    for eta in np.linspace(0.02, 0.98 * n / (n + 1), 60):
        F, G, U = fv(n, eta), gam(n, eta), bound(n, eta); diff = max(diff, abs(F - G)); worst = min(worst, U / G)
    print("n=%2d  eta=0.3: exact %.5f (finite volumes %.5f), bound %.5f" % (n, gam(n, .3), fv(n, .3), bound(n, .3)))
print("largest difference of the two computations %.1e; least quotient bound/exact %.4f (must be >= 1)" % (diff, worst))

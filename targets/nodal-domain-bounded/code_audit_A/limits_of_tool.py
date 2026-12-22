# Lemma 4 fails without spectral mass near 0.  For psi >= 0 with psi^ = 0 on spt(rho): int psi F = 0 a.s., so the increasing
# events {int_A psi F > 0} and {int_{A^c} psi F > 0} are disjoint.  Correlations of the two halves for some radial fields.
import numpy as np
from scipy.special import j0, j1
from numpy.polynomial.legendre import leggauss

x, wx = leggauss(4000)


def corr(R, L, dens, smax=9.0):
    """correlation of X1=int_{|x|<R} psi F and X2=int_{|x|>R} psi F, psi=exp(-|x|^2/(2L^2)), radial spectral density dens(s)"""
    s = np.concatenate([(x + 1) / 2 * min(8 / L, smax), min(8 / L, smax) + (x + 1) / 2 * max(smax - 8 / L, 0)])
    ws = np.concatenate([wx / 2 * min(8 / L, smax), wx / 2 * max(smax - 8 / L, 0)])
    r, wr = (x + 1) / 2 * R, wx / 2 * R
    g1 = np.array([np.sum(wr * r * np.exp(-r**2 / 2 / L**2) * j0(r * t)) for t in s])
    g2 = L**2 * np.exp(-(L * s) ** 2 / 2) - g1
    m = ws * s * dens(s)
    c = lambda a, b: np.sum(m * a * b)
    return c(g1, g2) / np.sqrt(c(g1, g1) * c(g2, g2))


print("correlation of the two complementary weighted averages (R=1.2 L):")
for b in (2.0, 2.05, 2.5, 4.0):
    th = (b - 2) / 1.0 if b < 3 else 1 / (b - 2)       # b-2+s^2 is between min(1,b-2)(1+s^2) and max(1,b-2)(1+s^2)
    print("  b=%.2f:" % b, " ".join("L=%d: %+.3f" % (L, corr(1.2 * L, L, lambda s: (b - 2 + s**2) * np.exp(-s**2 / 2))) for L in (1, 2, 4, 8, 16, 32)))
print("plane wave: circle averages are J_0(r) F-hat_0 with the same variable: J_0(1)=%.3f, J_0(3)=%.3f, correlation -1" % (j0(1), j0(3)))
print("sharp cut-off, density 1 on |s|<1:", " ".join("L=%d: %+.3f" % (L, corr(1.2 * L, L, lambda s: 1.0 * (s < 1), 1.0)) for L in (8, 16, 32, 64)))

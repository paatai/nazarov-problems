"""(1) pointwise check K_L 1_E <= Phi(M_R 1_E), K_R 1_E <= Phi(M_L 1_E) on a hierarchical set;
(2) accurate B2(p) = 1 + int_0^1 s^{p-2} ((3-2s)/(2-s))^p ds, crossover with (p/(p-1))^2;
(3) single diagonal strip ratio 1 + 2 int_0^inf ((2r+1)/(2r^2+2r+1))^p dr (numerically optimal profile)."""
import numpy as np
from scipy.integrate import quad
from scipy.optimize import brentq
from hier import hier_set
from trap import kleft, M1d

Phi = lambda s: s * (3 - 2 * s) / (2 - s)


def B2(p):
    # split off the singular part (3/2)^p s^{p-2}
    f = lambda s: s ** (p - 2) * (((3 - 2 * s) / (2 - s)) ** p - 1.5 ** p)
    v, e = quad(f, 0, 1, limit=400, epsabs=1e-13, epsrel=1e-13)
    return 1 + 1.5 ** p / (p - 1) + v, e


def strip(p):
    f = lambda r: ((2 * r + 1) / (2 * r * r + 2 * r + 1)) ** p
    v1, _ = quad(f, 0, 1, epsabs=1e-13, epsrel=1e-13)
    v2, _ = quad(f, 1, np.inf, epsabs=1e-13, epsrel=1e-13, limit=400)
    return 1 + 2 * (v1 + v2)


if __name__ == '__main__':
    rng = np.random.default_rng(3)
    a, b = hier_set(4, 6)
    H = b[-1] - a[0]
    worst = -1.0
    tight = 0.0
    for _ in range(150):
        k = rng.integers(0, len(a) - 1)
        u = b[k] + rng.uniform(0.02, 0.98) * (a[k + 1] - b[k])
        _, ml, mr = M1d(a, b, u)
        kl = kleft(a, b, u, 4 * (H + 1), 1e-4, 70)
        kr = kleft(-b[::-1], -a[::-1], -u, 4 * (H + 1), 1e-4, 70)
        worst = max(worst, kl - Phi(mr), kr - Phi(ml))
        tight = max(tight, kl / Phi(mr), kr / Phi(ml))
    print('(1) max over 150 gap points of K - Phi(M_one-sided) = %.2e ; max ratio K/Phi = %.4f' % (worst, tight))
    print('(2)  p      B2(p)        (p/(p-1))^2    1.5p/(p-1)   strip(p)')
    for p in [1.01, 1.05, 1.1, 1.25, 1.5, 2, 3, 4, 5, 5.5, 6, 8, 10, 20]:
        v, e = B2(p)
        print('  %5.2f  %11.6f  %11.6f  %11.6f  %11.6f' % (p, v, (p / (p - 1)) ** 2, 1.5 * p / (p - 1), strip(p)))
    pc = brentq(lambda p: B2(p)[0] - (p / (p - 1)) ** 2, 3.0, 8.0, xtol=1e-12)
    ps = brentq(lambda p: strip(p) - (p / (p - 1)) ** 2, 1.01, 8.0, xtol=1e-12)
    print('crossover B2 = (p/(p-1))^2 at p_c = %.6f ; strip crossover at %.6f' % (pc, ps))
    for p in [1.001, 1.01, 1.1]:
        print('  (p-1)*B2(p) at p=%.3f: %.5f' % (p, (p - 1) * B2(p)[0]))

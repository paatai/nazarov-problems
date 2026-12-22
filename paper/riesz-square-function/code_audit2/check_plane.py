# Curated by Paata Ivanisvili
"""Consistency test of Theorem 1.1, Proposition 5.1 and Proposition 5.2 for a singular measure.

For nu = H^n on an n-plane L in R^d (s = n) and x = 0 in L, R_delta nu(0) = 0 by symmetry.  So by
Proposition 5.1 (localized) the density of the error term
   e = int int_{|y|>1, |z|>1, |y-z|<=1} [B_0(y,z) - 2(s-1) K(y).K(z)] dy dz        (y, z in R^n)
must be equal to Q_{0,1}(nu), which by Proposition 5.2 is
   sum_l int b_l(tau)/tau^2 dtau * sum_m (int_{S cap L} Y_lm)^2 .
The first number uses only the kernel (1.4), the second one only the multipliers (1.5).
n = 2, d = 3 and d = 4 (both pairs are good).
"""
import numpy as np
from mpmath import mp, mpf, mpc
from scipy.special import eval_gegenbauer, gammaln

mp.dps = 20
GX, GW = np.polynomial.legendre.leggauss(20)


def panels(e):
    e = np.asarray(e, float)
    h, m = (e[1:] - e[:-1]) / 2, (e[1:] + e[:-1]) / 2
    return (m[:, None] + h[:, None] * GX).ravel(), (h[:, None] * GW).ravel()


def error_density(n=2):
    """n = 2: y = (p,0), z = y + r(cos a, sin a), r <= 1, |z| > 1; dy dz = 2 pi p dp * r dr da."""
    s = n
    tot = 0.0
    P, WP = panels(np.concatenate([[1], 1 + 2.0 ** np.arange(-16, 1), 2.0 ** np.arange(2, 16)]))
    for p, wp in zip(P, WP):
        e = 2.0 ** np.arange(-24, 1)
        k = p - 1                                # kink: |z| = 1 is met only for r > p-1
        if k < 1:                                # graded towards the kink from both sides
            g = 2.0 ** np.arange(-20, 0)
            edges = np.concatenate([[0], k * g, [k * (1 - x) for x in g[::-1]], [k], k + (1 - k) * g, [1]])
            edges = np.unique(np.round(edges, 15))
        else:
            edges = np.concatenate([[0], e])
        R, WR = panels(edges)
        r = R[:, None]
        # |z|^2 = p^2 + r^2 + 2 p r cos a > 1  <=>  cos a > c(r)
        c = np.clip((1 - p * p - r * r) / (2 * p * r), -1, 1)
        amax = np.arccos(c)
        x, w = np.polynomial.legendre.leggauss(60)
        a = amax * (x + 1) / 2
        wa = amax * w / 2
        q = np.sqrt(p * p + r * r + 2 * p * r * np.cos(a))
        yz = p * p + p * r * np.cos(a)
        y_yz = -(p * r * np.cos(a))              # y.(y-z)
        z_zy = r * r + p * r * np.cos(a)         # z.(z-y)
        B = ((r ** (1 - s) - q ** (1 - s)) / p ** (s + 1) + (r ** (1 - s) - p ** (1 - s)) / q ** (s + 1)
             + (s - 1) * (y_yz / (p ** (s + 1) * r ** (s + 1)) + z_zy / (q ** (s + 1) * r ** (s + 1))))
        f = B - 2 * (s - 1) * yz / (p ** (s + 1) * q ** (s + 1))
        tot += wp * p * np.sum(WR[:, None] * r * 2 * wa * f)
    # tail p > 2^15: B ~ p^{-3} r^{-1} (2 + sin^2 a), the other term is O(p^{-4}); mean of 2 + sin^2 a is 5/2
    return 2 * np.pi * tot + 2 * np.pi * (5 * np.pi) / 2.0 ** 15


def b(l, tau, d, s):
    t, i = mpf(tau), mpc(0, 1)
    k = (mp.gamma((l + s + i * t) / 2) * mp.gamma((l - 1 - i * t) / 2)
         * mp.rgamma((l + d - s - i * t) / 2) * mp.rgamma((l + d + 1 + i * t) / 2))
    return mp.pi ** (mpf(d) / 2 - 1) * mp.gamma((d + 1 - mpf(s)) / 2) / mp.gamma((mpf(s) - 1) / 2) * t * mp.im(k)


def spectral(d, n, lmax):
    """sum_m (int_{S cap L} Y_lm)^2 = N(l)/|S^{d-1}| * int int_{S^{n-1} x S^{n-1}} P_l(w.w')."""
    th = np.linspace(0, 2 * np.pi, 4000, endpoint=False)
    out, parts = 0.0, []
    area = 2 * np.exp(d / 2 * np.log(np.pi) - gammaln(d / 2))
    for l in range(0, lmax + 1, 2):
        lam = (d - 2) / 2
        Pl = np.mean(eval_gegenbauer(l, lam, np.cos(th)) / eval_gegenbauer(l, lam, 1.0))
        N = 1 if l == 0 else (2 * l + d - 2) / (d - 2) * np.exp(gammaln(l + d - 2) - gammaln(l + 1) - gammaln(d - 2))
        c = N / area * (2 * np.pi) ** 2 * Pl
        I = 2 * mp.quad(lambda t: b(l, t, d, n) / t ** 2, [mpf('1e-8'), 1, 4, 16, 64, 256, 2000])
        parts.append(float(c * I))
        out += parts[-1]
    return out, parts


e = error_density()
print('error density from the kernel (n = 2):', e)
for d, lm in ((3, 60), (4, 60)):
    v, parts = spectral(d, 2, lm)
    L = np.arange(0, lm + 1, 2)
    # tail: the terms decay like l^{-a}; fit on the last terms and extrapolate
    a = -np.log(parts[-1] / parts[-6]) / np.log(L[-1] / L[-6])
    tail = parts[-1] * L[-1] / (2 * (a - 1))
    print('d = %d: sum over l <= %d: %.6f, decay exponent %.2f, with extrapolated tail %.5f' % (d, lm, v, a, v + tail))

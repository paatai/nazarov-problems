"""Numerical values of the explicit bound V(n) of Theorem 1.1(iii).

Evidence only (Section 8 of the note); nothing here is used in the proofs.

    V(n) = 2^{5/3}/(8 pi) nu^4 int_0^pi |P_n(cos t)| s_n(nu t)^{-1/6} sin t dt
         = 2^{5/3}/(4 pi) nu^4 int_0^{pi/2} (...) dt      (symmetry t -> pi - t).

The half-range integral is split into panels at the zeros of P_n(cos t), where
|P_n| has kinks, and at t = 3/nu.  On [0, 3/nu], where s_n(nu t) is small and
its evaluation suffers from cancellation, the panels are integrated by adaptive
Gauss-Legendre quadrature in high-precision arithmetic (s_n as in nondeg_checks.py),
and on the first panel the substitution t = u^3 removes the integrable
singularity t^{-2/3} at t = 0.  On [3/nu, pi/2], where s_n >= 0.01, each panel
is split in two and integrated by a 16-point Gauss-Legendre rule in double
precision.

Usage:  python3 v_quadrature.py > v_quadrature_output.txt
"""
import numpy as np
import mpmath as mp

from nondeg_checks import legendre_all, s_n

mp.mp.dps = 30


def integrand_double(n, t):
    """|P_n(cos t)| s_n(nu t)^{-1/6} sin t for an array t (double precision)."""
    nu2 = n * (n + 1.0)
    nu = np.sqrt(nu2)
    c, s = np.cos(t), np.sin(t)
    P0, P1 = np.ones_like(c), c.copy()
    D0, D1 = np.zeros_like(c), np.ones_like(c)
    E0, E1 = np.zeros_like(c), np.zeros_like(c)
    for k in range(1, n):
        P2 = ((2 * k + 1) * c * P1 - k * P0) / (k + 1)
        D2 = D0 + (2 * k + 1) * P1
        E2 = E0 + (2 * k + 1) * D1
        P0, P1, D0, D1, E0, E1 = P1, P2, D1, D2, E1, E2
    k0, k1, k2 = P1, -s / nu * D1, (s * s * E1 - c * D1) / nu2
    g = 2 * D1 / nu2
    G = np.zeros(t.shape + (4, 4))
    G[..., 0, 0] = G[..., 2, 2] = 1.0
    G[..., 1, 1] = G[..., 3, 3] = 0.5
    G[..., 0, 2] = G[..., 2, 0] = k0
    G[..., 0, 3] = G[..., 3, 0] = k1
    G[..., 1, 2] = G[..., 2, 1] = -k1
    G[..., 1, 3] = G[..., 3, 1] = -k2
    sn = np.linalg.det(G) * (1 - g * g)
    return np.abs(P1) * sn ** (-1.0 / 6) * s


def V(n):
    nu = mp.sqrt(n * (n + 1))
    ts = 3 / nu

    def f(t):
        return abs(legendre_all(n, mp.cos(t))[0]) * s_n(n, nu * t) ** (-mp.mpf(1) / 6) * mp.sin(t)

    zeros = [mp.mpf(float(np.arccos(x))) for x in np.polynomial.legendre.leggauss(n)[0] if 0 < x < 1]
    cuts = sorted(set([mp.mpf(0), ts, mp.pi / 2] + zeros))
    third = mp.mpf(1) / 3
    total = mp.quad(lambda u: f(u ** 3) * 3 * u ** 2, [0, cuts[1] ** third / 2, cuts[1] ** third],
                    method="gauss-legendre")
    x16, w16 = np.polynomial.legendre.leggauss(16)
    far_nodes, far_weights = [], []
    for lo, hi in zip(cuts[1:-1], cuts[2:]):
        if hi <= ts:
            total += mp.quad(f, [lo, (lo + hi) / 2, hi], method="gauss-legendre")
        else:
            lo, hi = float(lo), float(hi)
            for a, b in ((lo, (lo + hi) / 2), ((lo + hi) / 2, hi)):
                far_nodes.append((b - a) / 2 * x16 + (a + b) / 2)
                far_weights.append((b - a) / 2 * w16)
    if far_nodes:
        nodes, weights = np.concatenate(far_nodes), np.concatenate(far_weights)
        total += mp.mpf(float(np.sum(weights * integrand_double(n, nodes))))
    return 2 ** (mp.mpf(5) / 3) / (4 * mp.pi) * nu ** 4 * total


if __name__ == "__main__":
    for n in [3, 4, 5, 6, 7, 8, 9, 10, 20, 40, 80, 160, 320, 640, 1280]:
        v = V(n)
        print(f"n={n:4d}:  V(n) = {mp.nstr(v, 8):>14}   V(n)/n^(7/2) = {mp.nstr(v / mp.mpf(n) ** 3.5, 6):>9}"
              f"   V(n)/n^4 = {mp.nstr(v / mp.mpf(n) ** 4, 6)}")

# Curated by Paata Ivanisvili
# Numerical evidence for the first equality in (8.6), J(B Phi) = J(G° Phi), with Phi = S_sigma, and for
# I_0 = |S|^{-1} sum_l N(l) int b_l(tau) psi^_l(tau) dtau > 0. No proof uses it.
import numpy as np
from numpy.polynomial.legendre import leggauss
from itertools import permutations


def integrate(f, d):
    gx, gw = leggauss(40)
    # chi panels refined to 0 and pi (where xi -> 0)
    e = np.concatenate(([0], np.pi / 2 * 2.0 ** -np.arange(40, -1, -1)))
    chi = []; wc = []
    for u, v in zip(e[:-1], e[1:]):
        chi.append((u + v) / 2 + (v - u) / 2 * gx); wc.append((v - u) / 2 * gw)
    chi = np.concatenate(chi); wc = np.concatenate(wc)
    tot = 0.0
    # inner half disc rho < 1
    r = 2.0 ** -np.arange(60, -1, -1); r = np.concatenate(([0], r))
    for u, v in zip(r[:-1], r[1:]):
        rho = (u + v) / 2 + (v - u) / 2 * gx; wr = (v - u) / 2 * gw
        R, X = np.meshgrid(rho, chi, indexing='ij')
        t, xi = R * np.cos(X), R * np.sin(X)
        tot += 2 * np.einsum('i,j,ij->', wr, wc, f(t, xi) * np.sin(xi) ** (d - 2) * R)   # t -> -t symmetric
    # outside: rho >= 1, xi in (0, pi)
    def strip(xa, xb, ta_of_xi, refine):
        s = 0.0
        for u, v in refine(xa, xb):
            xi = (u + v) / 2 + (v - u) / 2 * gx; wx = (v - u) / 2 * gw
            for x, w in zip(xi, wx):
                a = ta_of_xi(x)
                for k in range(60):
                    tt = a + k + (gx + 1) / 2
                    s += 2 * w * np.sum(gw / 2 * f(tt, np.full_like(tt, x))) * np.sin(x) ** (d - 2)
        return s
    def ref0(a, b):  # towards a
        L = b - a; ee = a + L * np.concatenate(([0], 2.0 ** -np.arange(30, -1, -1))); return list(zip(ee[:-1], ee[1:]))
    def ref1(a, b):  # towards b
        return [(a + b - v, a + b - u) for u, v in ref0(a, b)]
    tot += strip(0, .5, lambda x: np.sqrt(1 - x * x), ref0)
    tot += strip(.5, 1, lambda x: np.sqrt(max(0, 1 - x * x)), ref1)
    tot += strip(1, np.pi, lambda x: 0.0, ref1)
    return tot

for d, s, sig in ((9, 4.5, (1.2, 1.5, 1.8)), (9, 4.5, (0.4, 1.9, 2.2)), (12, 6.5, (1.0, 2.0, 2.5)), (7, 5.0, (0.5, 0.7, 0.8))):
    s0 = min(s, 3); a = (s - s0) / 2; delta0 = d - s
    assert abs(sum(sig) - delta0) < 1e-12 and max(sig) < delta0 / 2
    def psi(t, xi):
        R = 4 * np.sinh(t / 2) ** 2 + 4 * np.sin(xi / 2) ** 2
        return sum(np.exp(-e[0] * t + e[1] * t) * R ** (-e[2]) for e in set(permutations(sig)))
    def B0(t, xi):
        p, q = np.exp(t / 2), np.exp(-t / 2); r = np.sqrt(4 * np.sinh(t / 2) ** 2 + 4 * np.sin(xi / 2) ** 2)
        c = np.cos(xi); cb = (p - q * c) / r; cg = (q - p * c) / r
        return (r**(1-s0) - q**(1-s0)) / p**(s0+1) + (r**(1-s0) - p**(1-s0)) / q**(s0+1) + (s0-1) * ((p*r)**(-s0) * cb + (q*r)**(-s0) * cg)
    left = integrate(lambda t, xi: np.sin(xi) ** (-2 * a) * B0(t, xi) * psi(t, xi), d)
    right = integrate(lambda t, xi: 2 * (s0 - 1) * np.cos(xi) * np.sin(xi) ** (-2 * a) * psi(t, xi), d)
    I0 = integrate(lambda t, xi: B0(t, xi) * psi(t, xi), d)
    print("d=%2d s=%.1f sigma=%s   J(B Phi)/|S'| = %.8f   J(G° Phi)/|S'| = %.8f   I_0/|S'| = %.6f" % (d, s, sig, left, right, I0))

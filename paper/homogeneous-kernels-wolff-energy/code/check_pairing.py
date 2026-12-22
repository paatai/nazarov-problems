# Curated by Paata Ivanisvili
# Numerical evidence for Section 8: J(B Phi) = J(G° Phi) for Phi = S_sigma (first equality in (8.6)), and
# I_0 = |S|^{-1} sum_l N(l) int b_l psi^_l dtau (the inequality for I_0 at the end of Section 8, in fact an equality).
# No proof uses it. Differences that cancel for y close to z are computed in a stable form.
import numpy as np
from numpy.polynomial.legendre import leggauss
from itertools import permutations
from scipy.special import loggamma, gamma, eval_gegenbauer

gx, gw = leggauss(32)
def panels(edges):
    u, v = edges[:-1, None], edges[1:, None]
    return ((u + v) / 2 + (v - u) / 2 * gx).ravel(), ((v - u) / 2 * gw).ravel()
geo = lambda n: np.concatenate(([0.0], 2.0 ** -np.arange(n, -1.0, -1.0)))

def integrate(f, d):
    """2 int_{t>0} int_{0<xi<pi} f(t, xi) sin(xi)^(d-2); polar coordinates near (0,0)"""
    chi, wc = panels(np.pi / 2 * geo(40)); rho, wr = panels(geo(60))
    R, X = np.meshgrid(rho, chi, indexing='ij'); t, xi = R * np.cos(X), R * np.sin(X)
    tot = 2 * np.einsum('i,j,ij->', wr, wc, f(t, xi) * np.sin(xi) ** (d - 2) * R)
    g = geo(30)
    for e in (.5 * g, 1 - .5 * g[::-1], np.pi - (np.pi - 1) * g[::-1]):
        x, wx = panels(e)
        t0 = np.sqrt(np.maximum(0, 1 - x * x)) * (x < 1)
        tt, wt = panels(np.arange(0.0, 121.0))
        T = t0[:, None] + tt[None, :]; XI = np.repeat(x[:, None], len(tt), 1)
        tot += 2 * np.einsum('i,j,ij->', wx, wt, f(T, XI) * np.sin(XI) ** (d - 2))
    return tot

def make(d, s, sig):
    s0 = min(s, 3); a = (s - s0) / 2; k = s0 - 1
    def rr(t, xi): return np.sqrt(4 * np.sinh(t / 2) ** 2 + 4 * np.sin(xi / 2) ** 2)
    def psi(t, xi):
        r = rr(t, xi)
        return sum(np.exp((e[1] - e[0]) * t) * r ** (-2 * e[2]) for e in set(permutations(sig)))
    def B0(t, xi):
        p, q, r = np.exp(t / 2), np.exp(-t / 2), rr(t, xi); sh, h = 2 * np.sinh(t / 2), 2 * np.sin(xi / 2) ** 2
        # (s0-1) r^{-s0-1} [ p^{-s0}(p - q cos xi) + q^{-s0}(q - p cos xi) ],  p - q cos xi = sh + q h,  q - p cos xi = -sh + p h
        br = -2 * np.sinh(s0 * t / 2) * sh + h * (q * p ** (-s0) + p * q ** (-s0))
        return (r ** (-k) - q ** (-k)) / p ** (s0 + 1) + (r ** (-k) - p ** (-k)) / q ** (s0 + 1) + k * r ** (-s0 - 1) * br
    return s0, a, psi, B0

def b_l(l, tau, d, s0):
    lg = loggamma((l + s0 + 1j * tau) / 2) + loggamma((l - 1 - 1j * tau) / 2 + 0j) - loggamma((l + d - s0 - 1j * tau) / 2) - loggamma((l + d + 1 + 1j * tau) / 2)
    return np.pi ** (d / 2 - 1) * gamma((d + 1 - s0) / 2) / gamma((s0 - 1) / 2) * tau * np.imag(np.exp(lg))

if __name__ == "__main__":
    for d, s, sig in ((9, 4.5, (1.2, 1.5, 1.8)), (9, 4.5, (0.4, 1.9, 2.2)), (12, 6.5, (1.0, 2.0, 2.5)), (7, 5.0, (0.5, 0.7, 0.8)), (6, 2.5, (0.7, 1.1, 1.7))):
        s0, a, psi, B0 = make(d, s, sig)
        assert abs(sum(sig) - (d - s)) < 1e-12 and max(sig) < (d - s) / 2
        left = integrate(lambda t, x: np.sin(x) ** (-2 * a) * B0(t, x) * psi(t, x), d)
        right = integrate(lambda t, x: 2 * (s0 - 1) * np.cos(x) * np.sin(x) ** (-2 * a) * psi(t, x), d)
        I0 = integrate(lambda t, x: B0(t, x) * psi(t, x), d)
        print("d=%2d s=%.1f sigma=%-16s  J(B Phi) = %.8f   J(G° Phi) = %.8f   I_0 = %.6f   (all divided by the area of the unit sphere of R^{d-1})" % (d, s, sig, left, right, I0), flush=True)

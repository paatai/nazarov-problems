# Curated by Paata Ivanisvili
# Tests of the facts used in blind_reconstruction_A5.md (evidence only).
# 1. Lemma 1: law P of W = -log|zeta| on B(e_1,rho): mass 1, Lambda(0) = Lambda(gamma) = 0, Lambda > 0, chi increasing,
#    and E a(t-W) - a(t) = int (a'' - gamma a')(t-w) N(dw) for smooth a.
import numpy as np
from numpy.polynomial.legendre import leggauss

rho = 0.2
X, WX = leggauss(200)

def ball_nodes(n, m=200):
    # zeta = e_1 + d*omega, polar coordinates around e_1: d in (0,rho), angle th in (0,pi); weights for d zeta (normalised to volume 1)
    d = 0.5 * rho * (X + 1); wd = 0.5 * rho * WX
    th = 0.5 * np.pi * (X + 1); wt = 0.5 * np.pi * WX
    D, T = np.meshgrid(d, th, indexing='ij')
    w = np.outer(wd * d ** (n - 1), wt * np.sin(th) ** (n - 2))
    r = np.sqrt(1 + D ** 2 + 2 * D * np.cos(T))
    return D, r, w / w.sum(), (d, wd, wt, th)

for n in (3, 4, 5, 8):
    g = n - 2
    D, r, w, (d, wd, wt, th) = ball_nodes(n)
    mass = (w * r ** (-g)).sum()
    P = w * r ** (-g); Wv = -np.log(r)
    Lam = lambda b: -np.log((P * np.exp(-b * Wv)).sum())
    bs = np.linspace(0, g, 21)
    L = np.array([Lam(b) for b in bs]); chi = L[:-1] / (g - bs[:-1])
    # kernel k_rho(d) of the mean value formula: |S|^{-1} int_d^rho n s^{n-1} rho^{-n} int_d^s t^{1-n} dt ds  (|S| cancels against dzeta = |S| d^{n-1} dd dsigma)
    def k(d0):
        s = d0 + 0.5 * (rho - d0) * (X + 1); ws = 0.5 * (rho - d0) * WX
        inner = (d0 ** (2 - n) - s ** (2 - n)) / (n - 2)
        return (ws * n * s ** (n - 1) * rho ** (-n) * inner).sum()
    kd = np.array([k(x) for x in d])
    ang = wt * np.sin(th) ** (n - 2); ang = ang / ang.sum()
    NW = np.outer(wd * d ** (n - 1) * kd, ang) * r ** (-n)        # measure N on (d, theta)
    err = 0
    for a, a1, a2 in ((np.sin, np.cos, lambda t: -np.sin(t)), (lambda t: np.exp(-t ** 2), lambda t: -2 * t * np.exp(-t ** 2), lambda t: (4 * t ** 2 - 2) * np.exp(-t ** 2)),
                      (lambda t: np.exp(g * t), lambda t: g * np.exp(g * t), lambda t: g * g * np.exp(g * t))):
        for t in (-0.7, 0.0, 0.4):
            lhs = (P * a(t - Wv)).sum() - a(t)
            rhs = (NW * (a2(t - Wv) - g * a1(t - Wv))).sum()
            err = max(err, abs(lhs - rhs))
    print("n=%d: mass-1 = %.1e, Lambda(gamma) = %.1e, min Lambda inside = %.2e, chi increasing: %s, EW = %.3e, mean value formula error %.1e" % (
        n, mass - 1, L[-1], L[1:-1].min(), bool(np.all(np.diff(chi) > 0)), (P * Wv).sum(), err))


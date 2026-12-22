"""Curated by Paata Ivanisvili
Blind reconstruction A, target mps-alternating-cosets: the entire function S of Section 3 of the report and the interpolating functions F_j (evidence only)."""
import numpy as np
from scipy.special import gammaln, gammasgn
from scipy.signal import fftconvolve


class S:
    """xi increasing, b in [0,1), xi[l]-b[l]-xi[l-1] integer; ex = indices with an additional zero at xi-1/2; power m at 0"""
    def __init__(s, xi, b, ex, m=0):
        s.xi, s.b, s.ex, s.m = np.array(xi, float), np.array(b, float), list(ex), m
        R = s.xi[1:] - s.b[1:] - s.xi[:-1]; assert np.allclose(R, np.round(R), atol=1e-6), R
        s.sg = np.concatenate([[1.], np.cumprod((-1.) ** np.round(R))])          # sign in region k (k>=1), see (3.3)

    def reg(s, x): return np.searchsorted(s.xi, x, side='right') - 1            # region index, -1 = left of xi_1

    def logB(s, x):
        """log|B|, sign B with S(x) = B(x) sin pi(x-xi_k)   (xi_1-b_1 in place of xi_k in the region left of xi_1)"""
        x = np.asarray(x, float); L = np.zeros_like(x); sg = np.ones_like(x)
        for l, (q, b) in enumerate(zip(s.xi, s.b)):
            r = x >= q; y = x[r] - q; L[r] += gammaln(1 + y) - gammaln(1 + b + y)
            y = q - x[~r]; L[~r] += gammaln(y - b) - gammaln(y); sg[~r] *= gammasgn(y - b)
            if l in s.ex: L += np.log(np.abs(x - q + .5)); sg *= np.sign(x - q + .5)
        if s.m: L += s.m * np.log(np.abs(x)); sg *= np.sign(x) ** s.m
        k = s.reg(x); sg *= np.where(k >= 0, s.sg[np.maximum(k, 0)], 1.)
        return L, sg

    def sine(s, x):
        k = s.reg(x); base = np.where(k >= 0, s.xi[np.maximum(k, 0)], s.xi[0] - s.b[0]); return np.sin(np.pi * (x - base))


def interpolate(f, mu, val, tau, K):
    """E(tau+k), -K<=k<K, for the Lagrange formula with E(mu)=val on the zeros mu of S (mu grouped in cosets)"""
    x = tau + np.arange(-K, K); Lx, sx = f.logB(x); Lm, sm = f.logB(mu); k = f.reg(mu); L0 = Lm.max()
    par = (-1.) ** np.round(mu - f.xi[k]); c = val * np.exp(L0 - Lm) * sm * par / np.pi; tot = np.zeros(2 * K, complex)
    for kk in np.unique(k):
        sel = k == kk; m0 = mu[sel].min(); n = np.round(mu[sel] - m0).astype(int); v = np.zeros(n.max() + 1, complex); v[n] = c[sel]
        ker = 1. / (tau - m0 + np.arange(-K - len(v) + 1, K)); tot += fftconvolve(v, ker, mode='full')[len(v) - 1:len(v) - 1 + 2 * K]
    return x, tot * sx * np.exp(Lx - L0) * f.sine(x)


def synth(E, tau, K, G):
    """F(t_i) on t_i=-1/2+i/G from E(tau+k): F(t)=sum_k E(tau+k)e(-(tau+k)t)"""
    a = np.zeros(G, complex); k = np.arange(-K, K); a[k % G] = E * (-1.) ** (k % 2); t = -.5 + np.arange(G) / G
    return t, np.fft.fft(a) * np.exp(-2j * np.pi * tau * t)

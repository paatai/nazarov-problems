# Curated by Paata Ivanisvili
"""Independent implementation of the generating function S_k of constructor_A.md, Section 3, for a general chain of lattice runs.
S_k(y) = 4^k sin(pi(y-p_s)) prod_i Gamma(y-p_i+1)/Gamma(y-p_i+g_i) V(y),  V(y) = Gamma(y+M)/Gamma(y+M+binf) prod_{n<M} (y+y_n)/(y+n), y_n = n + beta(n).
For real y the first two factors are computed with the telescoped formula (3.1) (no cancellation of poles)."""
import numpy as np
from scipy.special import gammaln, gamma

class Chain:
    def __init__(self, lengths, gaps, A0=32.0):
        """lengths[i] = number of (consecutive) elements of run i, gaps[i] >= 1 = distance between max of run i and min of run i+1"""
        lam, p, x = [], [], 1.0
        for i, L in enumerate(lengths):
            p.append(x); lam.append(x + np.arange(L)); x = lam[-1][-1] + (gaps[i] if i < len(gaps) else 0)
        self.p1, self.lam, self.A0 = np.array(p), np.concatenate(lam), A0; self.runs = lam; self.p = self.p1[1:]
        G = np.array([self.p1[i + 1] - lam[i][-1] for i in range(len(p) - 1)]); q = np.maximum(np.ceil(G - 1.25 - 1e-9), 0); self.g = G - q; self.al = 1 - self.g
        assert np.all(G > 1 - 1e-9) and np.all((self.g > .25 - 1e-9) & (self.g < 1.25 + 1e-6)); self.rank = np.arange(1, len(self.lam) + 1)
    def setk(self, k):
        self.k = k; top = max(self.p1[-1], 2.0**k, self.A0); self.M = int(2*top) + 8
        P = [(max(a, self.A0), b) for a, b in zip(self.p, self.al)] + [(max(2.0**k, self.A0), 2.0)]
        n = np.arange(self.M, dtype=float); self.beta = sum(b*np.clip(np.log(np.maximum(n, 1e-9)/(Q/2))/(2*np.log(2)), 0, 1) for Q, b in P)
        self.yn = n + self.beta; self.binf = self.al.sum() + 2.0; h = np.diff(self.beta); self.hmax = np.abs(h).max(); return self
    def logV(self, y, chunk=400):
        y = np.asarray(y, float); out = np.empty(len(y)); sg = np.empty(len(y)); n = np.arange(self.M, dtype=float)
        for a in range(0, len(y), chunk):
            yy = y[a:a + chunk, None]; r = (yy + self.yn[None])/(yy + n[None]); out[a:a + chunk] = np.log(np.abs(r)).sum(1); sg[a:a + chunk] = np.where((r < 0).sum(1) % 2, -1, 1)
        big = y + self.M > 0                                             # (always true for the y that we use, or reflection below)
        t = np.where(big, gammaln(np.abs(y + self.M)) - gammaln(np.abs(y + self.M + self.binf)), 0.0)
        if not big.all():                                                # y < -M: Gamma(u)/Gamma(u+b) = Gamma(1-u-b) sin(pi(u+b))/(Gamma(1-u) sin(pi u))
            u = y[~big] + self.M; t[~big] = gammaln(1 - u - self.binf) - gammaln(1 - u) + np.log(np.abs(np.sin(np.pi*(u + self.binf))/np.sin(np.pi*u))); sg[~big] *= np.sign(np.sin(np.pi*(u + self.binf))/np.sin(np.pi*u))
        return out + t, sg
    def S(self, y):
        """log|S_k| and sign at real points that are not zeros"""
        y = np.asarray(y, float); m = np.searchsorted(self.p1, y, 'right') - 1; m = np.maximum(m, 0)            # p1[m] <= y
        L = np.log(np.abs(np.sin(np.pi*(y - self.p1[m]))))
        for i, (p, g, a) in enumerate(zip(self.p, self.g, self.al)):
            left = m >= i + 1; w = np.abs(y - p); t = np.empty_like(y)
            t[left] = gammaln(w[left] + 1) - gammaln(w[left] + g)
            t[~left] = np.log(np.abs(gamma_ratio(w[~left], a))); L += t
        z = self.zeros(-self.M + 0., self.p1[-1] + .5); par = (len(z) - np.searchsorted(z, y)) % 2                    # all zeros are real and simple: the sign follows by counting
        sg = np.where(y > self.p1[-1], np.sign(np.sin(np.pi*(y - self.p1[-1]))), np.where(par == 0, 1.0, -1.0)); return L + self.logV(y)[0] + self.k*np.log(4.0), sg
    def zeros(self, lo, hi):
        z = []
        for i in range(len(self.p1)):
            end = self.p[i] - self.g[i] if i < len(self.p) else hi + 1; z.append(self.p1[i] + np.arange(0, int(np.floor(end - self.p1[i] + 1e-6)) + 1))
        z = np.concatenate(z + [-self.yn]); return np.sort(z[(z >= lo) & (z <= hi)])
    def w(self, y):
        y = np.asarray(y, float); out = np.ones_like(y)
        for p, a in zip(self.p, self.al): out = np.where((y > 0) & (p >= y/2) & (p <= 2*y), out*((1 + np.abs(y - p))/(1 + np.abs(y)))**a, out)
        return out
def gamma_ratio(w, a):
    """Gamma(w+a)/Gamma(w), w > 0, a in [-1/4,3/4) (w+a may be negative)"""
    return np.where(w + a > 0, np.exp(gammaln(np.maximum(w + a, 1e-300)) - gammaln(w)), gamma(np.where(w + a > 0, 1.0, w + a))*np.exp(-gammaln(w)))
def dist(y, z):
    j = np.clip(np.searchsorted(z, y), 1, len(z) - 1); return np.minimum(np.abs(y - z[j]), np.abs(y - z[j - 1]))
def dyadic(s, kind, rng, grow=2.0):
    """s runs; the starting ranks grow at least by the factor grow; kind of the junctions: 'half', 'plus' (all exponents near 3/4), 'minus' (all -1/4), 'random', 'short' (runs of length 1-3, long empty gaps)"""
    L, r = [], 1
    for i in range(s): n = max(1, int(np.ceil((grow - 1)*r))); L.append(n); r += n
    G = {'half': lambda: rng.choice([1.5, 2.5]), 'plus': lambda: rng.integers(1, 3) + .26, 'minus': lambda: rng.integers(1, 3) + .25, 'random': lambda: 1 + 2*rng.random(), 'short': lambda: 1 + 2*rng.random()}[kind]
    gaps = [G() for _ in range(s - 1)]
    if kind == 'short':          # every run keeps its rank growth, but gaps inside: here only the last points matter; use many one-point runs separated by gaps of the size of the rank
        gaps = [1 + rng.random()*2*(2**i) for i in range(s - 1)]
    return L, gaps

# Curated by Paata Ivanisvili
"""Hostile audit A5, tests 2 and 3. Radial f = e^{-(n-2)l} h(l), l = log|x|.  M_lambda on radial functions is a supremum of convolutions in l:
F e^{(n-2)l} = sup over (kappa, shift s in {-1,0,1}) of W * h, ball with centre (1-s*lam*kappa) y and radius kappa |y|.
Test 2 (Corollary 2, lambda = 0): int (H^p0 - h^p0) dl >= c sup_l (mean of h over (l-1,l))^p0.   Test 3 (Theorem 3): int (H^p0-h^p0) dl >= c lambda int h^p0 dl for non-increasing f."""
import numpy as np, sys
from scipy.special import betainc
from scipy.signal import fftconvolve
def kernel(n, c, r, d):
    """weights of the ball B(c e, r) on the grid u = d*j (cells), times e^{-(n-2)u}"""
    lo = np.log(max(c-r, 1e-7*(c+r))) if c > r else np.log(1e-5*(c+r)); hi = np.log(c+r)
    j = np.arange(int(np.floor(lo/d))-1, int(np.ceil(hi/d))+2); S = 24                                     # S sub-points per cell
    u = (j[:, None]+(np.arange(S)+.5)/S-.5)*d; t = np.exp(u); x = (t*t+c*c-r*r)/(2*t*max(c, 1e-12))
    fr = np.where(t <= r-c, 1., np.where(np.abs(x) >= 1, 0., np.where(x >= 0, .5*betainc((n-1)/2, .5, np.clip(1-x*x, 0, 1)), 1-.5*betainc((n-1)/2, .5, np.clip(1-x*x, 0, 1)))))
    w = n*t**n/r**n*fr*d/S; w = w*np.exp(-(n-2)*u); return j, w.sum(1)
def make(n, lam, d, kap=None):
    kap = np.concatenate([np.geomspace(.03, .97, 26), [1.0, 1.05, 1.15, 1.3, 1.6, 2, 2.6, 3.5, 5, 8, 14]]) if kap is None else kap; out = []
    for k in kap:
        for s in ((0,) if lam == 0 else (1, -1)):
            c = 1-s*lam*k if s*lam*k < 1 else 0.; out.append(kernel(n, c, k, d))
    return out
def maxi(h, K, d):
    H = h.copy(); N = len(h)
    for j, w in K:
        full = fftconvolve(h, w[::-1]); i0 = -j[0]-0            # (W*h)(i) = sum_j w_j h(i+j)
        idx = np.arange(N)+j[-1]; v = np.where((idx >= 0) & (idx < len(full)), full[np.clip(idx, 0, len(full)-1)], 0.); H = np.maximum(H, v)
    return H
if __name__ == '__main__':
    d = .05
    for n in (3, 4, 6):
        p = n/(n-2); K0 = make(n, 0., d)
        l = np.arange(-60, 260, d); one = np.ones_like(l); mid = (l > 40) & (l < 160)
        chk = max(np.sum(w) for j, w in K0); print('n=%d: largest mass of the kernels for lambda=0 (should be 1, harmonicity): %.6f' % (n, chk))
        rng = np.random.default_rng(1); best = (9,)
        for name, h in [('taper L=%g' % L, np.clip(1-l/L, 0, 1)*(l > 0)+(l <= 0)*np.exp((n-2)*np.minimum(l, 0))) for L in (1, 3, 10, 30, 100)]+[('power taper L=%g' % L, np.clip(1-l/L, 0, 1)**3*(l > 0)+(l <= 0)*np.exp((n-2)*np.minimum(l, 0))) for L in (10, 100)]+[('plateau 100', ((l > 0) & (l < 100))*1.+(l <= 0)*np.exp((n-2)*np.minimum(l, 0)))]:
            H = maxi(h, K0, d); G = np.sum(H**p-h**p)*d; m = np.convolve(h, np.ones(int(1/d))*d)[:len(h)].max()
            print('   Corollary 2, %-18s gain/sup b^p0 = %.4f' % (name, G/m**p))
        for t in range(40):
            h = sum(rng.uniform(.1, 1)*np.exp(-((l-rng.uniform(0, 60))/rng.uniform(.3, 12))**2) for _ in range(rng.integers(1, 6)))
            H = maxi(h, K0, d); G = np.sum(H**p-h**p)*d; m = np.convolve(h, np.ones(int(1/d))*d)[:len(h)].max(); best = min(best, (G/m**p,))
        print('   Corollary 2, 40 random radial functions: smallest gain/sup b^p0 = %.4f' % best[0])
        for lam in (.2, .05, .0125, .003):
            K = make(n, lam, d); r = []
            for L in (.5, 2, 8, 30, 100, 200):
                for q in (1, 3):
                    h = np.clip(1-l/L, 0, 1)**q*(l > 0)+(l <= 0)*np.exp((n-2)*np.minimum(l, 0)); f = h*np.exp(-(n-2)*l)
                    assert np.all(np.diff(f) <= 1e-12*np.exp(-(n-2)*l[1:])+1e-300)
                    H = maxi(h, K, d); r.append((np.sum(H**p-h**p)*d/(lam*np.sum(h**p)*d), L, q))
            print('   Theorem 3, lambda=%.4f: smallest gain/(lambda ||f||^p0) = %.4f at L=%g, q=%d ; upper bound ((1+lam)^(n p0)-1)/lam = %.3f' % ((lam,)+min(r)+(((1+lam)**(n*p)-1)/lam,)))

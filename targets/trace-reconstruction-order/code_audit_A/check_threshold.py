"""Hostile audit A of trace-reconstruction-order (N203): illustration of the threshold 2^b in Theorem 1 (evidence only).
Words of Section 4.4 with Thue-Morse signs of length L = 2^s, s even (s vanishing moments), retention p = 1/2, no padding effects.
(For odd s the two motifs are mirror images, which kills one more moment of all pair products and hides the effect.)
For j = 1, 2, 3, 4 the largest value of |E[Y_{s1}...Y_{sj}](x) - E[...](y)| over a grid of (s1, d1, ..., d_{j-1}), d = differences of the s_i,
is computed by FFT (gaps have the law nu_d).  b = 1: one scale (2 points should already see the difference); b = 2: two scales
(1, 2, 3 points are suppressed by about K^(-s/2) relative to 4 points, once K is large compared with L^2 = 4^s).
So s = 2 (L^2 = 16) shows the effect; the rows with s = 4 (L^2 = 256 > K) are below the asymptotic range and allow no conclusion."""
import numpy as np, sys, time
from scipy.special import gammaln
from scipy.fft import rfft, irfft, next_fast_len
p = .5; q = 1-p
def tm(s):
    v = np.array([1])
    for _ in range(s): v = np.concatenate([v, -v])
    return v
def words(b, K, sg):
    pl, mi = np.array([0.]), np.array([1.]); S = 1
    for j in range(b):
        P = K*S; run = np.tile(pl, P)
        a = np.concatenate([run]+[pl if c == 1 else mi for c in sg]+[run]); c_ = np.concatenate([run]+[mi if c == 1 else pl for c in sg]+[run])
        pl, mi = a, c_; S = len(pl)
    return pl, mi
def lognu(m, l): return gammaln(l)-gammaln(m)-gammaln(l-m+1)+m*np.log(p)+(l-m)*np.log(q)
class Eng:
    def __init__(s, n): s.n = n; s.N = next_fast_len(2*n); s.c = {}
    def F(s, d):
        if d not in s.c:
            l = np.arange(1, s.n); v = np.zeros(s.N); i = l >= d; v[l[i]] = np.exp(lognu(d, l[i].astype(float))); s.c[d] = np.conj(rfft(v))
        return s.c[d]
    def shift(s, d, h): return irfft(s.F(d)*rfft(h, s.N), s.N)[:s.n]      # sum_l nu_d(l) h(a+l)
def sup(b, K, s, cap):
    x, y = words(b, K, tm(s)); n = len(x); E = Eng(n); S1 = 2*K+2**s if b == 2 else 0
    a = np.arange(n); mid = p*n/2; sd = np.sqrt(n/2*q*p); s1 = np.unique(np.clip((mid+sd*np.linspace(-4, 4, 121)).astype(int), 1, n))
    lo, hi = int(max(0, n/2-14*sd/p)), int(min(n, n/2+14*sd/p)); A = np.arange(lo, hi)
    W = np.zeros((len(s1), hi-lo))
    for i, m in enumerate(s1):
        l = A+1.; ok = l >= m; W[i, ok] = np.exp(lognu(float(m), l[ok]))
    val = lambda h: float(np.abs(W@h[lo:hi]).max())
    small = [1, 2, 3]; far = sorted({int(z) for z in ([p*S1*t for t in (1, 1.5, 2, 3)] if b == 2 else [8, 20, 60])}|{int(z) for z in np.geomspace(6, p*n/6, 7)})
    r = [val(x-y), 0, 0, 0]
    hx = {}; hy = {}
    for d in small+far: hx[d] = x*E.shift(d, x); hy[d] = y*E.shift(d, y); r[1] = max(r[1], val(hx[d]-hy[d]))
    ds = small+far
    for d1 in ds:
        for d2 in ds:
            h = x*E.shift(d1, hx[d2]); g = y*E.shift(d1, hy[d2]); r[2] = max(r[2], val(h-g))
    for e1 in (1, 2):
        for d in ([int(p*S1*t) for t in (.5, 1, 1.5, 2, 3)] if b == 2 else [1, 2, 3]):
            for e2 in (1, 2):
                h = x*E.shift(e1, x*E.shift(d, hx[e2])); g = y*E.shift(e1, y*E.shift(d, hy[e2])); r[3] = max(r[3], val(h-g))
    return n, r
if __name__ == '__main__':
    print('  b    K  s         n      1 point     2 points     3 points     4 points   | ratio to 4 points:  1       2       3')
    for b, K, s in ((1, 5000, 2), (1, 20000, 2), (1, 80000, 2), (2, 8, 2), (2, 16, 2), (2, 32, 2), (2, 64, 2), (2, 8, 4), (2, 16, 4), (2, 32, 4)):
        n, r = sup(b, K, s, 0); print(f'{b:3d} {K:6d} {s:2d} {n:9d}  '+'  '.join(f'{v:.3e}' for v in r)+('   |               '+'  '.join(f'{v/r[3]:6.3f}' for v in r[:3]) if b == 2 else ''), flush=True)

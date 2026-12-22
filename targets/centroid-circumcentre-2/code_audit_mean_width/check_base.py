# Base (blind_reconstruction_A2.md, Sections 2 and 4), needed for d >= 7.  Part 1: ball arithmetic; parts 2-4: evidence only.
import numpy as np
from flint import arb, ctx
ctx.prec = 80
# 1. Lemma 3: J(x) >= 1+0.17 sin^2 x.  Table of the text (I increasing, D decreasing), and once more with 2000 intervals
I = lambda k: 2*k/3+2*k**3/15-arb(136)/100*(1-k*k)
def D(k): s = (1-k*k).sqrt(); return ((1+s)/k).log()-1/(1+s)
T = '0 .29 .38 .44 .48 .52 .55 .58 .61 .64 .67 .7072'.split(); m = [I(arb(l))+D(arb(r)) for l, r in zip(T, T[1:])]; assert all(x > 0 for x in m) and arb(T[-1])**2 > arb(1)/2
print('1. Lemma 3, table: all 11 sums > 0, smallest %s' % min(m, key=float).str(4)); assert arb(17)/100*6 > 1 and 2/(1+arb(2).sqrt()) > arb(68)/100
# largest constant c with J >= 1+c sin^2 x (floating point), and the dimension that it would give
x = np.linspace(1e-4, np.pi-1e-4, 400001); s, k = np.sin(x/2), np.cos(x/2); J = .5*(1+s+k+k*k*np.arctanh(s)-s*s*np.arctanh(k)); c = ((J-1)/np.sin(x)**2).min(); print('   largest constant in Lemma 3: %.4f; the argument of Section 4 needs c(d-1) >= 1, so d >= %.2f' % (c, 1+1/c))
# 2. (2.2) against quadrature of f; Lemma 1 for random data
rng = np.random.default_rng(9); t = (np.arange(400000)+.5)/400000*2*np.pi
def f(b, a):
    with np.errstate(divide='ignore', invalid='ignore'): L = np.where((a != 0) & (np.abs(b) > np.abs(a)), np.log(np.abs(b)/np.where(a == 0, 1, np.abs(a))), 0)
    return np.maximum(np.abs(b), np.abs(a))+np.abs(a)+np.sign(b)*a*L
err = max(abs(f(np.cos(t-y), np.cos(t)).mean()*np.pi/4-.5*(1+np.sin(y/2)+np.cos(y/2)+np.cos(y/2)**2*np.arctanh(np.sin(y/2))-np.sin(y/2)**2*np.arctanh(np.cos(y/2)))) for y in (.01, .3, 1., 1.6, 2.5, 3.1)); w = 9
for _ in range(100000):
    n = rng.integers(2, 7); lam = rng.dirichlet(np.ones(n)); a = rng.normal(size=n)*np.exp(rng.normal(size=n)*rng.choice([0, 2])); a -= lam@a; b = rng.normal()*np.exp(rng.normal()*2); w = min(w, (max(b, a.max())-min(b, a.min())-lam@f(np.full(n, b), a))/(1+abs(b)+np.abs(a).max()))
print('2. (2.2) against quadrature: %.1e;  Lemma 1, smallest difference %.1e' % (err, w))
# 3. Lemma 4 and the final linear inequality of Section 4 for d = 7,...,40 (coefficients in exact form)
from fractions import Fraction as F
for d in range(7, 1000): assert F(17, 100)*(d-1)-1 > 0 and d-F(34, 100)*(d-1) > 0 and (d-1)-F(d-1, 2) > 0
w = 9
for _ in range(100000):
    n = rng.integers(2, 5); m_ = rng.integers(2, 6); p = rng.normal(size=(m_, n)); p /= np.linalg.norm(p, axis=1)[:, None]; lam = rng.dirichlet(np.ones(m_)); z = -(lam@p); r = np.linalg.norm(z)
    if r < 1e-9: continue
    p = np.r_[p, [z/r]]; lam = np.r_[lam, r]/(1+r); v, z = rng.normal(size=(2, n)); v /= np.linalg.norm(v); z = v+z*rng.choice([.01, .3, 3]); z /= np.linalg.norm(z); e = 1+(p@v).min(); w = min(w, lam@(1-(p@z)**2)-e+1-(z@v)**2)
print('3. coefficients of Section 4 positive for 7 <= d < 1000; Lemma 4, smallest difference %.1e' % w)

# Curated by Paata Ivanisvili
# Numerical checks for the second audit of version 2 (evidence only; no proof depends on them).
# 1. Var n(r): formula (5.1), Prosen's formula (1996, eq. (29)), and the expansion c1 r + c2/r.
# 2. Z_p in (1.7) against the formula of Ghosh and Nishry.
# 3. Lemma 4.2: the mean of n(r) under Q_r, for a non-Gaussian-shaped function s.
# 4. Theorem 1.4: the bound of Lemma 6.1 (upper) and -log P(E) of (6.10) (lower) against r^4 Z.
# 5. Section 6.4: zeros counted for samples of the conditional law, both signs.
import math, numpy as np, mpmath as mp
from scipy.special import gammaln
from scipy.optimize import brentq
mp.mp.dps = 30
rng = np.random.default_rng(20261222)

def var_series(r, J=60):
    r = mp.mpf(r); f = lambda x: mp.exp(-x)*(mp.besseli(0, x)-mp.besseli(1, x))
    J = max(J, int(60/r**2)+5); s = mp.fsum(f(2*j*r*r) for j in range(1, J))
    a = lambda nu, k: mp.fprod((4*nu**2-(2*i-1)**2) for i in range(1, k+1))/(mp.factorial(k)*8**k)
    for k in range(1, 14):
        s += (-1)**k*(a(0, k)-a(1, k))*(2*r*r)**(-k-mp.mpf(1)/2)/mp.sqrt(2*mp.pi)*mp.zeta(k+mp.mpf(1)/2, J)
    return 2*r**4*s
def phi(s):
    return (mp.exp(-2*s)*(mp.exp(s)-1-s)**2+mp.exp(-s)*(mp.exp(-s)-1+s)**2)/(mp.pi**2*(1-mp.exp(-s))**3)
def var_prosen(r):
    r = mp.mpf(r)
    g = lambda t: (mp.acos(mp.sqrt(t))-mp.sqrt(t*(1-t)))*(phi(4*r*r*t) if t > 1e-12 else 2*r*r*t/mp.pi**2)
    return r**2*(1-r**2)+8*mp.pi*r**4*mp.quad(g, [0, 0.02, 0.1, 0.3, 0.6, 1])
c1 = mp.zeta(1.5)/(4*mp.sqrt(mp.pi)); c2 = 3*mp.zeta(2.5)/(64*mp.sqrt(mp.pi))
print("1. variance"); worst = 0
for r in (0.5, 1, 2, 5):
    A, B = var_series(r), var_prosen(r); worst = max(worst, abs(A/B-1)); print("  r=%-4s (5.1) %s  Prosen (29) %s  c1 r + c2/r %s" % (r, mp.nstr(A, 14), mp.nstr(B, 14), mp.nstr(c1*r+c2/r, 8)))
assert worst < 1e-14
for r in (10, 40, 160): print("  r=%-4d r^3 (Var - c1 r - c2/r) = %s" % (r, mp.nstr((var_series(r)-c1*r-c2/r)*mp.mpf(r)**3, 8)))

psi = lambda x: x*math.log(x)-x+1 if x > 0 else 1.0
def Zq(p):                      # Ghosh-Nishry: |int_p^q x log x dx|
    F = lambda x: x*x/2*math.log(x)-x*x/4 if x > 0 else 0.0
    if p == 0: q = math.e
    elif p >= math.e: q = 0.0
    elif p < 1: q = brentq(lambda x: psi(x)-psi(p), 1, 3)
    else: q = brentq(lambda x: psi(x)-psi(p), 1e-300, 1)
    return abs(F(q)-F(p))
def Zdef(p):
    x = np.linspace(0, 6, 1200001); y = np.ones_like(x); y[1:] = x[1:]*np.log(x[1:])-x[1:]+1
    v = np.maximum(psi(p)-y, 0); return float(np.sum((v[1:]+v[:-1])/2)*(x[1]-x[0]))
print("2. Z_p"); d = 0
for p in (0, 0.3, 0.9, 1.1, 2, 2.9, 4): d = max(d, abs(Zq(p)-Zdef(p)))
print("  largest difference of the two formulas for p in {0,.3,.9,1.1,2,2.9,4}: %.1e;  Z_0 - e^2/4 = %.1e" % (d, Zq(0)-math.e**2/4)); assert d < 1e-6

print("3. Lemma 4.2, s(y) = 1+3exp(-(y-2)^2)-0.9exp(-(y+1)^2)")
s = lambda y: 1+3*np.exp(-(y-2)**2)-0.9*np.exp(-(y+1)**2)
y = np.linspace(-12, 12, 480001); w = np.exp(-y*y/2); delta = float((y*s(y)*w).sum()/(s(y)*w).sum())
for r in (10, 40, 160):
    k = np.arange(0, int(r*r+14*r)+20); lw = 2*k*math.log(r)-gammaln(k+1)-r*r; ww = np.exp(lw)*s((k-r*r)/r); print("  r=%-4d (E n(r) - r^2)/r = %.5f   delta = %.5f" % (r, float(((k-r*r)*ww).sum()/ww.sum())/r, delta))

def loglam(r, k): return -r*r+2*k*np.log(r)-gammaln(k+1)
print("4. Theorem 1.4: D_up = (upper bound of log P + r^4 Z)/(t log a),  D_low = (-log P(E) - r^4 Z)/(t log a),  a = t/r")
for r in (30., 200., 1000.):
    for a in (4., 12., 40., 120.):
        for sg in (1, -1):
            t = a*r; p = 1+sg*t/r**2
            if t > 2*r*r or p < 0.25: continue
            Q = r*r*psi(p); ss = Q/2-2*math.log(a); r4Z = r**4*Zq(p)
            k = np.arange(0, int(8*r*r)+50); kr = k/r**2; ps = np.where(k > 0, kr*np.log(np.maximum(kr, 1e-300))-kr+1, 1.0)
            if ss < 1: up = float('nan')
            else:
                W = k[r*r*ps <= 2*ss]; M = len(W); up = (-2*M*ss+M+M*math.log(1+2*ss)-np.sum(np.log(M)+loglam(r, W))+r4Z)/(t*math.log(a))
            B = 2.0; m = math.ceil(r*r+t+B*r/a) if sg > 0 else math.floor(r*r-t-B*r/a)
            L = loglam(r, k); idx = (k < m) if sg > 0 else (k > m); K = k[idx & (L > L[m]-6*math.log(a))]
            low = (np.sum(L[K]-L[m]+6*math.log(a)+math.log(2))-r4Z)/(t*math.log(a))
            print("  r=%-5g a=%-4g sign %+d: D_up = %6.2f  D_low = %6.2f  |K|/t = %.2f" % (r, a, sg, up, low, len(K)/t))

print("5. conditional law: number of samples with +-(n(r)-r^2) > t, and extreme values of +-(m-n(r))")
def count_zeros(co, r, N=16384):
    # winding number of the Taylor polynomial on |z|=r; co_k already contains r^k/sqrt(k!) e^{-r^2/2}
    f = np.fft.ifft(co, N)*N; ang = np.angle(np.roll(f, -1)/f); return int(round(ang.sum()/(2*math.pi))), float(np.abs(ang).max())
for r in (10., 16.):
    for a in (3., 5.):
        for sg in (1, -1):
            t = a*r; B = 2.0
            m = math.ceil(r*r+t+B*r/a) if sg > 0 else math.floor(r*r-t-B*r/a)
            k = np.arange(0, int(r*r+12*r+3*t)+40); L = loglam(r, k); idx = (k < m) if sg > 0 else (k > m)
            K = idx & (L > L[m]-6*math.log(a)); s2 = np.where(K, np.exp(-6*math.log(a)+L[m]-np.where(K, L, L[m])), np.inf)
            good = 0; diffs = []; worstang = 0
            for _ in range(200):
                e = rng.exponential(size=len(k)); u = rng.random(len(k)); e = np.where(K, -np.log1p(-u*(-np.expm1(-np.minimum(s2, 700)))), e)
                z = np.sqrt(e)*np.exp(2j*math.pi*rng.random(len(k))); n, wa = count_zeros(z*np.exp(L/2), r); worstang = max(worstang, wa)
                good += sg*(n-r*r) > t; diffs.append(sg*(m-n))
            print("  r=%-3g t=%-4g sign %+d: %d of 200;  +-(m-n) between %d and %d;  B r/a = %.1f;  largest phase step %.2f" % (r, t, sg, good, min(diffs), max(diffs), B*r/a, worstang))

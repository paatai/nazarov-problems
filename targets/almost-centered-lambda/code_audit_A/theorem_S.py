# Curated by Paata Ivanisvili
# Audit A of constructor_A2.md.  (1) Step 1: |grad N|^2 <= (n-2)/n N for N = Gamma*1_Omega, random bounded sets Omega, n = 3,4,5 (Monte Carlo at the point 0).
# (2) Theorem S, n = 3: t^3 |{f>t}| non-increasing for f = sum a_i/|x-x_i| with random (not collinear) charges, and for f = potential of random radial/spread measures; importance sampling.
# (3) Corollary S1 for ellipsoids (exact one-dimensional integral), n = 3..6; the simpler inequality area^2 >= n/(n-2) cap*vol, which would imply S1 by Cauchy-Schwarz, FAILS for two far balls.
import numpy as np
from math import gamma, pi
rng = np.random.default_rng(7)
print('(1) max over random sets of |grad N|^2 / ((n-2)/n N) (must be <= 1; = 1 for a ball touching 0)')
for n in (3, 4, 5):
    S = 2*pi**(n/2)/gamma(n/2); best = 0; vals = []
    for trial in range(300):
        m = 40000; R = 3.; y = rng.normal(size=(m, n)); y *= (R*rng.random(m)[:, None]**(1/2))/np.linalg.norm(y, axis=1)[:, None]    # radius density 2 rho/R^2: weight for int g dy: g*S*rho^{n-1}*R^2/(2 rho)
        rho = np.linalg.norm(y, axis=1); k = rng.integers(1, 5); cen = rng.normal(size=(k, n)); rad = rng.random(k)*1.4+.1
        if trial % 3 == 0: k = 1; cen = np.eye(n)[:1]*rng.uniform(.3, 1.4); rad = np.array([cen[0, 0]*(1 if trial % 2 else rng.uniform(.7, 1.3))])
        ins = np.zeros(m, bool)
        for c, r in zip(cen, rad): ins |= ((y-c)**2).sum(1) < r*r
        if trial % 5 == 4: ins &= rng.random(m) < .7                                                                                    # density < 1: also allowed (bathtub)
        w = ins*S*rho**(n-1)*R**2/(2*rho)/m; N = (w/((n-2)*S*rho**(n-2))).sum(); g = (w[:, None]*y/(S*rho[:, None]**n)).sum(0)
        if N > 0: vals.append((g@g)/((n-2)/n*N))
    print(f'  n={n}: max {max(vals):.4f}, median {np.median(vals):.3f}')
print('(2) n=3: largest value of t^3 V(t) / (min over smaller t of s^3 V(s)) (must be <= 1), over 24 levels in 4 decades')
def vol(xc, a, M=1500000, soft=None):
    k = len(a); lo, hi = np.log(1e-4), np.log(1e4); i = rng.integers(0, k, M); r = np.exp(rng.uniform(lo, hi, M)); d = rng.normal(size=(M, 3)); d /= np.linalg.norm(d, axis=1)[:, None]; y = xc[i]+r[:, None]*d
    dens = np.zeros(M); f = np.zeros(M)
    for j in range(k):
        q = np.linalg.norm(y-xc[j], axis=1); dens += ((q > 1e-4) & (q < 1e4))/(k*4*pi*np.maximum(q, 1e-12)**3*(hi-lo)); f += a[j]/(np.maximum(q, soft[j]) if soft is not None else q)
    return f, 1/dens
worst = 0; rows = []
for trial in range(24):
    k = int(rng.integers(2, 9)); xc = rng.normal(size=(k, 3))*10**rng.uniform(-1, 1); a = 10**rng.uniform(-1, 1, k); soft = None if trial % 2 else 10**rng.uniform(-1.5, .3, k)
    f, w = vol(xc, a, soft=soft); T = np.logspace(-2.2, 1.8, 24)*a.sum()/(1+np.abs(xc).max()); A = np.array([t**3*w[f > t].mean()*(f > t).mean() if (f > t).any() else 0 for t in T]); mn = np.minimum.accumulate(A); q = np.max(A[1:]/np.maximum(mn[:-1], 1e-300)*(A[1:] > 0)); rows.append(q)
    if trial < 4: print('  example', trial, 'k =', k, 'softened' if soft is not None else 'point charges', ': t^3V/(4pi/3) =', np.round(A[::4]/(4*pi/3), 3), ' (sum a)^3 =', round(a.sum()**3, 3), ' sum a^3 =', round((a**3).sum(), 3))
print('  max ratio over 24 random examples:', np.round(max(rows), 4), '(Monte Carlo error about 2e-3)')
print('(3) ellipsoids: (int dS/|d_nu u|) / (n/(n-2)|Omega|) = (n-2)/2 bbar int_0^inf prod(1+b_i t)^(-1/2) dt >= 1')
for n in (3, 4, 5, 6):
    mn = 9
    for _ in range(300):
        b = 10**rng.uniform(-2, 2, n); u = np.linspace(-25, 25, 6001); t = np.exp(u); g = np.exp(-.5*np.log1p(np.outer(t, b)).sum(1))*t; mn = min(mn, (n-2)/2*b.mean()*np.trapezoid(g, u))
    print(f'  n={n}: minimum over 300 random ellipsoids {mn:.5f}')
r1, r2 = 1., .2; print('  two far balls, n=3, radii 1 and 0.2: area^2/(3 cap vol) = %.4f (< 1), while (S1)/3|Omega| = %.4f' % ((r1**2+r2**2)**2*(4*pi)**2/(3*4*pi*(r1+r2)*4*pi/3*(r1**3+r2**3)), ((4*pi*r1**2*r1+4*pi*r2**2*r2))/(3*4*pi/3*(r1**3+r2**3))))

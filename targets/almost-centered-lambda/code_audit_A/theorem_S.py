# Curated by Paata Ivanisvili
# Audit A of constructor_A2.md.  (1) Step 1: |grad N|^2 <= (n-2)/n N for N = Gamma*1_Omega, random unions of balls, n = 3,4,5 (polar coordinates at the point 0).
# (2) Theorem S, n = 3: t^3 |{f>t}| non-increasing for f = sum a_i/|x-x_i| with random (not collinear) charges, and with softened charges a_i/max(|x-x_i|, s_i); importance sampling with standard errors.
# (3) Corollary S1 for ellipsoids (exact one-dimensional integral), n = 3..6; the simpler inequality area^2 >= n/(n-2) cap*vol, which would imply S1 by Cauchy-Schwarz, FAILS for two far balls.
import numpy as np
from math import gamma, pi
rng = np.random.default_rng(7)
print('(1) max over random sets of |grad N|^2 / ((n-2)/n N) at 0 (must be <= 1 up to the discretization of the directions; = 1 for a ball touching 0)')
# polar coordinates: grad N(0) = mean_w( w l(w) ), N(0) = mean_w( int_{rho w in Omega} rho drho )/(n-2); unions of up to 4 balls, intervals on 8000 directions
for n in (3, 4, 5):
    vals = []
    for trial in range(150):
        d = rng.normal(size=(4000, n)); d /= np.linalg.norm(d, axis=1)[:, None]; d = np.concatenate([d, -d]); k = 1 if trial % 3 == 0 else int(rng.integers(2, 5))
        cen = rng.normal(size=(k, n)); rad = rng.random(k)*1.4+.1
        if k == 1: rad = np.array([np.linalg.norm(cen[0])*(1 if trial % 2 else rng.uniform(.7, 1.3))])
        g = np.linspace(0, 6, 1201)[:, None]; h = g[1, 0]; ins = np.zeros((1201, len(d)), bool)
        for c, r in zip(cen, rad): ins |= g*g-2*g*(d@c)[None]+c@c < r*r
        l1 = ins.sum(0)*h; l2 = (ins*g).sum(0)*h; N = l2.mean()/(n-2); G = (d*l1[:, None]).mean(0); vals.append((G@G)/((n-2)/n*N) if N > 0 else 0)
    print(f'  n={n}: max {max(vals):.4f}, median {np.median(vals):.3f}')
print('(2) n=3: t^3 V(t), V(t)=|{f>t}|, 24 levels: largest increase A(t2)-A(t1), t1<t2 consecutive, in units of its standard error (all others are negative)')
def sample(xc, a, soft, M):
    k = len(a); lo, hi = np.log(1e-4), np.log(1e4); i = rng.integers(0, k, M); r = np.exp(rng.uniform(lo, hi, M)); d = rng.normal(size=(M, 3)); d /= np.linalg.norm(d, axis=1)[:, None]; y = xc[i]+r[:, None]*d; dens = np.zeros(M); f = np.zeros(M)
    for j in range(k):
        q = np.linalg.norm(y-xc[j], axis=1); dens += ((q > 1e-4) & (q < 1e4))/(k*4*pi*np.maximum(q, 1e-12)**3*(hi-lo)); f += a[j]/np.maximum(q, soft[j])
    return f, 1/dens
zs = []; dec = []
for trial in range(12):
    k = int(rng.integers(2, 9)); xc = rng.normal(size=(k, 3))*10**rng.uniform(-1, 1); a = 10**rng.uniform(-1, 1, k); soft = np.zeros(k) if trial % 2 else 10**rng.uniform(-1.5, .3, k)
    T = np.logspace(-2., 1.8, 24)*a.sum()/(1+np.abs(xc).max()); s1 = np.zeros(24); D1 = np.zeros(23); D2 = np.zeros(23); M = 0
    for rep in range(6):
        f, w = sample(xc, a, soft, 700000); B = np.array([t**3*w*(f > t) for t in T]); s1 += B.sum(1); dB = B[1:]-B[:-1]; D1 += dB.sum(1); D2 += (dB**2).sum(1); M += len(f)
    A = s1/M; mD = D1/M; se = np.sqrt((D2/M-mD**2)/M); ok = (A[1:] > 0) & (se > 0); zs.append(np.max((mD/np.maximum(se, 1e-300))[ok])); dec.append(np.min((mD/A[:-1])[ok]))
    if trial < 4: print('  example', trial, 'k =', k, 'softened' if trial % 2 == 0 else 'point charges', ': t^3V/(4pi/3) =', np.round(A[::4]/(4*pi/3), 2), ' (sum a)^3 =', round(a.sum()**3, 2), ' sum a^3 =', round((a**3).sum(), 2))
print('  largest z-scores in the 12 examples:', np.round(zs, 1))
print('(3) ellipsoids: (int dS/|d_nu u|) / (n/(n-2)|Omega|) = (n-2)/2 bbar int_0^inf prod(1+b_i t)^(-1/2) dt >= 1')
for n in (3, 4, 5, 6):
    mn = 9
    for _ in range(300):
        b = 10**rng.uniform(-2, 2, n); u = np.linspace(-25, 25, 6001); t = np.exp(u); g = np.exp(-.5*np.log1p(np.outer(t, b)).sum(1))*t; mn = min(mn, (n-2)/2*b.mean()*np.trapezoid(g, u))
    print(f'  n={n}: minimum over 300 random ellipsoids {mn:.5f}')
r1, r2 = 1., .2; print('  two far balls, n=3, radii 1 and 0.2: area^2/(3 cap vol) = %.4f (< 1), while (S1)/3|Omega| = %.4f' % ((r1**2+r2**2)**2*(4*pi)**2/(3*4*pi*(r1+r2)*4*pi/3*(r1**3+r2**3)), ((4*pi*r1**2*r1+4*pi*r2**2*r2))/(3*4*pi/3*(r1**3+r2**3))))

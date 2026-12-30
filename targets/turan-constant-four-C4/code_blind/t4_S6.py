# Curated by Paata Ivanisvili
# S6: (i) check of the identity h(1)-Th(1) = (1/2) int_0^1 (Th(1)-Th(y)) (1-y)^(-3/2) dy,
#     (ii) search for sums with V >= m log 4 and test of -(log|p|)'(b) (e-b)/m at the maximum.
import numpy as np
from mpmath import mp, mpf, quad, log, sin, cos, pi, sqrt, fabs
mp.dps = 20
def T(h, r, brk=()):
    pts = sorted(set([mpf(0), pi/2] + [mp.asin(sqrt(b/r)) for b in brk if 0 < b < r]))
    return quad(lambda t: h(r*sin(t)**2), pts)*2/pi
for (name, phi, m, brk) in [('|2+cos y|, m=2', lambda y: log(2+cos(y)), 2, []), ('|sin(3y+1)|, m=1', lambda y: log(fabs(sin(3*y+1))), 1, [mpf((3.14159265358979323846-1)/3)])]:
    h = lambda y: phi(y) - m*log(y)
    lhs = h(mpf(1)) - T(h, mpf(1), brk)
    T1 = T(h, mpf(1), brk)
    rhs = quad(lambda s: (T1 - T(h, 1-s**2, brk))*2/s**2, [0.02, 0.3, 0.5, 0.8, 1])/2
    d = (T1 - T(h, 1-mpf('0.0004'), brk))/mpf('0.0004'); rhs += d*mpf('0.02')
    print(name, 'lhs', mp.nstr(lhs, 8), 'rhs', mp.nstr(rhs, 8))
# (ii) numpy search: y = e-x, theta grid for the arcsine law
rng = np.random.default_rng(3)
th = (np.arange(4000)+0.5)/4000*np.pi/2; s2 = np.sin(th)**2
def study(lam, c, m):
    f = lambda y: np.log(np.abs((c[None, :]*np.exp(-1j*lam[None, :]*np.atleast_1d(y)[:, None])).sum(1))+1e-300)
    rho = np.exp(np.linspace(np.log(1e-3), np.log(40/np.ptp(lam)), 1500))
    Th = np.array([f(r*s2).mean() for r in rho]) - m*np.log(rho/4)
    h = f(rho) - m*np.log(rho)
    hs = np.maximum.accumulate(h[::-1])[::-1]
    D = hs - Th; i = int(np.argmax(D)); j = i + int(np.argmax(h[i:]))
    b = rho[j]; dl = b*1e-4
    slope = (f(b+dl)-f(b-dl))[0]/(2*dl)*b/m
    return D[i], rho[i], b, slope, i, j
cnt = 0
for trial in range(400):
    m = int(rng.integers(1, 5)); lam = np.sort(rng.uniform(-1, 1, m+1)); c = rng.normal(size=m+1)+1j*rng.normal(size=m+1)
    if trial % 2: 
        z = rng.uniform(0.2, 6, size=m); M = np.exp(-1j*np.outer(z, lam)); c = np.linalg.svd(M)[2][-1].conj()
    V, r, b, sl, i, j = study(lam, c, m)
    if V > 0.0 and 5 < i and j < 1490:
        cnt += 1
        if cnt <= 12: print('m', m, 'V-m log4 = %.4f' % V, 'e-a = %.4f' % r, 'e-b = %.4f' % b, 'slope*(e-b)/m = %.4f' % sl, 'a==b' if i == j else '')
print('cases with V > m log 4 and interior maximum:', cnt)

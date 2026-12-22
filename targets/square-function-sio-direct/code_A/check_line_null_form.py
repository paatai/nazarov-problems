# Curated by Paata Ivanisvili
# Sanity check of the null form on the line (s=1, no proof depends on it).
# f(u,v) = (eta(|u|)rho(|v|)+rho(|u|)eta(|v|))/2, int_0^inf eta = 0.  hat G = W * (sum of hat f over the three base points),
# W(a,b) = a^2 b^2/(a^2 b^2 + b^2 (a+b)^2 + (a+b)^2 a^2).
# Checks: (i) int G(u,v) du = 0 for all v; (ii) equal vertex sums on collinear triples; (iii) decay |w|^{-4};
# (iv) for triangles |vertex sum of (g_e + g_o cos(theta)) - vertex sum of f| <= C sin^2(theta) (1+M)^{-4}.
import numpy as np
n = 2048; Lbox = 96.0; h = 2*Lbox/n
u = (np.arange(n) - n//2)*h
def bump(x, a, b):
    y = np.zeros_like(x); i = (x > a) & (x < b)
    s = (2*x[i]-a-b)/(b-a); y[i] = np.exp(-1/(1-s**2)); return y
rho0 = bump(np.abs(u), 0.7, 3.0); rho0 /= rho0[u > 0].sum()*h
e1 = bump(np.abs(u), 0.8, 2.4); e2 = bump(np.abs(u), 1.5, 5.0)
eta0 = e1/(e1[u > 0].sum()) - e2/(e2[u > 0].sum()); eta0 /= np.abs(eta0).max()
f = 0.5*(np.outer(eta0, rho0) + np.outer(rho0, eta0))
fh = np.fft.fft2(np.fft.ifftshift(f)).real
k = np.fft.fftfreq(n, d=1.0/n).astype(int)          # integer frequencies
idx = lambda m: np.mod(m, n)
A, B = np.meshgrid(k, k, indexing='ij'); Cc = -(A+B)
ok = np.abs(Cc) < n//2
Th = fh + np.where(ok, fh[idx(B), idx(Cc)] + fh[idx(Cc), idx(A)], 0)
a2, b2, c2 = A.astype(float)**2, B.astype(float)**2, Cc.astype(float)**2
den = a2*b2 + b2*c2 + c2*a2; W = np.where(den > 0, a2*b2/np.where(den > 0, den, 1), 0)
G = np.fft.fftshift(np.fft.ifft2(W*Th)).real
print('(i)  max_v |int G du| =', np.abs(G.sum(axis=0)*h).max(), ' (max |G| =', np.abs(G).max(), ')')
z = n//2; rng = np.random.default_rng(0); err = 0
for _ in range(20000):
    i, j = rng.integers(-200, 200, 2)
    s1 = G[z+i, z+j] + G[z+j-i, z-i] + G[z-j, z+i-j]
    s2 = f[z+i, z+j] + f[z+j-i, z-i] + f[z-j, z+i-j]
    err = max(err, abs(s1-s2))
print('(ii) max difference of vertex sums on collinear triples =', err)
for R in (5, 10, 20, 40):
    m = int(R/h); ring = [abs(G[z+int(m*np.cos(t)), z+int(m*np.sin(t))]) for t in np.linspace(0, 2*np.pi, 400)]
    print('(iii) R =', R, ' max|G| R^4 =', round(max(ring)*R**4, 3))
from scipy.interpolate import RectBivariateSpline
SG = RectBivariateSpline(u, u, G); 
from scipy.interpolate import CubicSpline
SE, SR = CubicSpline(u, eta0), CubicSpline(u, rho0)
def ge(p, q): return 0.5*(SG.ev(p, q)+SG.ev(p, -q))
def go(p, q): return 0.5*(SG.ev(p, q)-SG.ev(p, -q))
def fe(p, q): return 0.5*(SE(p)*SR(q)+SR(p)*SE(q))
N = 200000
p = 10**rng.uniform(-1.5, 1.4, N); q = 10**rng.uniform(-1.5, 1.4, N); th = np.pi - 10**rng.uniform(-2.5, np.log10(2*np.pi/3), N)
r = np.sqrt(p*p+q*q-2*p*q*np.cos(th)); keep = (r >= p) & (r >= q); p, q, th, r = p[keep], q[keep], th[keep], r[keep]
cy, cz = (p*p+r*r-q*q)/(2*p*r), (q*q+r*r-p*p)/(2*q*r)
E = ge(p, q)+go(p, q)*np.cos(th)-fe(p, q) + ge(p, r)+go(p, r)*cy-fe(p, r) + ge(q, r)+go(q, r)*cz-fe(q, r)
# compare with the value on the collinear triple (p, q, p+q); its exact value is 0, the computed one measures the grid error
r0 = p+q
E0 = ge(p, q)-go(p, q)-fe(p, q) + ge(p, r0)+go(p, r0)-fe(p, r0) + ge(q, r0)+go(q, r0)-fe(q, r0)
ratio = np.abs(E-E0)*(1+r)**4/np.sin(th)**2
for lo, hi in ((0.003, 0.01), (0.01, 0.03), (0.03, 0.1), (0.1, 0.3), (0.3, 1.01)):
    sel = (np.sin(th) >= lo) & (np.sin(th) < hi)
    print('(iv) sin(theta) in [%g,%g):  sup |E-E0| (1+M)^4 / sin^2(theta) = %.1f' % (lo, hi, ratio[sel].max()))
print('     grid error max |E0| = %.1e' % np.abs(E0).max())

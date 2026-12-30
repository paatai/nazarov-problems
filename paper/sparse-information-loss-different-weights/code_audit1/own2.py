# Curated by Paata Ivanisvili
# own check of (C2): (1) W by contour integrals at random points against the recursion (A.1); (2) grid values with bounds for the derivatives
import numpy as np
b = np.load('/tmp/a28/b.npy'); c = np.load('/tmp/a28/c.npy'); NT = len(b)-1
kap = [1, 2, 5, 13, 37]
a = np.zeros((5, NT+1)); a[0] = b+c.sum(1); a[0, 0] = 1
for j in range(4): a[j+1] = -c[:, j]
M = 1024; r = 0.97; rho = r*np.exp(2j*np.pi*np.arange(M)/M)
A = np.array([np.polynomial.polynomial.polyval(1/rho, a[j]) for j in range(5)])
def Wc(y, q):
    return sum(((1-rho**2)*kap[j]*((1-q)*(1-rho*y)+q*kap[j]*(1-rho**2))**(-1.5)*A[j]).mean().real for j in range(5))
def Wr(y, q):
    s = 0*y
    for j in range(5):
        P = 1+q*(kap[j]-1); x1 = (1-q)*y/P; x2 = q*kap[j]/P
        d0, d1, d2 = np.ones_like(y), 0*y, 0*y; t = a[j, 0]*d0        # d_n, d_{n-1}, d_{n-2}
        for n in range(1, NT+1):
            dn = ((n+.5)*x1*d0+(n+1)*x2*d1)/n
            t = t+a[j, n]*(dn-d1); d0, d1, d2 = dn, d0, d1
        s = s+kap[j]*P**-1.5*t
    return s
rng = np.random.default_rng(0)
Y = rng.uniform(-1, 1, 300); Q = np.concatenate([rng.uniform(0, 1, 150), 10**rng.uniform(-6, 0, 150)])
print('largest difference contour - recursion at 300 points: %.1e' % max(abs(Wc(y, q)-w) for y, q, w in zip(Y, Q, Wr(Y, Q))))
ys = np.linspace(-1, 1, 2001); qs = np.concatenate([[0], np.geomspace(1e-7, 1e-3, 200), np.linspace(1e-3, 1, 1500)[1:]])
YY, QQ = np.meshgrid(ys, qs); W = Wr(YY, QQ); k = np.unravel_index(W.argmin(), W.shape)
print('grid %d x %d: min W = %.6f at y = %.4f, q = %.2g' % (len(ys), len(qs), W[k], ys[k[1]], qs[k[0]]))
gy = abs(np.diff(W, axis=1)).max(); gq = abs(np.diff(W, axis=0)).max()
print('largest change between neighbours: in y %.4f, in q %.4f' % (gy, gq))
for lo, hi in ((0, 1e-3), (1e-3, .01), (.01, .1), (.1, 1)):
    m = (qs >= lo) & (qs <= hi); print('q in [%g,%g]: min W = %.5f' % (lo, hi, W[m].min()))

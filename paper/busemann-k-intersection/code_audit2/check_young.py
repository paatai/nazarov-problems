# Curated by Paata Ivanisvili.  Evidence only.
# Route of the audit for Theorem 3.1: for star bodies K_i of volume kappa_n and a_i > 0,
#   I(a) = int int exp(-pi(a_1 |x+y|_{K_1}^2 + a_2 |x|_{K_2}^2 + a_3 |y|_{K_3}^2)) dx dy <= (a_1 a_2 + a_1 a_3 + a_2 a_3)^{-n/2},
# by the sharp Young inequality; equality for a common ellipsoid.  Deterministic quadrature for n = 2.
import numpy as np, math
from scipy.signal import fftconvolve
def setgrid(M):
    global h, g, X, Y
    h = 6.76/M; g = -3.38+h*(np.arange(M)+.5); X, Y = np.meshgrid(g, g, indexing='ij')
def gauge(rho):
    th = lambda x, y: np.arctan2(y, x); t = (np.arange(20000)+.5)*2*np.pi/20000
    s = math.sqrt(math.pi/(0.5*np.mean(rho(t)**2)*2*np.pi))                # normalize the area to pi
    return lambda x, y: np.hypot(x, y)/(s*rho(th(x, y)))
bodies = {'disc': gauge(lambda t: 1+0*t), 'ellipse': gauge(lambda t: 1/np.sqrt(np.cos(t-.3)**2+3*np.sin(t-.3)**2)),
          'square': gauge(lambda t: 1/np.maximum(abs(np.cos(t)), abs(np.sin(t)))), 'star': gauge(lambda t: 1+.35*np.cos(4*t)),
          'hexagonal star': gauge(lambda t: 1+.3*np.cos(6*t))}
def I(a, K1, K2, K3):
    A = np.exp(-math.pi*a[1]*K2(X, Y)**2); B = np.exp(-math.pi*a[2]*K3(X, Y)**2); C = fftconvolve(A, B)
    m = 2*len(g)-1; z = 2*g[0]+h*np.arange(m); U, V = np.meshgrid(z, z, indexing='ij'); U = U+1e-12
    return np.sum(C*np.exp(-math.pi*a[0]*K1(U, V)**2))*h**4
for M in (104, 416, 1248):                                                   # the gauges have kinks: error O(h^2)
    setgrid(M); print("grid %d x %d" % (M, M))
    for a in ((1, 1, 1), (.7, 1.6, 1), (3, .8, 1.2), (6, .7, .7)):
        b = 1/(a[0]*a[1]+a[0]*a[2]+a[1]*a[2]); r = {k: I(a, K, K, K)/b for k, K in bodies.items()}
        r['square, disc, star'] = I(a, bodies['square'], bodies['disc'], bodies['star'])/b
        r['ellipse, disc, disc'] = I(a, bodies['ellipse'], bodies['disc'], bodies['disc'])/b
        print("  ", a, {k: round(float(v), 5) for k, v in r.items()})

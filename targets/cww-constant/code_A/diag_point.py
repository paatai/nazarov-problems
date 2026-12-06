"""diagnostic (non-rigorous): D(y,tau) = W(m) - (W(a)+W(b))/2 near a failing point, and the nodes nearby.
usage: python3 diag_point.py cert.npz p y tau"""
import numpy as np, sys
from flint import arb
import upper_verify as UV

cert, p, y, tau = sys.argv[1], int(sys.argv[2]), float(sys.argv[3]), float(sys.argv[4])
X, V = UV.prepare_W(cert)
W = UV.Wfun(X, V, 14, p)

def Wm(z):
    return float(W.Wlow(z).mid())

def D(y, t, eps):
    m = y / np.sqrt(1 + eps * t * t)
    a = (y - t) / np.sqrt(1 - t * t); b = (y + t) / np.sqrt(1 - t * t)
    return Wm(m) - 0.5 * (Wm(a) + Wm(b)), m, a, b

eps = float(W.eps.mid())
d, m, a, b = D(y, tau, eps)
print('eps', eps, 'D', d, 'm a b', m, a, b)
for z in (m, a, b):
    k = int(np.searchsorted(X, z)) - 1
    print('  z=%.9f  nodes around: %s' % (z, X[max(k - 2, 0):k + 3]))
best = (1e9, None)
for yy in np.linspace(y - 2e-5, y + 2e-5, 81):
    for tt in np.linspace(tau - 2e-4, tau + 2e-4, 81):
        dd = D(yy, tt, eps)[0]
        if dd < best[0]:
            best = (dd, (yy, tt))
print('min D on local grid (dilated):', best)
best0 = (1e9, None)
for yy in np.linspace(y - 2e-5, y + 2e-5, 81):
    for tt in np.linspace(tau - 2e-4, tau + 2e-4, 81):
        dd = D(yy, tt, 0.0)[0]
        if dd < best0[0]:
            best0 = (dd, (yy, tt))
print('min D on local grid (undilated, W itself):', best0)

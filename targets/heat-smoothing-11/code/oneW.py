# Curated by Paata Ivanisvili
# two levels {1,r}, p = 4: field from ONE functional W = a f + m e^{i th} phi, phi = (N-1)f:  g = f^3 - 2|W|^2 Re(e^{i pi/3} conj(w) W);  c = min_t Q(1,t)
import numpy as np
from scipy.optimize import minimize
C60 = np.pi/3
def polyQ(a, m, th, r):
    A = np.array([a*a, 2*a*m*np.cos(th), m*m]); B = np.array([.5*a*a, a*(.5*a+m*(np.cos(C60+th)+r*np.cos(C60-th))), .5*r*m*m+a*m*np.cos(C60+th)]); return np.array([1, 1, 0, 0, 0.])-2*np.convolve(A, B)
def minQ(q):
    if q[4] <= 0: return -1e3+1e3*q[4]
    rt = np.roots(np.polyder(q[::-1])); rt = rt[abs(rt.imag) < 1e-9].real; return min(np.polyval(q[::-1], rt))
def best(r, x0=None):
    b = None
    for s in range(12):
        x = np.array([.8, .66, 1.386]) if (s == 0 and x0 is None) else (x0 if s == 0 else np.random.default_rng(s).uniform([.3, .05, .5], [1, 1.2, 2.2]))
        o = minimize(lambda v: -minQ(polyQ(*v, r)), x, method='Nelder-Mead', options=dict(xatol=1e-11, fatol=1e-13, maxiter=6000)); o = minimize(lambda v: -minQ(polyQ(*v, r)), o.x, method='Nelder-Mead', options=dict(xatol=1e-12, fatol=1e-14, maxiter=6000))
        if b is None or o.fun < b.fun: b = o
    return -b.fun, b.x
if __name__ == '__main__':
    x = None
    for r in (1.0, 1.05, 1.2, 1.5, 2, 3, 5, 10, 30, 100, 1000):
        c, x = best(r, x); print('r = %-6g c = %.6f   a = %.5f  m = %.5f  m*r = %.5f theta = %.3f deg   a^4 = %.5f' % (r, c, x[0], x[1], x[1]*r, np.degrees(x[2]), x[0]**4))

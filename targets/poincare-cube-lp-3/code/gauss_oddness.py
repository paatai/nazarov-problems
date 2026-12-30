# Curated by Paata Ivanisvili
# Are the minimizers of (41) and (42) in Gauss space odd?  Same discretization for all starts (N cells on [-L,L]);
# phi' = exp(w), the scale is fixed by w at the middle node, c is free for (41). Floating point; evidence only.
import sys, numpy as np
from scipy.optimize import minimize
from gauss_direct import setup, parts
def run(p, mode, w0, c0, S, it):
    h = S['h']; N = len(h); j0 = N//2
    def unpack(z):
        w = np.insert(z[:-1], j0, w0[j0]); return w, z[-1]
    def f(z):
        w, c = unpack(z); s = np.exp(w)
        v = c + np.concatenate([[0.0], np.cumsum(s*h)]) - 0.5*np.sum(s*h)
        A, dA, B, dB = parts(v, S, p, mode); dv = (dA*B - A*dB)/B**2
        tail = np.cumsum(dv[::-1])[::-1]; g_s = (tail[1:] - 0.5*np.sum(dv))*h*s
        return A/B, np.concatenate([np.delete(g_s, j0), [np.sum(dv)]])
    z0 = np.concatenate([np.delete(w0, j0), [c0]])
    r = minimize(f, z0, jac=True, method='L-BFGS-B', options=dict(maxiter=it, maxcor=50, gtol=1e-13, ftol=1e-16))
    w, c = unpack(r.x); s = np.exp(w)
    return r.fun, np.max(np.abs(s - s[::-1]))/np.max(s), r.nit
if __name__ == '__main__':
    p = float(sys.argv[1]) if len(sys.argv) > 1 else 1.115
    S = setup(L=6.0, N=400, K=5); x = S['x']; xm = (x[1:]+x[:-1])/2
    starts = [('odd', np.log(np.cosh(6*xm)**-2+1e-6), 0.0), ('odd+bump', np.log(np.cosh(6*xm)**-2+0.05*np.exp(-4*(xm-1)**2)+1e-6), 0.0),
              ('shift 0.3', np.log(np.cosh(6*(xm-0.3))**-2+1e-6), 0.05), ('shift -0.5', np.log(np.cosh(5*(xm+0.5))**-2+1e-6), -0.1),
              ('wide', np.log(np.cosh(2*xm)**-2+1e-6), 0.2)]
    for mode in (41, 42):
        for name, w0, c0 in starts:
            val, asym, nit = run(p, mode, w0, c0, S, 20000)
            print('p=%.4f (%d) start %-10s: ratio %.8f  asymmetry %.2e  iterations %d' % (p, mode, name, val, asym, nit), flush=True)

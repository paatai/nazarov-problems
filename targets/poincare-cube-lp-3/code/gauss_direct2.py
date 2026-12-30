# Curated by Paata Ivanisvili
# As gauss_direct.py, but phi is parametrized by phi' = exp(w) > 0 on the cells (monotone, no singular gradients), and
# phi = c + cumulative integral; c is a free variable for (41). Floating point; evidence only.
import sys, numpy as np
from scipy.optimize import minimize
from gauss_direct import setup, parts
def run(p, mode, w0, c0, S):
    h = S['h']
    def f(z):
        w, c = z[:-1], z[-1]
        s = np.exp(w); v = c + np.concatenate([[0.0], np.cumsum(s*h)]) - 0.5*np.sum(s*h)
        A, dA, B, dB = parts(v, S, p, mode)
        dv = (dA*B - A*dB)/B**2
        # v_i = c + sum_{j<i} s_j h_j - (1/2) sum_j s_j h_j
        tailsum = np.cumsum(dv[::-1])[::-1]          # sum_{i>=k} dv_i
        g_s = (tailsum[1:] - 0.5*np.sum(dv))*h
        return A/B, np.concatenate([g_s*s, [np.sum(dv)]])
    r = minimize(f, np.concatenate([w0, [c0]]), jac=True, method='L-BFGS-B', options=dict(maxiter=3000, gtol=1e-11, ftol=1e-15))
    w, c = r.x[:-1], r.x[-1]; s = np.exp(w)
    return r.fun, s, c, r.nit
if __name__ == '__main__':
    S = setup(); x = S['x']; xm = (x[1:]+x[:-1])/2
    for p in [float(a) for a in sys.argv[1:]] or [1.1]:
        for mode in (41, 42):
            for name, w0, c0 in [('odd start', np.log(np.cosh(3*xm)**-2*3+1e-3), 0.0),
                                 ('shifted start', np.log(np.cosh(3*(xm-0.8))**-2*3+1e-3), 0.4),
                                 ('two bumps', np.log(np.exp(-8*(xm+1)**2)+0.5*np.exp(-8*(xm-1.2)**2)+1e-3), -0.2)]:
                val, s, c, nit = run(p, mode, w0, c0, S)
                asym = np.max(np.abs(s - s[::-1]))/np.max(s)
                print('p=%.4f (%d) %-13s: ratio %.7f  iterations %d  asymmetry of phi\' %.2e' % (p, mode, name, val, nit, asym), flush=True)

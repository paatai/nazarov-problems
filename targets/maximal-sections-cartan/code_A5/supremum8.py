# Curated by Paata Ivanisvili
# R^26 (m = 8), numerical, not used in the proof: the inequalities of constructor_A5.md for bodies far from the ball, and the supremum of
# R = [-l_8(N)] / (P_K - A_K)(q) over all F_4-invariant convex bodies (constant P_K and M_K need R = 1).
# The arc is described by its radius of curvature r0(theta) >= 0, piecewise constant on 40 pieces of [0, pi/3].
import numpy as np
from scipy.optimize import minimize
src = open('check_r26.py').read(); exec(src[src.index('Sden ='):src.index('yb =')]); exec(src[src.index('def psi('):src.index('def test(')].replace('leggauss', 'np.polynomial.legendre.leggauss'))
g, w = np.polynomial.legendre.leggauss(6); L = [1118104/2066715, -27952/229635, 3008/229635, -128/229635]
def geometry(r0):
    N = len(r0); th = np.linspace(0, np.pi/3, N+1); d = th[1]-th[0]
    seg = r0*(np.exp(1j*th[1:])-np.exp(1j*th[:-1])); cum = np.concatenate([[0], np.cumsum(seg)])
    rho0 = (cum[-1]*np.exp(-1j*np.pi/3)).imag/np.sin(np.pi/3); t = th[:-1, None]+d*(g+1)/2
    x = rho0+cum[:-1, None]+r0[:, None]*(np.exp(1j*t)-np.exp(1j*th[:-1, None])); y = t-np.pi/6; p = x*np.exp(-1j*np.pi/6)
    return p.real.ravel(), p.imag.ravel(), y.ravel(), ((w*d/2)*r0[:, None]).ravel()
def values(r0):
    xi, eta, y, W = geometry(r0); de = np.cos(y)*W; z = xi*xi-3*eta*eta; v = eta/xi; wn = np.tan(y); Lam = eta-xi*wn; r = eta**2/z; I = lambda f: (f*de).sum()
    S, t0, t1, N = Nk(psi(z, eta, I)); Q = sum(a*b for a, b in zip(L, N)); PA = .5*I(xi**6*z**8*Lam**2*B(v, wn)); E = I(xi**6*z**8*Lam**2/(1+r))
    M = [I(z**(11-j)*eta**(2*j)) for j in range(4)]
    return Q/PA, PA/(14*E), Q/E, abs(t0)*np.sqrt(S/E), abs(t1)*np.sqrt(S/E), M[1]/M[0], M[2]/M[1], M[3]/M[2], t0**2/z.max()
if __name__ == '__main__':
    th = (np.arange(40)+.5)/40*np.pi/3; rng = np.random.default_rng(1)
    starts = [('1+0.002F', 1+.016*np.cos(3*th)), ('F, large', 1+.95*np.cos(3*th)), ('step', np.where(th < np.pi/6, .05, 1.95)), ('near a vertex', np.where(th < np.pi/6, .001, 1.)),
              ('reversed', np.where(th < np.pi/6, 1., .001)), ('random', rng.uniform(.1, 2, 40)), ('random', rng.exponential(1, 40)), ('random', rng.exponential(1, 40)**3), ('middle', np.where(abs(th-np.pi/6) < .1, 5., .01))]
    print('columns: R | (P-A)(q)/(14 E) >= 1 | -l_8(N)/E <= 13 | |tau0| (S/E)^(1/2) <= 2.61 | |tau1| (S/E)^(1/2) <= 14.63 | M1/M0 <= 0.0736 | M2/M1 <= 0.1333 | M3/M2 <= 0.2063 | tau0^2/z_m <= 0.025 | max of R by ascent')
    for name, f in starts:
        s = minimize(lambda p: -values(p*p+1e-9)[0], np.sqrt(f), method='L-BFGS-B', options=dict(maxiter=250, maxfun=15000))
        print('%-14s' % name, ' | '.join('%.4f' % q for q in values(f)), '| %.4f' % -s.fun, flush=True)

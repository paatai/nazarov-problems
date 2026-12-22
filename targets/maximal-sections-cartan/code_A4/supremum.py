# Curated by Paata Ivanisvili
# Remark 1 of constructor_A4.md (numerical, not used in the proof): the supremum over all Sp(3)-invariant convex bodies of
# R = [right side of (5.1)] / (P_K - A_K)(q).  Constant P_K and M_K need R = 1.
# The arc is described by its radius of curvature r0(theta) >= 0 as a function of the angle theta in [0, pi/3] of the normal
# (piecewise constant, 40 pieces); it starts and ends on the walls of the chamber.
import numpy as np
from scipy.optimize import minimize

g, w = np.polynomial.legendre.leggauss(4)

def geometry(r0):
    N = len(r0); th = np.linspace(0, np.pi/3, N+1); d = th[1]-th[0]
    seg = r0*(np.exp(1j*th[1:])-np.exp(1j*th[:-1])); cum = np.concatenate([[0], np.cumsum(seg)])
    rho0 = (cum[-1]*np.exp(-1j*np.pi/3)).imag/np.sin(np.pi/3)
    t = th[:-1, None]+d*(g+1)/2
    x = rho0+cum[:-1, None]+r0[:, None]*(np.exp(1j*t)-np.exp(1j*th[:-1, None]))
    y = t-np.pi/6; p = x*np.exp(-1j*np.pi/6)
    return p.real.ravel(), p.imag.ravel(), y.ravel(), ((w*d/2)*r0[:, None]).ravel()

def ratio(r0):
    xi, eta, y, W = geometry(r0)
    deta = np.cos(y)*W; z = xi*xi-3*eta*eta; v = eta/xi; wn = np.tan(y); Lam = -xi*wn+eta
    I = lambda f: (f*deta).sum()
    S, J = I(z**5), I(eta*z**5); tau = -J/S
    rhs = 112/729*tau**2*S-10/243*I(z**4*((tau+2*eta)**4-16*eta**4))
    pa = I(xi**2*z**4*Lam**2*(66-9*(wn*wn+2*wn*v+3*v*v)))/1920
    bound = 10/(729*S)*I(z**5*Lam)*I(z**4*(xi**2+3*eta**2)*Lam)
    return rhs/pa, bound/pa, pa/(I(xi**2*z**4*Lam**2)/40), 10*np.sqrt(13/5)/729*I(xi**2*z**4*Lam**2)/pa

th = (np.arange(40)+.5)/40*np.pi/3; rng = np.random.default_rng(1)
starts = [('1+0.02F', 1+.16*np.cos(3*th)), ('F, large', 1+.95*np.cos(3*th)), ('step', np.where(th < np.pi/6, .05, 1.95)),
          ('near a vertex', np.where(th < np.pi/6, .001, 1.)), ('random', rng.uniform(.1, 2, 40)), ('random', rng.exponential(1, 40))]
print('columns: R; bound (6.2)/(P-A)(q); (P-A)(q)/lower bound of Lemma 25 (>= 1); final bound of Section 6/(P-A)(q) (<= 0.885); max of R by ascent from this body')
for name, f in starts:
    a = ratio(f)
    s = minimize(lambda p: -ratio(p*p+1e-9)[0], np.sqrt(f), method='L-BFGS-B', options=dict(maxiter=400, maxfun=40000))
    print('%-14s %.4f  %.4f  %.4f  %.4f  -> %.4f' % ((name,)+a+(-s.fun,)))

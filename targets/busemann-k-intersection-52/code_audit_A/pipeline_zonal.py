# Curated by Paata Ivanisvili
"""Hostile test of the chain (2), (3), (5), (6), Lemma A(b) in dimension n = 3, 5, 7 for complex zonal F(omega) = f(<omega, e>) without symmetry.
g = f^ on the ray through theta: omega = z theta + sqrt(1-z^2) eta, <omega, e> = z cos(al) + sqrt(1-z^2) sin(al) t, dsigma = |S^(n-3)| (1-z^2)^((n-3)/2) dz (1-t^2)^((n-4)/2) dt;
the radial integral is in closed form (Faddeeva function). First line of each block: calibration of the quadratures with a = G (exact value 1)."""
import sys, numpy as np
from scipy.special import wofz, gamma, gammaln, roots_jacobi, eval_gegenbauer

def radial(m, a, b):            # int_0^oo r^m exp(-a r^2 - i b r) dr
    I = [.5*np.sqrt(np.pi/a)*wofz(-b/2/np.sqrt(a))]; I.append((1-1j*b*I[0])/2/a)
    for j in range(2, m+1): I.append(((j-1)*I[j-2]-1j*b*I[j-1])/2/a)
    return I[m]

sph = lambda d: 2*np.pi**(d/2)/gamma(d/2)      # |S^(d-1)|
v = np.linspace(-8, 3.0, 420); r = np.exp(v); dv = v[1]-v[0]
y, wy = np.polynomial.legendre.leggauss(40); y = (y+1)/2; wy = wy/2

def Jfun(g, n, k):
    kap = (n-k)/2; c = np.pi**kap/gamma(kap); Xx = 1+(y/(1-y))**2; wX = 2*y/(1-y)**3*wy; w = (Xx**(kap-1)-Xx**(k/2-1))/(Xx+1)
    out = np.zeros(len(g))
    from scipy.interpolate import CubicSpline
    for i in range(len(g)):
        cs = CubicSpline(v, g[i])
        for s, ws in zip(y**4, 4*y**3*wy):
            z = v+.5*np.log(s); sh = np.where(z > v[0], cs(np.maximum(z, v[0])), g[i, 0]); out[i] += c*ws*s**(kap-1)*((g[i]*np.conj(sh)).real*r**n).sum()*dv
        out[i] += c*sum(wx*ww*(np.abs(g[i])**(x+1)*r**n).sum()*dv for x, wx, ww in zip(Xx, wX, w))
    return out

def run(n, k, f, nd=24, nz=44, nt=40, L=60):
    p, q = n/(n-k), n/k; om = sph(n); kap = (n-k)/2; m0 = .5*np.pi**(-kap)*gamma(kap); AG = .5*np.pi**(-k/2)*gamma(k/2); JG = k/n*AG
    G = np.exp(-np.pi*r**2)[None, :]+0j; print('n=%d k=%g calibration: J[G]/exact %.6f' % (n, k, Jfun(G, n, k)[0]/JG))
    X, W = roots_jacobi(200, (n-3)/2, (n-3)/2); W = W*sph(n-1); s0 = (om/(np.abs(f(X))**p@W))**(1/p); F = lambda x: s0*f(x)
    # transform on the sphere by Funk-Hecke: f = sum c_l C_l^lam
    lam = (n-2)/2; Xd, Wd = roots_jacobi(nd, (n-3)/2, (n-3)/2); Wd = Wd*sph(n-1); Fh = 0
    for l in range(L):
        C = eval_gegenbauer(l, lam, X); cf = (C*W)@F(X)/((C*C)@W); Fh = Fh+cf*(-1j)**(l % 4)*np.exp((n/2-k)*np.log(np.pi)+gammaln((k+l)/2)-gammaln((n-k+l)/2))*eval_gegenbauer(l, lam, Xd)
    yy, wyy = np.polynomial.legendre.leggauss(nz); yy = (yy+1)/2; z = yy**3; wz = 3*yy**2*wyy/2; z = np.r_[-z[::-1], z]; wz = np.r_[wz[::-1], wz]*(1-z**2)**((n-3)/2)
    t, wt = (roots_jacobi(nt, (n-4)/2, (n-4)/2)); wt = wt*sph(n-2); g = np.empty((nd, len(r)), complex)
    for i, x in enumerate(Xd):
        val = F(z[:, None]*x+np.sqrt((1-z**2)*(1-x*x))[:, None]*t[None, :]); N2 = np.abs(val)**(-2/(n-k)); u = val/np.abs(val); ww = u*wz[:, None]*wt[None, :]
        for j, rr in enumerate(r): g[i, j] = (radial(n-1, np.pi*N2, 2*np.pi*rr*z[:, None])*ww).sum()
    A = (g*r**k).sum(1)*dv+g[:, 0]*r[0]**k/k-.5*dv*g[:, 0]*r[0]**k
    err2 = np.abs(A/m0-Fh).max()/np.abs(Fh).max()
    Q2 = [((np.abs(g)**Q*r**n).sum(1)*dv)@Wd*Q**(n/2) for Q in (2, 2.5, 3, 4, 6)]; pl = []
    for s in (.8, .4, .1):
        sh = np.array([np.interp(v+.5*np.log(s), v, h.real)+1j*np.interp(v+.5*np.log(s), v, h.imag) for h in g]); pl.append((((g*np.conj(sh)*r**n).sum(1)*dv)@Wd)*(1+s)**(n/2))
    J = Jfun(g, n, k); ratio3 = J/(JG*(np.abs(A)/AG)**q)
    print('   error of (2) %.1e | Q^(n/2) int|g|^Q, Q=2,2.5,3,4,6: %s | (1+s)^(n/2) int g conj g(sqrt s .), s=.8,.4,.1: %s' % (err2, ' '.join('%.5f' % x for x in Q2), ' '.join('%.5f%+.0ei' % (x.real, x.imag) for x in pl)))
    print('   min over the rays of J[a]/(J[G](|A[a]|/A[G])^q) = %.5f (>= 1); int_S J[a_theta] / (omega J[G]) = %.5f (<= 1); int_S|F^|^q / its bound = %.5f' % (ratio3.min(), J@Wd/om/JG, (np.abs(A)**q@Wd)/om/AG**q), flush=True)

f1 = lambda x: np.exp(.9*x-.7*x**2+1j*(1.1*x+.8*x**2))
f2 = lambda x: (1+1.2*np.exp(-5*(x-.2)**2)-.4*x)*(1+.6j*np.sin(2*x))
for n, k in ((3, 1), (5, 2), (7, 3), (3, 1.3), (5, .8)):
    ell = lambda x: (1+1.5*x*x)**(-(n-k)/2)+0j
    for f in (ell, f1, f2): run(n, k, f)

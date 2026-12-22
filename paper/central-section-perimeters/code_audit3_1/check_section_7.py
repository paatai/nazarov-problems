# Curated by Paata Ivanisvili
# Section 7 of main_v2.tex (evidence only).
# (a) multipliers lambda_j of Lemma 7.9 with zonal harmonics (the text uses (omega_1+i omega_2)^j);
# (b) multiplier of the cosine transform and (7.7), (7.8) for n=3, zonal functions with general axes;
# (c) identity (7.12) for n=3 with functions that are not zonal (left side: sum with the true perimeters).
from mpmath import mp, mpf, pi, gamma, quad, log, gegenbauer, inf
import numpy as np
mp.dps = 25
def Pn(n, j, t):   # Legendre polynomial of dimension n, normalized by P(1)=1
    a = mpf(n-2)/2
    return gegenbauer(j, a, t)/gegenbauer(j, a, 1)
for n in (3, 4, 5, 6, 7, 10):
    out = []
    for j in (2, 4, 6, 10):
        area = 2*pi**(mpf(n-1)/2)/gamma(mpf(n-1)/2)     # |S^{n-2}|
        num = -2*area*quad(lambda t: log(t)*Pn(n, j, t)*(1-t*t)**(mpf(n-3)/2), [0, mpf('0.01'), mpf('0.1'), mpf('0.5'), 1])
        ex = (-1)**(j//2)*pi**(mpf(n)/2)*gamma(mpf(j)/2)/gamma(mpf(n+j)/2)
        out.append(mp.nstr(abs(num/ex-1), 3))
    print('n =', n, ' relative error of lambda_j, j=2,4,6,10:', *out)
# ---- n = 3
from numpy.polynomial.legendre import leggauss, Legendre
rng = np.random.default_rng(11)
def unit(v): return v/np.linalg.norm(v)
T, W = leggauss(48); nph = 96; ph = 2*np.pi*(np.arange(nph)+.5)/nph
X = np.array([[np.sqrt(1-t*t)*np.cos(p), np.sqrt(1-t*t)*np.sin(p), t] for t in T for p in ph]); w = np.repeat(W, nph)*2*np.pi/nph
terms = [(2, .5, unit(rng.normal(size=3))), (4, -.4, unit(rng.normal(size=3))), (6, .3, unit(rng.normal(size=3))), (8, .2, unit(rng.normal(size=3)))]
mu = lambda j: 2*np.pi*Legendre.basis(j)(0.)/(-(j-1)*(j+2))
def zonal(coef, X):
    """value, tangential gradient (vectors of R^3), and data for the Hessian of sum c P_j(<x,e>)"""
    v = np.zeros(len(X)); g = np.zeros_like(X); H = np.zeros((len(X), 3, 3))
    for j, c, e in coef:
        P = Legendre.basis(j); s = X@e; et = e-s[:, None]*X
        v += c*P(s); g += (c*P.deriv(1)(s))[:, None]*et
        Id = np.eye(3)-X[:, :, None]*X[:, None, :]
        H += (c*P.deriv(2)(s))[:, None, None]*et[:, :, None]*et[:, None, :]-(c*P.deriv(1)(s)*s)[:, None, None]*Id
    return v, g, H
g_ = lambda X: zonal(terms, X)[0]
zt = [(j, c*mu(j), e) for j, c, e in terms]
def circ(u, m=256):
    a = np.array([1., 0, 0]) if abs(u[0]) < .8 else np.array([0, 1., 0]); e1 = unit(np.cross(u, a)); e2 = np.cross(u, e1)
    t = 2*np.pi*np.arange(m)/m
    return np.cos(t)[:, None]*e1+np.sin(t)[:, None]*e2, -np.sin(t)[:, None]*e1+np.cos(t)[:, None]*e2, 2*np.pi/m
x0 = unit(rng.normal(size=3)); Y, _, d = circ(x0)
v, gr, H = zonal(zt, x0[None]); M = (Y.T*g_(Y))@Y*d
print('(7.7): |int g u(x)u - (Hess zeta + zeta id)| =', np.abs(M-(H[0]+v[0]*(np.eye(3)-np.outer(x0, x0)))).max(),
      ' (7.8):', abs(np.trace(H[0])+2*v[0]-g_(Y).sum()*d))
s = X@x0; print('direct check of zeta = C g at a point (kink, so only a few digits):', .5*np.sum(w*np.abs(s)*g_(X)), v[0])
A4 = rng.normal(size=(5, 3)); c4 = rng.normal(size=5)*.05
zz = [(2, .12, unit(rng.normal(size=3))), (4, .05, unit(rng.normal(size=3))), (6, -.02, unit(rng.normal(size=3)))]
per = np.empty(len(X))
for i, u in enumerate(X):
    Y, tau, d = circ(u, 192); a, b, _ = zonal(zz, Y); per[i] = np.sum(np.exp(a)*np.sqrt(1+(b*tau).sum(1)**2))*d
lhs = np.sum(w*per*g_(X))
a, b, _ = zonal(zz, X); ze, gz, Hz = zonal(zt, X); n2 = (b*b).sum(1); lap = np.trace(Hz, axis1=1, axis2=2)
t1 = np.sum(w*np.exp(a)*(lap+2*ze)); t2 = .5*np.sum(w*np.exp(a)*(n2*lap-np.einsum('ij,ijk,ik->i', b, Hz, b)+ze*n2))
beta = lambda t: np.sqrt(1+t)-1-t/2
Q = 0.
for i, x in enumerate(X):
    Y, _, d = circ(x, 192); Q += w[i]*np.exp(a[i])*np.sum(g_(Y)*beta(n2[i]-(Y@b[i])**2))*d
print('(7.12), n=3, max|grad z| = %.3f: left %.14f right %.14f (parts %.6f %.6f %.6f)' % (np.sqrt(n2.max()), lhs, t1+t2+Q, t1, t2, Q))

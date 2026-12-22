# Curated by Paata Ivanisvili
# Section 8 of main_v2.tex (evidence only).
# (c) expansion (8.4) on random great circles, rho_1 smooth, f only Lipschitz;
# (d) (Delta+2)H = |grad f|^2 - det Hess f for smooth f (remark after Lemma 8.5), tested against harmonics of degree 2..8.
import numpy as np
from numpy.polynomial.legendre import leggauss, Legendre
rng = np.random.default_rng(8); unit = lambda v: v/np.linalg.norm(v)
def zonal(coef, X):
    v = np.zeros(len(X)); g = np.zeros_like(X); H = np.zeros((len(X), 3, 3)); Id = np.eye(3)-X[:, :, None]*X[:, None, :]
    for j, c, e in coef:
        P = Legendre.basis(j); s = X@e; et = e-s[:, None]*X
        v += c*P(s); g += (c*P.deriv(1)(s))[:, None]*et
        H += (c*P.deriv(2)(s))[:, None, None]*et[:, :, None]*et[:, None, :]-(c*P.deriv(1)(s)*s)[:, None, None]*Id
    return v, g, H
def circ(u, m):
    a = np.eye(3)[np.argmin(np.abs(u))]; e1 = unit(np.cross(u, a)); e2 = np.cross(u, e1); t = 2*np.pi*(np.arange(m)+.5)/m
    c, s = np.cos(t)[:, None], np.sin(t)[:, None]; return c*e1+s*e2, -s*e1+c*e2, 2*np.pi/m
r1 = [(2, .06, unit(rng.normal(size=3))), (4, -.02, unit(rng.normal(size=3))), (6, .005, unit(rng.normal(size=3)))]
A = np.array([unit(rng.normal(size=3))*c for c in (1., .9, 1.1, .8, .95)])
gs, ws = leggauss(20); gs = (gs+1)/2; ws = ws/2
worst = 0
for _ in range(20):
    u = unit(rng.normal(size=3)); X, tau, d = circ(u, 400000)
    v, g, H = zonal(r1, X); r = 1+v; rp = (g*tau).sum(1); rpp = np.einsum('ij,ijk,ik->i', tau, H, tau)
    S = X@A.T; i = np.abs(S).argmax(1); f = .1*np.abs(S).max(1); fp = .1*np.sign(S[np.arange(len(X)), i])*(tau*A[i]).sum(1)
    E = np.sum(np.hypot(r+f, rp+fp)-np.hypot(r, rp))*d
    a = r*(r*r+2*rp**2-r*rpp)/(r*r+rp*rp)**1.5-1
    Q = 0
    for s, w in zip(gs, ws):
        x, q = r+s*f, rp+s*fp; l3 = np.hypot(x, q)**3
        Q = Q+w*(1-s)*(q*q/l3*f*f-2*x*q/l3*f*fp+(x*x/l3-1)*fp*fp)
    worst = max(worst, abs(E-np.sum(f+a*f+.5*fp**2+Q)*d)/abs(E))
print('(8.4): largest relative error on 20 great circles: %.1e' % worst)
T, W = leggauss(40); nph = 80; ph = 2*np.pi*(np.arange(nph)+.5)/nph
X = np.array([[np.sqrt(1-t*t)*np.cos(p), np.sqrt(1-t*t)*np.sin(p), t] for t in T for p in ph]); w = np.repeat(W, nph)*2*np.pi/nph
f = [(2, .7, unit(rng.normal(size=3))), (4, -.4, unit(rng.normal(size=3))), (6, .2, unit(rng.normal(size=3)))]
v, g, H = zonal(f, X); n2 = (g*g).sum(1); tr = np.trace(H, axis1=1, axis2=2); det = .5*(tr**2-(H*H).sum((1, 2)))
RH = np.empty(len(X))
for i, u in enumerate(X):
    Y, tau, d = circ(u, 128); RH[i] = .5*np.sum((zonal(f, Y)[1]*tau).sum(1)**2)*d
for l in (2, 4, 6, 8):
    e = unit(rng.normal(size=3)); p = Legendre.basis(l)(X@e)
    print('(d) degree %d: int H (Delta+2)phi = %.12f, int (|grad f|^2 - det Hess f) phi = %.12f' % (l, (2-l*(l+1))/(2*np.pi*Legendre.basis(l)(0.))*np.sum(w*RH*p), np.sum(w*(n2-det)*p)))

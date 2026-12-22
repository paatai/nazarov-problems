# Curated by Paata Ivanisvili
"""constructor_A4.md, 3.3 and 3.6, d=3, s=1.4, W'(r)=r^{-s-0.9}/(1+r^{0.6}) (kappa_1=0.9, kappa_2=1.5), theta=1.05, A=d-s-theta=0.55.
(1) The sums of S and of S^0 over the three base points agree (random points, d=4).
(2) G_0(c)>0 on (0,1), and the local exponents of phi, computed from phi(b)=int W'(rho)rho^{d-1-theta}L(b/rho)drho/rho, against Lemma 3.1.
(3) T_1(a,b), computed by Monte Carlo integration of the sum over the base points over y',z' in R^2, against S_1(a,b)+S_1(-a,b-a)+S_1(-b,a-b)."""
import numpy as np
from numpy.polynomial.legendre import leggauss
s, A = 1.4, 0.55; th = 3-s-A; rng = np.random.default_rng(1)
Wp = lambda r: r**(-s-0.9)/(1+r**0.6)
Ks = lambda z: z*np.linalg.norm(z)**(-s-1)
KW = lambda z: Wp(np.linalg.norm(z))*z/np.linalg.norm(z)
S = lambda y, z: 0.5*(Ks(y)@KW(y-z)+Ks(z)@KW(z-y)); S0 = lambda y, z: 0.5*(Ks(y)@KW(z)+KW(y)@Ks(z))
err = 0
for _ in range(200):
    y, z = rng.normal(size=4), rng.normal(size=4); a, b = (sum((f(y, z), f(-y, z-y), f(-z, y-z))) for f in (S, S0)); err = max(err, abs(a-b)/(abs(a)+1))
print('(1) largest difference of the two sums over the base points: %.1e' % err)
x, w = leggauss(400)
def G0(c):       # int_{w1>0} w1^{-A}(w.v)|w^v|^{-th}dw, v.e=c, as half of the integral of the even extension; polar coordinates around v
    q = np.sqrt(1-c*c); a = ((x+1)/2)**2*np.pi/2; wa = w/2*(x+1)*np.pi/2; f = 0; u = (x+1)/2
    for aa, ww in zip(a, wa):
        k = np.tan(aa)*q/c                      # w1 = c cos(a)(1+k cos p)
        if k <= 1: I = np.sum(w*np.pi/2*np.abs(1+k*np.cos(np.pi*u))**(-A))
        else:
            p0 = np.arccos(-1/k); d1 = p0*u**4; d2 = (np.pi-p0)*u**4; g = lambda sg, h: np.abs(2*k*np.sin(p0+sg*h/2)*np.sin(h/2))
            I = np.sum(w/2*4*u**3*p0*g(-1, d1)**(-A))-np.sum(w/2*4*u**3*(np.pi-p0)*g(1, d2)**(-A))
        f += ww*np.sin(aa)**(1-th)*np.cos(aa)*2*I*(c*np.cos(aa))**(-A)
    return f
cs = (x+1)/2; L = 2*np.pi*np.array([G0(c) for c in cs])
phi1 = lambda b: np.sum(w/2*Wp(b/cs)*(b/cs)**(2-th)*L/cs); phi = lambda b: np.sign(b)*phi1(abs(b)); psi = lambda a: np.sign(a)*abs(a)**(A-1)
bb = np.exp(np.linspace(-9, 9, 7)); ph = np.array([phi(b) for b in bb])
print('(2) G_0>0: %s; local exponents of phi: %s (Lemma 3.1: %.2f at 0, %.2f at infinity)' % (bool((L > 0).all()), np.round(np.diff(np.log(ph))/np.diff(np.log(bb)), 3), A-0.9-1, A-1.5-1))
S1 = lambda a, b: 0.5*(psi(a)*phi(b)+phi(a)*psi(b))
def T1(a, b, n=4000000, reps=12):
    out = []; k = lambda r: r**(-s-1); g = 2-th; p = 0.9
    for _ in range(reps):                       # z'=(b/a)y'+v; area^2=a^2|v|^2+(y'^v)^2
        r = np.sqrt(rng.random(n)**(-1/p)-1); al = 2*np.pi*rng.random(n); y = np.stack([r*np.cos(al), r*np.sin(al)]); dens = p*(1+r*r)**(-p-1)/np.pi
        t = rng.random(n); rv = (t/(1-t))**(1/g); be = 2*np.pi*rng.random(n); v = np.stack([rv*np.cos(be), rv*np.sin(be)]); dens = dens*g*rv**(g-1)/(1+rv**g)**2/(2*np.pi*rv)
        Y = np.vstack([np.full(n, a), y]); Z = np.vstack([np.full(n, b), (b/a)*y+v]); U = Y-Z; nY, nZ, nU = (np.sqrt((V**2).sum(0)) for V in (Y, Z, U))
        yz, yu, zu = (Y*Z).sum(0), (Y*U).sum(0), (Z*U).sum(0); f = lambda r: Wp(r)/r
        T = 0.5*(yz*(k(nY)*f(nZ)+f(nY)*k(nZ))+yu*(k(nY)*f(nU)+f(nY)*k(nU))-zu*(k(nZ)*f(nU)+f(nZ)*k(nU)))
        out.append(np.mean(T*np.sqrt(a*a*rv*rv+(y[0]*v[1]-y[1]*v[0])**2)**(-th)/dens))
    return np.mean(out), np.std(out)/np.sqrt(reps)
for a, b in ((1., 2.5), (1., -1.5), (0.7, 1.2)):
    m, e = T1(a, b); print('(3) a=%.1f b=%.1f: Monte Carlo %.3f +- %.3f, formula %.3f' % (a, b, m, e, S1(a, b)+S1(-a, b-a)+S1(-b, a-b)), flush=True)

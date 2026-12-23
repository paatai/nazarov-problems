"""Curated by Paata Ivanisvili
Tests for Corollaries 4 and 5.  Evidence only.
(1) Corollary 5, d = 1: the inequality is the sharp Hardy-Littlewood-Sobolev inequality on the line; compare the constant with Lieb's.
(2) Corollary 5, d = 2, k = 1 (Radon transform): equality for (1+|y|^2)^{-1}, strict inequality for a Gaussian.
(3) Lemma 6 for a Gaussian: Phi = T_p H.   (4) Corollary 4(a), n = 2, p = 1: square, L-shaped set and disc of the same area."""
from mpmath import mp, mpf, gamma, pi, sqrt, quad, inf, exp
import numpy as np
from scipy.special import j1
mp.dps = 20
lam = lambda n,k: pi**(mpf(n)/2-k)*gamma(mpf(k)/2)/gamma((mpf(n)-k)/2)
om = lambda n: 2*pi**(mpf(n)/2)/gamma(mpf(n)/2)
A = lambda n,k: lam(n,k)*om(n)**((2*mpf(k)-n)/n)
for k in (mpf('0.2'), mpf('0.5'), mpf('0.9')):
    c = pi**(mpf(1)/2-k)*gamma(k/2)/gamma((1-k)/2)          # Fourier transform of |r|^{k-1} on R is c |s|^{-k}
    ours = 2**(1-k)*A(2,k)/c; lieb = pi**(k-mpf(1)/2)*gamma((1-k)/2)/gamma(1-k/2)
    print("(1) k =", k, " ours", mp.nstr(ours,12), " Lieb", mp.nstr(lieb,12))
P, Q = mpf(3)/2, 3; C = 2**(1/P)*A(3,1)
L = (2*pi*quad(lambda s: (pi/sqrt(1+s*s))**Q, [-inf,0,inf]))**(mpf(1)/Q); R = C*(2*pi*quad(lambda r: r*(1+r*r)**(-P), [0,inf]))**(1/P)
print("(2) extremal: ", mp.nstr(L,12), mp.nstr(R,12))
L = (2*pi*quad(lambda s: exp(-pi*s*s*Q), [-inf,0,inf]))**(mpf(1)/Q); R = C*(2*pi*quad(lambda r: r*exp(-pi*r*r*P), [0,inf]))**(1/P)
print("(2) Gaussian: ", mp.nstr(L,12), "<", mp.nstr(R,12))
for n,p in ((2,mpf('0.7')),(5,2),(6,3)):
    Phi = quad(lambda r: r**(p-1)*exp(-2*pi*r*r), [0,1,inf]); H = mpf(2)**(-mpf(n)/2)*quad(lambda t: t**(n-p-1)*exp(-pi*t*t/2), [0,1,inf])
    print("(3) n,p =", n, p, " Phi", mp.nstr(Phi,12), " T_p H", mp.nstr(lam(n,p)*H,12))
r = np.linspace(1e-6, 400, 800001); dr = r[1]-r[0]
def rect(a,b,x0,y0,u,v): return 4*a*b*np.sinc(2*a*u)*np.sinc(2*b*v)*np.exp(-2j*np.pi*(x0*u+y0*v))
def value(F, m=180):
    s = 0
    for t in (np.arange(m)+0.5)*np.pi/m: s += (np.sum(np.abs(F(r*np.cos(t), r*np.sin(t)))**2)*dr)**2
    return 2*s*np.pi/m
a = np.sqrt(np.pi)/2; q = np.sqrt(np.pi/3)/2
print("(4) square ", value(lambda u,v: rect(a,a,0,0,u,v)))
print("(4) L-shape", value(lambda u,v: rect(q,q,q,q,u,v)+rect(q,q,-q,q,u,v)+rect(q,q,q,-q,u,v)))
print("(4) disc   ", 2*np.pi*(np.sum((j1(2*np.pi*r)/r)**2)*dr)**2)

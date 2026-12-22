# Curated by Paata Ivanisvili
"""constructor_A4.md, 3.4: check of (3.4)  t(l1,l2)=x0(l1,l2)+x0(l2-l1,l2)-x0(l2-l1,l1)  by direct integration of T_1 for a model function phi
with the behaviour of Lemma 3.1 (kappa_1=0.9 at 0, kappa_2=1.5 at infinity, A=0.55), and the sign of the determinant in 3.5.
T_1(a,b)=S_1(a,b)+S_1(-a,b-a)+S_1(-b,a-b), S_1=(psi(a)phi(b)+phi(a)psi(b))/2.  The region r<r0 near the origin is left out in the direct integral;
its contribution (the same constant for all l1,l2 up to O(r0)) is estimated from the integral over r0/100<r<r0."""
import numpy as np
from scipy.special import gamma
from scipy.integrate import quad
from numpy.polynomial.legendre import leggauss
A, k1, k2 = 0.55, 0.9, 1.5
psi = lambda a: np.sign(a)*np.abs(a)**(A-1)
phi = lambda b: np.sign(b)*np.abs(b)**(A-k1-1)/(1+np.abs(b)**(k2-k1))
S = lambda a, b: 0.5*(psi(a)*phi(b)+phi(a)*psi(b))
T = lambda a, b: S(a, b)+S(-a, b-a)+S(-b, a-b)
cA = gamma(A)*np.sin(np.pi*A/2)
def s(mu):
    f = lambda b: phi(b)*np.sin(mu*b); r = quad(f, 0, 1/mu, limit=500)[0]; h = np.pi/mu
    for j in range(200): r += quad(f, 1/mu+j*h, 1/mu+(j+1)*h)[0]
    return r+0.5*quad(f, 1/mu+200*h, 1/mu+201*h)[0]
def x0(l1, l2): return np.sign(l1)*np.sign(l2)*2*cA*(abs(l1)**-A*s(abs(l2))+abs(l2)**-A*s(abs(l1)))
GX, GW = leggauss(12); F = []; W = []
for u, v in ((0, np.pi/4), (np.pi/4, np.pi/2), (np.pi/2, np.pi)):          # angles; T_1 is singular in the directions 0, pi/4, pi/2 (mod pi)
    g = np.concatenate([[0], np.exp(np.linspace(np.log(1e-9), np.log(0.5), 40))]); g = np.concatenate([g, 1-g[::-1][1:]])*(v-u)+u
    for p, q in zip(g[:-1], g[1:]): F.append((p+q)/2+(q-p)/2*GX); W.append((q-p)/2*GW)
F = np.concatenate(F); W = np.concatenate(W)
def radial(l1, l2, eps, edges):
    out = 0
    for p, q in zip(edges[:-1], edges[1:]):
        for x, w in zip((p+q)/2+(q-p)/2*GX, (q-p)/2*GW):
            a, b = x*np.cos(F), x*np.sin(F); out += w*x*np.exp(-(eps*x)**2)*np.sum(W*T(a, b)*2*np.cos(l1*a-l2*b))
    return out
r0 = 1e-8; m = 2*A-k1                                                     # near the origin the integral over r<r0 is C r0^m
near = radial(0., 0., 0., np.exp(np.linspace(np.log(r0/100), np.log(r0), 20)))/(1-100**-m)
for l1, l2 in ((1., 2.), (1., 3.), (2., 3.), (1., -1.)):
    e = 0.03; d = radial(l1, l2, e, np.concatenate([np.exp(np.linspace(np.log(r0), np.log(0.5), 40)), np.arange(0.75, 6/e, 0.25)]))+near
    print('l1=%.0f l2=%.0f: direct %.5f, formula (3.4) %.5f' % (l1, l2, d, x0(l1, l2)+x0(l2-l1, l2)-x0(l2-l1, l1)), flush=True)
print('x0(1,1)=%.5f x0(2,2)=%.5f x0(1,2)=%.5f, x0(1,1)x0(2,2)-x0(1,2)^2 = %.5f' % (x0(1., 1.), x0(2., 2.), x0(1., 2.), x0(1., 1.)*x0(2., 2.)-x0(1., 2.)**2))

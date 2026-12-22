"""Consistency of (7.4) with the quoted sum-of-squares formula (7.1), for nu=chi mu, mu=H^2 on a plane through x=0 (n=2, u=0 on the plane).
(7.4) gives Q_0(chi mu)=2 intint chi(y)(chi(z)-chi(y))k(y,z), i.e. in log-coordinates (1/pi) int |hat chi~|^2 M(tau) dtau,
   M(tau)=int (cos(tau a)-1) kap(a) da,  kap(a)=(2 pi)^2 e^{2a} kbar(1,e^a),  kbar=angular average of k=2J+q J'-1/q.
(7.1) gives sum_l w_l int b_l |hat chi~|^2 dtau, w_l=sum_m |int_{S^1} Y_lm|^2.
d=4: w_l=2(l+1) for even l, 0 for odd l.   d=3: w_l=(2l+1) pi P_l(0)^2.   d=5: w_l from Gegenbauer C_l^{3/2}.
So sum_l w_l b_l(tau) must equal M(tau)/pi for every tau and every d."""
import warnings
import numpy as np
from scipy.special import ellipk, loggamma, eval_gegenbauer, eval_legendre, gamma
from scipy.integrate import quad
warnings.simplefilter('ignore')
J = lambda q: 2/(np.pi*(1+q))*ellipk(4*q/(1+q)**2)
def dJ(q):
    h = 1e-4*min(q, abs(q-1)); return (J(q-2*h)-8*J(q-h)+8*J(q+h)-J(q+2*h))/(12*h)
def kap(a):
    q = np.exp(a)
    if a < -7:  return (2*np.pi)**2*q*q*(-1/q+2)            # q->0: J=1+q^2/4+...
    if a > 7:   return (2*np.pi)**2*q*q*(-0.25/q**3)         # q->infty: J=1/q+1/(4 q^3)+...
    return (2*np.pi)**2*q*q*(2*J(q)+q*dJ(q)-1/q)
def M(tau):
    f = lambda a: (np.cos(tau*a)-1)*kap(a)
    pts = [-40, -20, -10, -7, -4, -2, -1, -.3, -.05, -1e-6, 1e-6, .05, .3, 1, 2, 4, 7, 10, 20, 40]
    return sum(quad(f, a, b, limit=400)[0] for a, b in zip(pts[:-1], pts[1:]) if not (a < 0 < b))
def b(l, tau, n, d):
    k = np.exp(loggamma((l+n+1j*tau)/2)+loggamma((l-1-1j*tau)/2)-loggamma((l+d-n-1j*tau)/2)-loggamma((l+d+1+1j*tau)/2))
    return np.pi**(d/2-1)*gamma((d+1-n)/2)/gamma((n-1)/2)*tau*k.imag
def w(l, d):
    if l % 2: return 0.0
    if d == 3: return (2*l+1)*np.pi*eval_legendre(l, 0.0)**2
    if d == 4: return 2.0*(l+1)
    lam = (d-2)/2; area = 2*np.pi**(d/2)/gamma(d/2)
    m = 4*(l+8); ph = 2*np.pi*np.arange(m)/m                    # exact for trigonometric polynomials
    return (2*l+d-2)/(d-2)/area*2*np.pi*np.mean(eval_gegenbauer(l, lam, np.cos(ph)))*2*np.pi
for tau in (0.3, 1.0, 2.5, 6.0):
    m = M(tau)/np.pi
    out = []
    for d in (3, 4, 5):
        L = 4000 if d < 5 else 400
        terms = np.array([w(l, d)*b(l, tau, 2, d) for l in range(0, L, 2)])
        out.append("%d: %.5f (last term %.1e)" % (d, terms.sum(), terms[-1]))
    print("tau=%.1f  M(tau)/pi=%.5f   sum w_l b_l for d=" % (tau, m), "; ".join(out))

# Curated by Paata Ivanisvili
"""Numerical check of the kernel beta and of the multiplier formula of Theorem 2.

B_x(y,z) = (pq)^{-s} beta(t,c),  p=|y-x|, q=|z-x|, t=log(p/q), c=cos(angle at x).
(1) the closed form
      beta(t,c) = (s+1) cosh((s+1)t/2) r^{1-s} - 2(s-1) sinh t sinh((s+1)t/2) r^{-1-s} - 2 cosh t,
      r^2 = 2 cosh t - 2c,
    is compared with the three-point definition of B_x at random triples;
(2) betahat_l(tau) = |S^{d-2}| int int cos(tau t) beta(t,cos th) P_l(cos th) sin^{d-2}(th) dth dt
    (P_l = Gegenbauer polynomial, P_l(1)=1), computed by direct quadrature, is compared with
      2 C1 tau Im k_l(tau),   C1 = pi^{d/2} Gamma((d+1-s)/2)/Gamma((s-1)/2).
The quadrature does not use the analytic derivation in the report.
"""
import numpy as np
from numpy.polynomial.legendre import leggauss
from scipy.special import gamma, loggamma, eval_gegenbauer, eval_chebyt

def K(u, s):
    return u/np.linalg.norm(u)**(s+1)

def B(x, y, z, s):
    p = np.linalg.norm(x-y); q = np.linalg.norm(x-z); r = np.linalg.norm(y-z)
    return (p**(-s-1)*(r**(1-s)-q**(1-s)) + q**(-s-1)*(r**(1-s)-p**(1-s))
            + (s-1)*(K(y-x, s)@K(y-z, s) + K(z-x, s)@K(z-y, s)))

def beta(t, r2, s):
    r = np.sqrt(r2)
    return ((s+1)*np.cosh((s+1)*t/2)*r**(1-s)
            - 2*(s-1)*np.sinh(t)*np.sinh((s+1)*t/2)*r**(-1-s) - 2*np.cosh(t))

def P(l, d, c):
    if d == 2:
        return eval_chebyt(l, c)
    lam = (d-2)/2
    return eval_gegenbauer(l, lam, c)/eval_gegenbauer(l, lam, 1.0)

def k(l, s, d, tau):
    i = 1j
    return np.exp(loggamma((l+s+i*tau)/2)+loggamma((l-1-i*tau)/2)
                  - loggamma((l+d-s-i*tau)/2)-loggamma((l+d+1+i*tau)/2))

def formula(l, s, d, tau):
    C1 = np.pi**(d/2)*gamma((d+1-s)/2)/gamma((s-1)/2)
    if tau == 0:
        return 0.0 if l != 1 else 4*C1*gamma((1+s)/2)/(gamma((1+d-s)/2)*gamma((d+2)/2))
    return 2*C1*tau*np.imag(k(l, s, d, tau))

def direct(l, s, d, tau):
    om = 2*np.pi**((d-1)/2)/gamma((d-1)/2)
    f = lambda t, th: (np.cos(tau*t)*beta(t, 4*np.sinh(t/2)**2+4*np.sin(th/2)**2, s)
                       * P(l, d, np.cos(th))*np.sin(th)**(d-2))
    x, w = leggauss(100)
    # polar part u<=1 around (t,th)=(0,0); substitution u=v^4 smooths the factor u^{d-s}
    v = (x+1)/2; m = 4; u = v**m; du = m*v**(m-1)*w/2
    a = (x+1)*np.pi/4; da = w*np.pi/4
    U, Aa = np.meshgrid(u, a, indexing='ij')
    I = (np.outer(du*u, da)*f(U*np.cos(Aa), U*np.sin(Aa))).sum()
    # 0<=t<=1 outside the disc
    t = (x+1)/2
    for ti, wi in zip(np.sin(t*np.pi/2), w/2*np.cos(t*np.pi/2)*np.pi/2):
        lo = np.sqrt(max(0.0, 1-ti*ti)); th = lo+(np.pi-lo)*(x+1)/2
        I += wi*((np.pi-lo)/2*w*f(ti, th)).sum()
    # t>=1 : closed form loses digits for large t (cancellation), so stop at t=18 and use e^{-t} tail
    for lo, hi in [(1, 3), (3, 6), (6, 10)]:
        t = lo+(hi-lo)*(x+1)/2
        th = np.pi*(x+1)/2
        T, TH = np.meshgrid(t, th, indexing='ij')
        I += (np.outer((hi-lo)/2*w, np.pi/2*w)*f(T, TH)).sum()
    # tail t>10: beta = b1(c) e^{-t} + O(e^{-2t}); b1 determined at t=10
    th = np.pi*(x+1)/2
    b1 = beta(10.0, 4*np.sinh(5.0)**2+4*np.sin(th/2)**2, s)*np.exp(10.0)
    ang = (np.pi/2*w*b1*P(l, d, np.cos(th))*np.sin(th)**(d-2)).sum()
    I += ang*np.real(np.exp(-(1+1j*tau)*10.0)/(1+1j*tau))
    return 2*om*I

if __name__ == "__main__":
    rng = np.random.default_rng(3); w = 0
    for _ in range(2000):
        d = rng.integers(2, 7); s = rng.uniform(1.05, d-0.05)
        x, y, z = rng.normal(size=(3, d))
        p = np.linalg.norm(x-y); q = np.linalg.norm(x-z)
        c = (y-x)@(z-x)/(p*q); t = np.log(p/q)
        a = B(x, y, z, s); b = (p*q)**(-s)*beta(t, 2*np.cosh(t)-2*c, s)
        w = max(w, abs(a-b)/(abs(a)+abs(b)+(p*q)**(-s)))
    print("closed form of beta: worst relative difference %.1e" % w)
    worst = 0
    for (d, s) in [(2, 1.3), (3, 1.5), (3, 2.6), (4, 2.0), (5, 3.7), (6, 3.0), (12, 6.0)]:
        for l in (0, 1, 2, 3, 5):
            for tau in (0.0, 0.3, 1.0, 4.0):
                a = direct(l, s, d, tau); b = formula(l, s, d, tau)
                scale = 2*np.pi**(d/2)*gamma((d+1-s)/2)/gamma((s-1)/2)
                err = abs(a-b)/(abs(b)+1e-3*scale*abs(k(l, s, d, 1.0))+1e-12); worst = max(worst, err)
                print("d=%2d s=%.2f l=%d tau=%.1f direct % .9e formula % .9e  rel %.1e" % (d, s, l, tau, a, b, err))
    print("worst relative difference %.1e" % worst)

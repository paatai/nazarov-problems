"""Deterministic checks for the report.
1. 24*4pi*2pi*n^2(n+1)^2 int_0^pi P_n^4 sin = E h_n^2 ;  (E h_n^2 - 576 n^2 log n)/n^2 stays bounded.
2. Lemma 2: max over r in [0, 8m^2+4] of |p_{n,m}(r/n)| >= c/(1+m), and |P_n - main term| (n sin)^{3/2} bounded.
3. Lemma 3: n * sup_{r<=R} |p_{n,m}(r/n) - J_m(r)| bounded, decreasing fast in m.
4. Model functional for the fourth-chaos lemma:  D(x) = |grad f(x)|^4/(n(n+1))^2, nu(T) = 2+2T^2+(3/8)T^4, so b = (8/3)(3/8) = 1:
   Var of the 4th chaos of  n(n+1) int D  minus h_n, divided by n^2, must stay bounded, while each variance is 576 log n.
"""
import numpy as np
from scipy.special import jv, gammaln
from math import pi, log


def leg(n, x):
    p0, p1 = np.ones_like(x), x.copy()
    if n == 0: return p0, 0*x
    for k in range(2, n+1): p0, p1 = p1, ((2*k-1)*x*p1-(k-1)*p0)/k
    return p1, n*(p0-x*p1)/(1-x*x)           # P_n, P_n'


def pnm(n, m, th):
    """normalised associated Legendre function, positive near 0"""
    x, s = np.cos(th), np.sin(th)
    a = np.exp(.5*(gammaln(2*m+1))-m*log(2)-gammaln(m+1)+m*np.log(s))*np.sqrt(2*m+1); b = 0*x
    for l in range(m+1, n+1):
        A = np.sqrt((4*l*l-1)/(l*l-m*m)); B = np.sqrt(((l-1)**2-m*m)/(4*(l-1)**2-1)) if l > m+1 else 0
        a, b = A*(x*a-B*b), a
    return a/np.sqrt(2*n+1)


print("1. E h_n^2")
for n in (2, 5, 10, 20, 40, 80, 160, 640, 2560):
    x, w = np.polynomial.legendre.leggauss(2*n+2) if n <= 700 else np.polynomial.legendre.leggauss(5200)
    P, _ = leg(n, x); E = 24*4*pi*2*pi*(n*(n+1))**2*(w*P**4).sum()
    print("   n=%5d  E h_n^2/n^2 = %10.3f   minus 576 log n = %9.3f" % (n, E/n**2, E/n**2-576*log(n)))

print("2. lower bound for p_{n,m} at some r_m <= 8m^2+4: (1+m)*max;  n=4000")
print("   ", ["%d:%.2f" % (m, (1+m)*np.abs(pnm(4000, m, np.linspace(1e-3, 8*m*m+4, 4000)/4000)).max()) for m in (0, 1, 2, 3, 5, 8, 10)])
for n in (10, 100, 1000):
    th = np.linspace(1/n, pi-1/n, 200001); lam = n+.5
    P, _ = leg(n, np.cos(th)); M = np.sqrt(2/(pi*lam*np.sin(th)))*np.cos(lam*th-pi/4)
    print("    n=%d: sup |P_n-main|(n sin)^{3/2} = %.4f,  sup |P_n|(n sin)^{1/2} = %.4f" % (n, (np.abs(P-M)*(n*np.sin(th))**1.5).max(), (np.abs(P)*(n*np.sin(th))**.5).max()))

print("3. n*sup_{r<=12}|p_{n,m}(r/n)-J_m(r)|")
r = np.linspace(1e-3, 12, 3000)
for n in (50, 200, 800):
    print("    n=%d" % n, ["m=%d: %.3g" % (m, n*np.abs(pnm(n, m, r/n)-jv(m, r)).max()) for m in (0, 1, 4, 8, 16, 32)])

print("4. fourth chaos of n(n+1) int |grad f|^4/(n(n+1))^2 against h_n")
# covariances of (d_theta, d_phi/sin) of f at x and y, at distance t: E[d_i f(x) d_i' f(y)]: radial a = P'cos... , transverse c
for n in (10, 40, 160, 640):
    x, w = np.polynomial.legendre.leggauss(4*n+20); L = n*(n+1.)
    P, dP = leg(n, x); s2 = 1-x*x
    d2P = (2*x*dP-L*P)/s2                                             # Legendre equation
    c = dP/L                                                          # transverse-transverse
    a = (x*dP-s2*d2P)/L                                               # radial-radial (sign: both along the geodesic direction)
    m = -np.sqrt(s2)*dP/np.sqrt(L)                                    # value-radial
    # v = grad f/sqrt(L): N(0, I/2).  |v|^4 4th Wick part = :(v1^2+v2^2)^2:.   E[:|v|^4: :|v'|^4:] with diag cov (a,c), = 24a^4+24c^4+... ; use Wick
    vv = 24*a**4+24*c**4+16*a*a*c*c                                   # E :v1^4: etc: (v1^4+2v1^2v2^2+v2^4)
    hh = 24*P**4; vh = 24*m**4                                        # only the radial component correlates with the value
    A = lambda F: 8*pi**2*L*L*(w*F).sum()/n**2
    print("    n=%4d: Var4(D)/n^2 = %9.2f, Var h/n^2 = %9.2f, Cov/n^2 = %9.2f, Var(difference)/n^2 = %8.3f   (576 log n = %.1f)" % (n, A(vv), A(hh), A(vh), A(vv+hh-2*vh), 576*log(n)))

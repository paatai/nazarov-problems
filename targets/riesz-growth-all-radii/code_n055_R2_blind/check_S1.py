# Curated by Paata Ivanisvili
# Check of (2.2): Funk-Hecke/Fourier transform of k = dist^{-s-1}[cosh((s-3)v/2)-c cosh((s-1)v/2)] against the Gamma formula.
import numpy as np
from math import gamma, pi
from scipy.special import loggamma, eval_gegenbauer

def m_formula(l, xi, d, s):
    h = (s-1)/2; D = (d-s+1)/2; a = l/2; e = xi/2
    c1 = pi**(d/2)*gamma((d+1-s)/2)/gamma((s-1)/2)/(pi*(s-1))
    num = np.exp(loggamma(1-1j*e)) if l == 0 else (-1j*e)*np.exp(loggamma(a-1j*e))
    val = num*np.exp(loggamma(a+h+1j*e)-loggamma(a+D-1j*e)-loggamma(a+D+h+1j*e))
    return c1*val.real

def m_direct(l, xi, d, s):
    area = 2*pi**((d-1)/2)/gamma((d-1)/2)
    x, w = np.polynomial.legendre.leggauss(1500)
    t = 0.5*(x+1); wt = 0.5*w
    phi = pi*t**3; wphi = 3*pi*t**2*wt
    v = 60*t**5; wv = 300*t**4*wt
    V, P = np.meshgrid(v, phi, indexing='ij')
    D2 = 4*np.sinh(V/2)**2+4*np.sin(P/2)**2
    br = -2*np.sinh((s-2)*V/2)*np.sinh(V/2)+2*np.sin(P/2)**2*np.cosh((s-1)*V/2)
    lam = (d-2)/2
    ang = area*np.sin(P)**(d-2)*eval_gegenbauer(l, lam, np.cos(P))/eval_gegenbauer(l, lam, 1.0)
    return 2*np.einsum('i,j,ij->', wv*np.cos(xi*v), wphi, D2**(-(s+1)/2)*br*ang)/(2*pi)

for d, s in ((4, 1.5), (5, 2.5), (8, 5.5), (12, 7.0), (19, 10.5), (24, 13.0)):
    for l in (0, 1, 3):
        for xi in (0.0, 1.0, 5.0):
            A, B = m_direct(l, xi, d, s), m_formula(l, xi, d, s)
            print(d, s, l, xi, '%.6e %.6e  diff/m_0(0) = %.1e' % (A, B, (A-B)/m_formula(0, 0.0, d, s)))
h = D = 4.75
f = lambda e: (loggamma(h+1j*e)-loggamma(1+1j*e)-loggamma(h+D+1j*e)+loggamma(D+1j*e)).imag+pi/2
print('Theta_0(60), hD/60:', f(60.0), h*D/60)

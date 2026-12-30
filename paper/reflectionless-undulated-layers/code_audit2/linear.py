# Curated by Paata Ivanisvili
# Direct force on the undulated layers y = j + (-1)^j eps cos(k x) (weights 1) against E(k, pi), and with a density (-1)^j eps cos against T(k, pi).
import numpy as np
from numpy.polynomial.legendre import leggauss
from scipy.special import kv, gamma, zeta
u0, w0 = leggauss(24)
def grid(L, n):
    e = np.concatenate([[0], np.geomspace(1e-7, 0.05, 40), np.linspace(0.05, L, n)[1:]]); a, b = e[:-1, None], e[1:, None]
    return ((a+b)/2+(b-a)/2*u0).ravel(), ((b-a)/2*w0).ravel()
U, W = grid(400.0, 6000)
def force(k, eps, s, th, dens=False, M=40):
    h = (lambda j, t: 0*t) if dens else (lambda j, t: (-1)**j*eps*np.cos(t)); sg = (lambda j, t: (-1)**j*eps*np.cos(t)) if dens else (lambda j, t: 0*t)
    F = np.zeros(2)
    def K(x, y): r = (x*x+y*y)**(-(s+1)/2); return x*r, y*r
    for m in range(-M, M+1):                       # layer j = -m lies m below
        P = [K(e*U, m+h(0, th)-h(-m, th-e*k*U)) for e in (1, -1)]; Q = [1+sg(-m, th-e*k*U) for e in (1, -1)]
        F += np.array([np.sum(W*(P[0][i]*Q[0]+P[1][i]*Q[1])) for i in (0, 1)])
    return F
def Emul(xi, s, zt=np.pi):
    from mpmath import mp, mpf, besselk, diff, sqrt, pi, gamma as G, quad, inf, cos
    nu = (2-s)/2; phi = lambda v: 2*sqrt(pi)/G((mpf(s)-1)/2)*(2*v/xi)**nu*besselk(nu, xi*v)/(s-1)
    c1 = float(quad(lambda t: (1+t*t)**(-(mpf(s)+1)/2), [-inf, 0, inf])); c2 = float(-2*G(-mpf(s))*cos(pi*s/2))
    E = c2*xi**s+2*sum(float(diff(phi, m, 2))*np.cos(zt*m) for m in range(1, 15))-2*(s-1)*c1*zeta(s)
    ph0 = float(2*sqrt(pi)/G((mpf(s)-1)/2)*G(nu)/2*(2/mpf(xi))**(2*nu)/(s-1)); T = xi*(ph0+2*sum(float(phi(m))*np.cos(zt*m) for m in range(1, 15)))
    return E, T
if __name__ == '__main__':
    s = 1.5
    for k in (1.2, 1.8582471, 2.6):
        e = 1e-3; Fy = (force(k, e, s, 0.0)[1]-force(k, -e, s, 0.0)[1])/(2*e); Fx = (force(k, e, s, np.pi/2, True)[0]-force(k, -e, s, np.pi/2, True)[0])/(2*e)
        E, T = Emul(k, s); print(k, 'F_y/eps', round(Fy, 5), 'E', round(E, 5), '| F_x/eps', round(Fx, 5), 'T', round(T, 5))

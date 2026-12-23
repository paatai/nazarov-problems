"""Condition (A4).  First order in eps:  1-Q(z) = eps*q1(z)+O(eps^2) with
   q1 = n + X^/2 - |L1(z,z)|(1-z) X^ - (1-z)^(-1/2) int_{y0}^z |l(z,t)| (1-t)^(1/2) dt,   X^ = X/(1-z), l = d/deps (L1+L2) at eps=0.
The profile of the paper (delta_*) and, for d=3, profiles w(w-1)^2(w-theta)."""
import numpy as np, sys
from lin import *


def profile(d, delta):
    """delta: coefficients of w^j; returns coefficient lists of beta and betabar"""
    c = [1.0]
    for i in range(len(delta)): c.append(c[-1]*(2*i+1)/(2*i+d-1))
    be = [0.0]+[delta[j]/(1-c[j]) for j in range(1, len(delta))]
    bb = [0.0]+[delta[j]*c[j]/(1-c[j]) for j in range(1, len(delta))]
    return np.array(be), np.array(bb), c


def a_poly(be, s, mu=0.0, lam=0.0):
    A = np.zeros(2*len(be)-1)
    A[0::2] = -be/(s*s*(1+mu))**np.arange(len(be)); A[2] -= lam
    return P.polyint(A)


def q1(d, delta, y0, rho, e=1e-3):
    be, bb, c = profile(d, delta); h = 1-y0; m = (d-2)/2
    a = a_poly(be, y0)
    A = P.polyder(a); Ab = np.array([A[i]*c[i//2] if i % 2 == 0 else 0 for i in range(len(A))])
    L0, Lp, Lm = Lin([1.0], d), Lin(P.polyadd([1.], e*a), d), Lin(P.polyadd([1.], -e*a), d)
    gx, gw = np.polynomial.legendre.leggauss(24); out = []
    for r in rho:
        z = 1-r*h; low = y0-.01
        AA, AAb = P.polyval(z, A), P.polyval(z, Ab)
        Xh = -2*(1+z)*(AA-AAb); n = -2*(1-z*z)*(m*P.polyval(z, P.polyder(A))+(AA-AAb)/z)
        D0 = L0.data(z, low); Dp, Dm = Lp.data(z, low), Lm.data(z, low)
        l1 = abs(D0['L1'](z))
        # int_{y0}^z |l|(1-t)^(1/2) dt, t = 1-v^2
        v0, v1 = np.sqrt(1-z), np.sqrt(h); v = v0+(v1-v0)*(1+gx)/2; t = 1-v*v
        l = ((Dp['L1'](t)+Dp['L2'](t))-(Dm['L1'](t)+Dm['L2'](t)))/(2*e)
        I = np.sum(gw*np.abs(l)*2*v*v)*(v1-v0)/2
        out.append((r, n, Xh, l1*(1-z)*Xh, I/np.sqrt(1-z), n+Xh/2-l1*(1-z)*Xh-I/np.sqrt(1-z), l1, np.max(np.abs(l))/(1-z)))
    return np.array(out)


if __name__ == '__main__':
    rho = np.array([1, .999, .99, .97, .93, .85, .75, .6, .45, .3, .2, .12, .07, .04, .02, .01, 5e-3, 2e-3, 1e-3, 3e-4, 1e-4])
    cases = [(3, [0, -.8, 2.6, -2.8, 1], 'paper d=3'), (5, [0, 0, 1, -2, 1], 'paper d=5'), (6, [0, 0, 1, -2, 1], 'paper d=6')]
    th = .97; cases.append((3, [0, -th, 1+2*th, -(2+th), 1], 'theta=0.97, d=3'))
    for d, delta, name in cases:
        print(name)
        for h in (.1, .03, .01, 3e-3, 1e-3, 3e-4, 1e-4):
            R = q1(d, delta, 1-h, rho)
            i = np.argmin(R[:, 5]/(R[:, 1]+R[:, 2]))
            print('  h=%.0e  min q1/(n+X^) = %+.3f at rho=%.4f   [n=%.2e X^=%.2e, last two terms %.2e %.2e]   |L1(z,z)|<=%.2f  max|l|/(1-z)=%.2f   all z ok: %s'
                  % (h, R[i, 5]/(R[i, 1]+R[i, 2]), R[i, 0], R[i, 1], R[i, 2], R[i, 3], R[i, 4], R[:, 6].max(), R[:, 7].max(), bool((R[:, 5] > 0).all())), flush=True)

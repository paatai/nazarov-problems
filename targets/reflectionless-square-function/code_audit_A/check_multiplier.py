# Curated by Paata Ivanisvili
# (1) (3.1): the Fourier transform of alpha_l, computed by direct quadrature from the kernel (Funk-Hecke integral in dimension d), against -(C_1/(s'-1)) k_l(xi).
# (2) positivity: 0 < theta_l < pi on a large grid (all d <= 60, l <= 60, s <= 3; and 3 < s < d-3 for d <= 11), also kappa -> 0, kappa -> 2, xi -> 0, xi -> infinity.
# (3) uniformity (3.6): min over kappa in (0,kappa_1], xi of beta_l / min(xi^2,|xi|^{-d}) for the case of Theorem 1.
import numpy as np
from math import gamma, pi
from scipy.special import loggamma, eval_gegenbauer
def kl(xi, l, d, s, ka):
    sg = s+ka/2
    return np.exp(loggamma((l+sg+1j*xi)/2)+loggamma((l-1+ka/2-1j*xi)/2)-loggamma((l+d-sg-1j*xi)/2)-loggamma((l+d+1-ka/2+1j*xi)/2))
g, w = np.polynomial.legendre.leggauss(40)
def panels(a, b, lev):     # graded towards a
    pts = [a]+[a+(b-a)*2.0**(-j) for j in range(lev, -1, -1)]; X = []; W = []
    for u, v in zip(pts[:-1], pts[1:]): X.append((u+v)/2+(v-u)/2*g); W.append((v-u)/2*w)
    return np.concatenate(X), np.concatenate(W)
def alpha_hat(xis, l, d, s, ka):
    s1 = s+ka; th, wt = panels(0, pi, 30); lam = (d-2)/2
    P = eval_gegenbauer(l, lam, np.cos(th))/eval_gegenbauer(l, lam, 1.) ; sph = 2*pi**((d-1)/2)/gamma((d-1)/2)
    W = wt*np.sin(th)**(d-2)*P*sph; m1 = 2*np.sin(th/2)**2; tot = 0
    for sign in (1, -1):
        t0, w0 = panels(0, 1, 30); T = [(t0, w0)]+[((2*j+1)/2+g/2, w/2) for j in range(1, 80)]
        for t, wtt in T:
            tt = sign*t; h = np.exp(tt)
            r2 = np.expm1(tt)[:, None]**2+2*h[:, None]*m1[None, :]
            A1 = np.where(tt[:, None] < -.5, np.expm1((1-s1)/2*np.log1p(np.where(tt[:, None] < -.5, h[:, None]**2-2*h[:, None]*(1-m1[None, :]), 0))), r2**((1-s1)/2)-1)
            al = (A1@W)*np.exp(-(1-ka/2)*tt)/(1-s1); tot = tot+(np.exp(-1j*np.outer(xis, tt))*wtt)@al
    return tot
xis = np.array([0.3, 1.1, 2.7])
print('(1) relative error of (3.1), xi = 0.3, 1.1, 2.7')
for d, s, ka in [(3, 1.2, 1.3), (3, 1.3, .2), (3, 1.05, 1.8), (4, 1.6, .9), (5, 2.5, .7), (7, 3.4, 1.1), (3, 1.33, 1.36)]:
    C1 = pi**(d/2)*gamma((d+1-s-ka)/2)/gamma((s+ka-1)/2)
    print('   d=%d s=%.2f kappa=%.2f: ' % (d, s, ka), '  '.join('l=%d %.0e' % (l, np.max(np.abs(alpha_hat(xis, l, d, s, ka)/(-C1/(s+ka-1)*kl(xis, l, d, s, ka))-1))) for l in (0, 1, 2, 3)))
def theta(xi, l, d, s, ka):
    a = (l-1+ka/2)/2; M = (s+1)/2; N = (d+1-s-ka)/2; e = xi/2; A = lambda x: loggamma(x+1j*e).imag
    # continuous argument: loggamma is the analytic branch off (-inf,0]
    return A(a+M)+A(a+N)-A(a)-A(a+M+N)
xi = 10.0**np.linspace(-4, 3, 141); worst = [9, None, 9, None]; cnt = 0
for d in list(range(3, 21))+[25, 30, 40, 60]:
    svals = [1.0001, 1.01, 1.1, 1.2, 4/3, 1.5, 1.8, 2.2, 2.7, 3.0]
    if d <= 11: svals += list(np.arange(3.1, d, .2))
    else: svals += [d-3, d-2.5, d-1.5, d-1.01]
    for s in svals:
        if s >= d: continue
        for ka in (1e-6, .01, .1, .4, .8, 1.2, 1.6, 1.9, 1.999):
            if s+ka >= d: continue
            for l in list(range(0, 12))+[20, 60]:
                th = theta(xi, l, d, s, ka); cnt += 1; q1 = (th*(1+xi)*(1+l)**2/np.minimum(xi, 1)/min(1, (d+1-s-ka)/2)).min(); q2 = ((pi-th)/np.minimum(xi, 1)).min()
                if q1 < worst[0]: worst[0], worst[1] = q1, (d, round(s, 3), ka, l)
                if q2 < worst[2]: worst[2], worst[3] = q2, (d, round(s, 3), ka, l)
print('(2) %d parameter sets: min theta_l (1+xi)(1+l)^2/(min(xi,1) min(1,N)) = %.4f at (d,s,kappa,l)=%s ; min (pi-theta_l)/min(xi,1) = %.5f at %s' % (cnt, worst[0], worst[1], worst[2], worst[3]))
print('(3) d=3, s=1.2, kappa_1=1.5: min over kappa in (0,1.5], xi of beta_l/min(xi^2,xi^-3), l=0..5:')
xi = 10.0**np.linspace(-3, 2.3, 200); res = []
for l in range(6):
    m = 9e9
    for ka in [1e-6, 1e-4, .01, .05]+list(np.linspace(.1, 1.5, 15)):
        d, s = 3, 1.2; c = pi**(d/2-1)*gamma((d+1-s-ka)/2)/(2*(s+ka-1)*gamma((s+ka-1)/2)); b = c*xi*kl(xi, l, d, s, ka).imag
        m = min(m, (b/np.minimum(xi**2, xi**-3.)).min())
    res.append('%.4f' % m)
print('    ', ' '.join(res))

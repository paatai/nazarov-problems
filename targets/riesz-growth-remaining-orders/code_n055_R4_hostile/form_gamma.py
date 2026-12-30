# Curated by Paata Ivanisvili
# Lemma 3.1 of R4: the two spectral formulas for the field |x|^{-gam}x, gam = s-1-2 del, line Re z = m = s-1-del, in dimension D = k+1:
#   form   = (c_0/(2 pi (s-1))) sum int Re[(del - i xi) G_l(m+i xi)] |H(m+i xi)|^2 dxi,   energy = int |x|^{-gam} p dsig = (c_0/(2 pi)) sum int Re G_l |H|^2 dxi,
# against direct quadrature for f = phi(|x|) Y_l(x/|x|).
import numpy as np
from scipy.special import loggamma, gammaln, eval_gegenbauer, roots_legendre
def sphere(n): return 2*np.pi**(n/2)/np.exp(gammaln(n/2))
def phi(r):
    t = (np.asarray(r)-1)/2; o = np.zeros_like(t); i = (t > 0) & (t < 1); o[i] = np.exp(-1/(t[i]*(1-t[i])))*(1+3*t[i]-2.5*t[i]**2); return 50*o
def P(l, D, c): lam = D/2-1; return eval_gegenbauer(l, lam, c)/eval_gegenbauer(l, lam, 1.0)
def direct(D, s, dl, l, n=64, m=260):
    g = s-1-2*dl; x, w = roots_legendre(m); u, wu = (x+1)/2, w/2; th = np.pi*u**4; dth = 4*np.pi*u**3*wu; c = np.cos(th); ang = P(l, D, c)*np.sin(th)**(D-2)*dth
    X, W = roots_legendre(n); q, wq = (X+1)/2, W/2; form = en = 0.
    for i in range(n):
        rho = 2+X[i]
        for sg, L in ((1, 3-rho), (-1, rho-1)):
            for j in range(n):
                v = L*q[j]**3; r = rho+sg*v; jac = W[i]*3*L*q[j]**2*wq[j]*phi(np.array([rho]))[0]*phi(np.array([r]))[0]*(r*rho)**(D-1)
                Dd = (rho-r)**2+4*rho*r*np.sin(th/2)**2
                form += jac*0.5*np.sum((rho**(1-g)*(rho-r*c)+r**(1-g)*(r-rho*c))*Dd**(-(s+1)/2)*ang)*sphere(D-1)
                en += jac*0.5*(rho**-g+r**-g)*np.sum(Dd**((1-s)/2)*ang)*sphere(D-1)
    return form, en
def spectral(D, s, dl, l):
    a, M, N = (l+dl)/2, (s-1)/2, (D-s+1)/2; m = s-1-dl; xi = np.linspace(0, 120, 24001); e = xi/2
    G = np.exp(loggamma(a+M-dl+1j*e)+loggamma(a-1j*e)-loggamma(a+N-1j*e)-loggamma(a+M-dl+N+1j*e))
    X, W = roots_legendre(400); r = 2+X; H2 = abs(np.exp(-1j*np.outer(xi, np.log(r))) @ (phi(r)*r**(D-m-1)*W))**2
    c0 = np.pi**(D/2)*np.exp(gammaln((D+1-s)/2)-gammaln((s-1)/2)); I = lambda y: 2*np.sum((y[1:]+y[:-1])/2*np.diff(xi))
    return c0/(2*np.pi*(s-1))*I(((dl-1j*xi)*G).real*H2), c0/(2*np.pi)*I(G.real*H2)
if __name__ == '__main__':
    for s, dl in ((1.5, 0.05), (2.5, 0.15), (3.0, 0.2), (4.7, 0.1), (10.5, 0.3)):
        D = int(np.floor(s))+2
        for l in (0, 1, 2):
            a, b = direct(D, s, dl, l), spectral(D, s, dl, l)
            print('s = %4.1f, D = %2d, del = %.2f, l = %d: form ratio %.5f, energy ratio %.5f, form/((del/(2(s-1))) energy) = %.3f' % (s, D, dl, l, a[0]/b[0], a[1]/b[1], a[0]/(dl/(2*(s-1))*a[1])), flush=True)

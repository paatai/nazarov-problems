# Curated by Paata Ivanisvili
# Evidence only: Lemma 6.2 (i), (ii), (6.2), (6.3) of n055_H3_blind_reconstruction_2.md for m = 3, 4 and Gaussians v = exp(-|x|^2) (all exact in v).
import numpy as np
from scipy.special import hyp1f1, gamma, factorial
def pot(a, m, r):      # |.|^{-a} * exp(-|z|^2) at |y| = r; returns value and radial derivative
    C = np.pi**(m/2)*gamma((m-a)/2)/gamma(m/2); big = r > 6.; f = np.empty_like(r); g = np.empty_like(r)
    q = r[~big]; f[~big] = C*hyp1f1(a/2, m/2, -q*q); g[~big] = C*(a/m)*hyp1f1(a/2+1, m/2+1, -q*q)*(-2*q)
    Y = r[big]; F = 0*Y; D = 0*Y; c = 1.
    for k in range(12):
        F += c*Y**(-a-2*k); D += c*(-a-2*k)*Y**(-a-2*k-1); c *= (a+2*k)*(a+2*k+2-m)/(4*(k+1))
    f[big] = np.pi**(m/2)*F; g[big] = np.pi**(m/2)*D; return f, g
dt = .05; H = np.exp(np.arange(np.log(1e-4), np.log(1e7), dt)); mu, wm = np.polynomial.legendre.leggauss(48)
def run(m, s, kp):
    s1 = 2*m-s+kp; e1 = 1-(s-s1)/2; area = 2*np.pi**((m-1)/2)/gamma((m-1)/2); W1 = area*wm*(1-mu*mu)**((m-3)/2); S = W1.sum()
    v = lambda r2: np.exp(-r2)
    def parts(x):
        h = H[:, None]; r = np.sqrt(np.maximum(x*x+2*x*h*mu+h*h, 1e-300)); f, g = pot(s-1, m, r); f /= 1-s; g /= 1-s
        f0 = pot(s-1, m, np.array([x]))[0][0]/(1-s); dv = v(r*r)-v(x*x); dw = f-f0; rad = (h*h+x*h*mu)/r*g      # (y-x).grad w(y)
        J = H**(m-s1-1)*dt
        q = np.sum(J*((rad-e1*dw)*dv).dot(W1)); i = kp/2*np.sum(J*dw.dot(W1)); T = H[-1]**(-kp)/kp*S
        K = H**(-kp)*dt; return q, i, np.sum(K*(-dv).dot(W1))+v(x*x)*T, np.sum(K*(dv*dv).dot(W1))+v(x*x)**2*T
    c = [parts(x)[1]/parts(x)[2] for x in (.2, 1.3, 2.)]
    X = np.exp(np.arange(np.log(1e-2), np.log(3e4), .05)); dx = .05*X**m*area*gamma(.5)*gamma((m-1)/2)/gamma(m/2)
    R, wr = np.polynomial.legendre.leggauss(80); R = 3*(R+1); wr = 3*wr*R**(m-1); f, g = pot(s-1, m, R); f /= 1-s; g /= 1-s
    def far(x):      # |x| > 5: v(x) is negligible; coordinates around 0
        d2 = x*x-2*x*R[:, None]*mu+R[:, None]**2; f0 = pot(s-1, m, np.array([x]))[0][0]/(1-s)
        br = (R[:, None]-x*mu)*g[:, None]-e1*(f[:, None]-f0)       # (y-x).grad w(y) = (|y|-x mu) w'(|y|)
        w2 = wr[:, None]*W1; return np.sum(w2*br*d2**(-(s1+1)/2)*v(R*R)[:, None]), 0, 0, np.sum(w2*d2**(-(m+kp)/2)*(v(R*R)**2)[:, None])
    A = np.array([parts(x) if x < 5 else far(x) for x in X]); P = A[:, 0]+c[0]*A[:, 3]
    tail = c[0]*(np.pi/2)**(m/2)*2*np.pi**(m/2)/gamma(m/2)*X[-1]**(-kp)/kp
    VW = pot(s-1, m, X)[1]*pot(s1-1, m, X)[1]/((1-s)*(1-s1)); G = v(X*X)
    print("m=%d s=%.2f kappa'=%.2f s1=%.2f  c8: %.5f %.5f %.5f  min Qt_x/max Qt_x = %.1e" % (m, s, kp, s1, c[0], c[1], c[2], A[:, 0].min()/A[:, 0].max()))
    print("   (6.2): %.6f  %.6f    (6.3): %.6f  %.6f" % (np.sum(VW*G*dx), np.sum(P*G*dx), np.sum(VW*dx), np.sum(P*dx)+tail))
for a in ((3, 3.4, .2), (3, 3.4, .1), (3, 3.8, .3), (3, 3.2, .1), (4, 4.5, .1), (4, 4.3, .15)): run(*a)

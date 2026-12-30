# Curated by Paata Ivanisvili
# Independent check of (2.2) for angular degree l = 0, 1, 2, 3: signed densities f(x) = phi(|x|) Y_l(x/|x|).
# Left side: B(f) = int X.(K*f) f dx = -(s-1)^{-1} int |x|^{1-s} (x.grad w) f dx,  w = |.|^{1-s} * f, computed by direct quadrature
#   w(rho om) = Y_l(om) W(rho),  W(rho) = int phi(r) r^{d-1} k_l(rho, r) dr,  k_l = Funk-Hecke coefficient of (rho^2+r^2-2 rho r c)^{(1-s)/2}.
# Right side: (c_0/(2 pi (s-1))) int b_l(xi) |H(s-1+i xi)|^2 dxi,  H(z) = int phi(r) r^{d-z} dr/r.
# So B = -(s-1)^{-1} int int phi(rho) phi(r) (r rho)^{d-1} rho^{2-s} d_rho k_l(rho, r) dr drho; symmetrized in (r, rho) the kernel is O(|r-rho|^{d-1-s}).
import numpy as np
from scipy.special import loggamma, gammaln, eval_gegenbauer, roots_legendre
def sphere(n): return 2*np.pi**(n/2)/np.exp(gammaln(n/2))          # area of S^{n-1}
def phi(r):                                                       # C^infinity, support [1,3], not symmetric
    t = (np.asarray(r)-1)/2; o = np.zeros_like(t); i = (t > 0) & (t < 1); o[i] = np.exp(-1/(t[i]*(1-t[i])))*(1+3*t[i]-2.5*t[i]**2); return 50*o
def P(l, d, c): lam = d/2-1; return eval_gegenbauer(l, lam, c)/eval_gegenbauer(l, lam, 1.0)
def kern_sym(d, s, l, rho, r, nodes):
    # (1/2)[rho^{2-s} d_rho k_l(rho,r) + r^{2-s} d_r k_l(r,rho)]; angle th in (0,pi), graded substitution th = pi*u^4 against the near-singularity
    u, w = nodes; th = np.pi*u**4; dth = 4*np.pi*u**3*w; c = np.cos(th)
    D = (rho-r)**2 + 4*rho*r*np.sin(th/2)**2
    A = rho**(2-s)*(rho-r*c) + r**(2-s)*(r-rho*c)
    return 0.5*(1-s)*sphere(d-1)*np.sum(A*D**(-(s+1)/2)*P(l, d, c)*np.sin(th)**(d-2)*dth)
def left(d, s, l, n=70, m=260):
    x, w = roots_legendre(m); u, wu = (x+1)/2, w/2
    X, W = roots_legendre(n); tot = 0.
    # rho in (1,3); r = rho + v, v split at 0 with grading v = +-L q^3
    q, wq = (X+1)/2, W/2
    for i in range(n):
        rho = 2+X[i]; wr = W[i]
        for sg, L in ((1, 3-rho), (-1, rho-1)):
            for j in range(n):
                v = L*q[j]**3; r = rho+sg*v; jac = 3*L*q[j]**2*wq[j]
                tot += wr*jac*phi(np.array([rho]))[0]*phi(np.array([r]))[0]*(r*rho)**(d-1)*kern_sym(d, s, l, rho, r, (u, wu))
    return -tot/(s-1)
def right(d, s, l):
    a, M, N = l/2, (s-1)/2, (d-s+1)/2
    xi = np.linspace(1e-6, 120, 24001); e = xi/2
    lg = loggamma(a+M+1j*e)+loggamma(a-1j*e)-loggamma(a+N-1j*e)-loggamma(a+M+N+1j*e)
    b = (-1j*xi*np.exp(lg)).real
    X, W = roots_legendre(400); r = 2+X; f = phi(r)*r**(d-s)*W
    H = np.exp(-1j*np.outer(xi, np.log(r))) @ f
    c0 = np.pi**(d/2)*np.exp(gammaln((d+1-s)/2)-gammaln((s-1)/2))
    y = b*abs(H)**2; I = np.sum((y[1:]+y[:-1])/2*np.diff(xi))*2
    return c0/(2*np.pi*(s-1))*I
if __name__ == '__main__':
    for d, s in ((3, 1.5), (4, 2.5), (5, 3.5), (7, 3.0), (8, 6.5)):
        for l in (0, 1, 3):
            L, R = left(d, s, l), right(d, s, l); print('d = %d, s = %.1f, l = %d: direct %.6g, formula (2.2) %.6g, ratio %.5f' % (d, s, l, L, R, L/R), flush=True)

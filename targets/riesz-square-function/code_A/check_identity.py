# Curated by Paata Ivanisvili
"""Numerical check of the identity of Theorem 2(a) and of the spectral formula (b).

(1) d=2, density rho = exp(-|x|^2) + 0.7 exp(-2|x-b|^2) (two bumps): 
    LHS = int |R^s mu|^2 dmu,  RHS = (1/(2(s-1))) int Q_x dmu(x),
    Q_x = 2 int |X-x|^{-s-1} [U(X)-U(x)-(X-x).grad U(X)] dmu(X),  U = |.|^{1-s} * mu (1F1).
(2) d=3, rho = exp(-|x|^2): Q_x against sum_l int b_l(tau)|M_l(x,tau)|^2 dtau at several x.
"""
import numpy as np
from scipy.special import hyp1f1, gamma, loggamma, eval_legendre
from numpy.polynomial.legendre import leggauss

def pot(r2, s, d, a):
    """U and radial derivative factor for density exp(-a|y|^2): U(x), g with grad U = x*g"""
    C = np.pi**(d/2)*gamma((d+1-s)/2)/gamma(d/2)*a**(-(d+1-s)/2)
    al = (s-1)/2
    U = C*hyp1f1(al, d/2, -a*r2)
    # d/dx_j 1F1(al;d/2;-a|x|^2) = -2 a x_j (al/(d/2)) 1F1(al+1;d/2+1;-a|x|^2)
    g = -2*a*C*(al/(d/2))*hyp1f1(al+1, d/2+1, -a*r2)
    return U, g

def test_2d(s, nx=52, nu=64, na=48):
    d = 2
    b = np.array([1.3, 0.4]); w = [1.0, 0.7]; a = [1.0, 2.0]; cen = [np.zeros(2), b]
    def fields(X):
        rho = 0; U = 0; G = np.zeros_like(X)
        for wi, ai, ci in zip(w, a, cen):
            Y = X - ci; r2 = (Y**2).sum(-1)
            u, g = pot(r2, s, d, ai)
            rho = rho + wi*np.exp(-ai*r2); U = U + wi*u; G = G + wi*g[..., None]*Y
        return rho, U, G
    # outer quadrature: Gauss-Legendre on a box
    t, wt = leggauss(nx); L = 5.0
    gx = 0.5 + L*t; gy = 0.2 + L*t
    XX, YY = np.meshgrid(gx, gy, indexing='ij'); W = np.outer(wt, wt)*L*L
    x = np.stack([XX.ravel(), YY.ravel()], -1); Wx = W.ravel()
    rho, U, G = fields(x)
    LHS = (Wx*rho*(G**2).sum(-1)).sum()/(s-1)**2      # grad U = -(s-1) R
    # inner: X = x + u e, u in (0,umax): integrand u^{d-1-s-1} * O(u^2) ; substitution removes u^{d-s}
    tu, wu = leggauss(nu)
    umax = 11.0
    v = 0.5*(tu+1); m = 3
    u = umax*v**m; du = umax*m*v**(m-1)*0.5*wu
    th = 2*np.pi*np.arange(na)/na
    RHS = 0.0
    keep = rho > 1e-13*rho.max()
    x = x[keep]; Wx = Wx[keep]; rho = rho[keep]; U = U[keep]
    for ui, dui in zip(u, du):
        for t_ in th:
            e = np.array([np.cos(t_), np.sin(t_)])
            X = x + ui*e
            rX, UX, GX = fields(X)
            br = UX - U - ui*(GX@e)
            RHS += dui*(2*np.pi/na)*(Wx*rho*rX*br).sum()*ui**(d-1-s-1)
    RHS = 2*RHS/(2*(s-1))
    return LHS, RHS

def k(l, s, d, tau):
    i = 1j
    return np.exp(loggamma((l+s+i*tau)/2)+loggamma((l-1-i*tau)/2)-loggamma((l+d-s-i*tau)/2)-loggamma((l+d+1+i*tau)/2))

def test_spectral(s, a0, lmax=10):
    d = 3
    # Q_x with x = a0 e_3
    tu, wu = leggauss(200); umax = a0+7.0
    v = 0.5*(tu+1); m = 3
    u = umax*v**m; du = umax*m*v**(m-1)*0.5*wu
    c, wc = leggauss(48)
    R2 = a0**2 + u[:, None]**2 + 2*a0*u[:, None]*c[None, :]
    rho = np.exp(-R2)
    UX, gX = pot(R2, s, d, 1.0); Ux, _ = pot(np.array(a0**2), s, d, 1.0)
    # (X-x).grad U(X) = g(X) (X-x).X = g(X)(u^2 + a0 u c)
    br = UX - Ux - gX*(u[:, None]**2 + a0*u[:, None]*c[None, :])
    Q = 2*2*np.pi*(du[:, None]*wc[None, :]*u[:, None]**(d-1-s-1)*br*rho).sum()
    # spectral side
    C1 = np.pi**(d/2)*gamma((d+1-s)/2)/gamma((s-1)/2)
    # log-uniform grid for the Fourier transform of h_l(t) = e^{(d-s)t} int rho(x+e^t w)Y dw
    t = np.linspace(-40/(d-s)/1.0, np.log(umax), 2401); dt = t[1]-t[0]
    ut = np.exp(t)
    rr = np.exp(-(a0**2 + ut[:, None]**2 + 2*a0*ut[:, None]*c[None, :]))
    tau = np.linspace(-40, 40, 1601); dtau = tau[1]-tau[0]
    tau = tau + 1e-9
    S = 0; parts = []
    E = np.exp(-1j*np.outer(tau, t))
    for l in range(lmax+1):
        Y = np.sqrt((2*l+1)/(4*np.pi))*eval_legendre(l, c)
        h = np.exp((d-s)*t)*2*np.pi*(rr*Y[None, :]*wc[None, :]).sum(1)
        w = np.full_like(t, dt); w[0] = w[-1] = dt/2
        M = E@(h*w)
        b = (C1/np.pi)*tau*np.imag(k(l, s, d, tau))
        val = (b*np.abs(M)**2).sum()*dtau
        parts.append(val); S += val
    return Q, S, parts

def test_radial(s, d=3):
    """identity (a) for rho=exp(-|x|^2) in R^3: both sides reduce to low-dimensional smooth integrals"""
    t, w = leggauss(60); a = 3.0*(t+1); wa = 3.0*w
    U, g = pot(a**2, s, d, 1.0)
    LHS = (wa*4*np.pi*a**2*np.exp(-a**2)*(a*g)**2).sum()/(s-1)**2
    RHS = 0.0
    tu, wu = leggauss(160); c, wc = leggauss(48)
    for ai, wi in zip(a, wa):
        umax = ai+6.5; v = 0.5*(tu+1); m = 3
        u = umax*v**m; du = umax*m*v**(m-1)*0.5*wu
        R2 = ai**2 + u[:, None]**2 + 2*ai*u[:, None]*c[None, :]
        UX, gX = pot(R2, s, d, 1.0); Ux, _ = pot(np.array(ai**2), s, d, 1.0)
        br = UX - Ux - gX*(u[:, None]**2 + ai*u[:, None]*c[None, :])
        Q = 2*2*np.pi*(du[:, None]*wc[None, :]*u[:, None]**(d-1-s-1)*br*np.exp(-R2)).sum()
        RHS += wi*4*np.pi*ai**2*np.exp(-ai**2)*Q
    return LHS, RHS/(2*(s-1))

if __name__ == "__main__":
    for s in (1.4, 2.0, 2.6):
        L, R = test_radial(s)
        print("identity d=3 s=%.2f (Gaussian): LHS %.10f  RHS %.10f  rel.diff %.1e" % (s, L, R, abs(L-R)/L), flush=True)
    for s in (1.3, 1.7):
        L, R = test_2d(s)
        print("identity d=2 s=%.2f : LHS %.8f  RHS %.8f  rel.diff %.1e" % (s, L, R, abs(L-R)/L), flush=True)
    for s in (1.4, 2.0, 2.6):
        for a0 in (0.0, 0.5, 1.2):
            Q, S, parts = test_spectral(s, a0)
            print("spectral d=3 s=%.2f |x|=%.1f : Q_x %.8f  sum %.8f  rel.diff %.1e  min part %.2e" %
                  (s, a0, Q, S, abs(Q-S)/Q, min(parts)), flush=True)

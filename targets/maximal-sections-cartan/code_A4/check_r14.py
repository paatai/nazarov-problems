# Curated by Paata Ivanisvili
# R^14 (m = 4, Sp(3)): formulas of constructor_A4.md in terms of the boundary arc xi(eta), z = xi^2-3 eta^2, against independent quadrature over the 13-dimensional hyperplanes.
# Normalization: Uc = -a_tt(ball)/int z^5 for the unit ball. Predictions:
#  a_tt = -Uc int z^5,  a_te = -Uc int eta z^5,  A_K(q) = Uc/240*15/4 int z^5 (5 xi^2+eta^2),  (P-A)(q) = Uc/240/8 int xi^2 z^4 (xi xi'+eta)^2 (66-9(w^2+2wv+3v^2)),
#  N(e) = max_t a(e,t)-a(e,0) = Uc tau^2/2 int z^5 e^2 + n4 e^4 + ...,  n4 = Uc [7/12 tau^2 int z^5 + 5/4 int z^4((2 eta+tau)^4-16 eta^4)],  tau = -int eta z^5/int z^5.
import numpy as np
from numpy.polynomial import chebyshev as Ch
from numpy.polynomial.legendre import leggauss
from scipy.special import eval_gegenbauer, gammaln
exec(open('../code_A/check_identity.py').read().split("poly = lambda")[0])
m, n = 4, 13; kapn = np.pi**(n/2)/np.exp(gammaln(n/2+1)); g, w = leggauss(400)
yb = np.pi/6*g; zb = 1-4*np.sin(yb)**2; Uc = n*kapn/((zb**5*np.cos(yb)*np.pi/6*w).sum())
r6 = np.sqrt(6)
class Sect:                                              # section function by radial integration in u^perp + t u
    def __init__(s, hh, h1, h2, Q=30):
        D = 100; nd = np.cos(np.pi*(np.arange(D)+.5)/D); a = np.arccos(nd)/3; t = a.copy()
        for _ in range(100): t = t-np.clip((t+np.arctan2(h1(t), hh(t))-a)/(1+(h2(t)*hh(t)-h1(t)**2)/(hh(t)**2+h1(t)**2)), -.05, .05)
        s.co = Ch.chebfit(nd, np.hypot(hh(t), h1(t)), D-1); s.cd = Ch.chebder(s.co); s.data = setup(m, Q)
    def A(s, e, t):
        Y, r2, prod, W = s.data; tau = np.pi/6+e; u = dirs(tau); ev = dirs(tau+np.pi/2)
        b0 = np.cos(3*tau)/r6; b1 = Y*(u*u*ev).sum(); b2 = Y**2*(u*ev*ev).sum()-(u[0]*r2[0]+u[1]*r2[1]+u[2]*r2[2])
        b3 = (Y**3*np.sin(3*tau)-c*Y*(ev[0]*r2[0]+ev[1]*r2[1]+ev[2]*r2[2])+2*c*prod)/r6; r = np.ones_like(Y)
        for _ in range(12):
            R = np.sqrt(t*t+r*r); T = t**3*b0+3*t*t*r*b1+3*t*r*r*b2+r**3*b3; z = np.clip(r6*T/R**3, -1, 1)
            Tr = 3*t*t*b1+6*t*r*b2+3*r*r*b3; zr = r6*(Tr/R**3-3*T*r/R**5); r = r-(R-Ch.chebval(z, s.co))/(r/R-Ch.chebval(z, s.cd)*zr)
        return kapn*(W*r**n).sum()
def test(A_, B_):
    hh = lambda t: 1+A_*np.cos(3*t)-B_*np.cos(6*t); h1 = lambda t: -3*A_*np.sin(3*t)+6*B_*np.sin(6*t); h2 = lambda t: -9*A_*np.cos(3*t)+36*B_*np.cos(6*t)
    th = np.pi/6*(1+g); ww = np.pi/6*w; y = th-np.pi/6; h, hp = hh(th), h1(th); xi = h*np.cos(y)-hp*np.sin(y); eta = h*np.sin(y)+hp*np.cos(y); de = np.cos(y)*(h+h2(th))*ww
    z = xi**2-3*eta**2; v = eta/xi; wn = np.tan(y); I = lambda f: (f*de).sum(); S = I(z**5); tau = -I(eta*z**5)/S
    AK = Uc/64*I(z**5*(5*xi**2+eta**2)); PA = Uc/1920*I(xi**4*z**4*(wn-v)**2*(66-9*(wn*wn+2*wn*v+3*v*v)))
    n2 = Uc*tau**2*S/2; n4 = Uc*(7/12*tau**2*S+5/4*I(z**4*((2*eta+tau)**4-16*eta**4)))
    s = Sect(hh, h1, h2); a00 = s.A(0, 0); d = .02; att = (s.A(0, d)+s.A(0, -d)-2*a00)/d**2; att2 = (s.A(0, d/2)+s.A(0, -d/2)-2*a00)/(d/2)**2; att = (4*att2-att)/3
    ate = lambda d: (s.A(d, d)-s.A(d, -d)-s.A(-d, d)+s.A(-d, -d))/(4*d*d); atee = (4*ate(.01)-ate(.02))/3
    r = [h+hp/np.tan(th-k*np.pi/3) for k in range(3)]; sK = (h+h2(th))*(r[0]*r[1]*r[2])**m; J = np.sin(3*th)**m*ww
    area = 2*np.pi**7/np.exp(gammaln(7)); gam = n*kapn/area; P0 = lambda k: (-1)**(k//2)*np.exp(gammaln((k+1)/2)+gammaln(n/2)-gammaln((n+k)/2))/np.sqrt(np.pi)
    P = sum(area/2*2*gam*P0(3*j)/(n-3*j*(3*j+n-1))*(J*eval_gegenbauer(j, 2, np.cos(3*th))*sK).sum()/(J*eval_gegenbauer(j, 2, np.cos(3*th))**2).sum()*eval_gegenbauer(j, 2, 0.0) for j in range(0, 60, 2))
    print('A=%.3f B=%.3f: A_K(q) %.8f / %.8f | (P-A)(q) %.8f / %.8f | a_tt %.6f / %.6f | a_te %.6f / %.6f' % (A_, B_, AK, a00, PA, P-a00, -Uc*S, att, -Uc*I(eta*z**5), atee))
    NN = []
    for e in (.08, .12, .16):
        t = tau*e
        for _ in range(6):
            dt = 1e-3; f0, fp, fm = s.A(e, t), s.A(e, t+dt), s.A(e, t-dt); t -= ((fp-fm)/(2*dt))/((fp+fm-2*f0)/dt**2)
        NN.append((s.A(e, t)-s.A(e, 0))/e**2)
    E = np.array([.08, .12, .16])**2; cf = np.linalg.solve(np.vander(E, 3, increasing=True), NN); print('     N(e)/e^2: constant %.7f / %.7f,  e^2-coefficient n4 %.5f / %.5f' % (n2, cf[0], n4, cf[1]))
if __name__ == '__main__':
    print('rational coefficients of the weights: see kernel_r14.py'); test(.03, 0); test(.04, .004)

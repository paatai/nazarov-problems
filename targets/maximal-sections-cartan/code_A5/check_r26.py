# Curated by Paata Ivanisvili
# R^26 (m = 8, F_4), numerical, not used in the proof: formulas of constructor_A5.md in terms of the boundary arc against independent quadrature
# over the 25-dimensional hyperplanes, for bodies h_K = 1 + A F - B (2F^2-1).
import numpy as np
from numpy.polynomial import chebyshev as Ch
from numpy.polynomial.legendre import leggauss
from scipy.special import eval_gegenbauer, gammaln
exec(open('../code_A/check_identity.py').read().split("poly = lambda")[0])
m, n = 8, 25; kapn = np.pi**(n/2)/np.exp(gammaln(n/2+1)); g, w = leggauss(400); r6 = np.sqrt(6)
Sden = lambda z, e: 421*z**11+2257.2*z**10*e**2+3168*z**9*e**4
Jden = lambda z, e: e*(386*z**11+1742.4*z**10*e**2+2112*z**9*e**4)
yb = np.pi/6*g; U = n*kapn/(2*(Sden(1-4*np.sin(yb)**2, np.sin(yb))*np.cos(yb)*np.pi/6*w).sum())      # from a_tt = -n kappa_n for the unit ball
class Sect:                                              # section function by radial integration in u^perp + t u
    def __init__(s, hh, h1, h2, Q=20):
        D = 32; nd = np.cos(np.pi*(np.arange(D)+.5)/D); a = np.arccos(nd)/3; t = a.copy()
        for _ in range(100): t = t-np.clip((t+np.arctan2(h1(t), hh(t))-a)/(1+(h2(t)*hh(t)-h1(t)**2)/(hh(t)**2+h1(t)**2)), -.05, .05)
        s.co = Ch.chebfit(nd, np.hypot(hh(t), h1(t)), D-1); s.cd = Ch.chebder(s.co); s.data = setup(m, Q)
    def A(s, e, t):
        Y, r2, prod, W = s.data; tau = np.pi/6+e; u = dirs(tau); ev = dirs(tau+np.pi/2)
        b0 = np.cos(3*tau)/r6; b1 = Y*(u*u*ev).sum(); b2 = Y**2*(u*ev*ev).sum()-(u[0]*r2[0]+u[1]*r2[1]+u[2]*r2[2])
        b3 = (Y**3*np.sin(3*tau)-c*Y*(ev[0]*r2[0]+ev[1]*r2[1]+ev[2]*r2[2])+2*c*prod)/r6; r = np.ones_like(Y)
        for _ in range(8):
            R = np.sqrt(t*t+r*r); T = t**3*b0+3*t*t*r*b1+3*t*r*r*b2+r**3*b3; z = np.clip(r6*T/R**3, -1, 1)
            Tr = 3*t*t*b1+6*t*r*b2+3*r*r*b3; zr = r6*(Tr/R**3-3*T*r/R**5); r = r-(R-Ch.chebval(z, s.co))/(r/R-Ch.chebval(z, s.cd)*zr)
        return kapn*(W*r**n).sum()
def psi(z, e, I):     # coefficient lists in tau of psi_1..psi_4
    M = lambda k, j: I(z**k*e**j); p = [None]+[np.zeros(9) for _ in range(4)]
    p[1][1:3] = -I(Jden(z, e)), -I(Sden(z, e))
    p[2][1:5] = 153*M(11, 1)+33/5*1892*M(10, 3)+176*86*M(9, 5), -157.5*M(11, 0)+33/5*1995*M(10, 2)+176*105*M(9, 4), 33/5*1280*M(10, 1)+176*80*M(9, 3), 33/5*364*M(10, 0)+176*28*M(9, 2)
    q = 44/3; p[3][1:7] = 105/8*50*M(11, 1)+33/4*1204*M(10, 3)-q*33390*M(9, 5), 105/8*13*M(11, 0)+33/4*1407*M(10, 2)-q*48405*M(9, 4), 33/4*1024*M(10, 1)-q*38240*M(9, 3), 33/4*392*M(10, 0)-q*17640*M(9, 2), -q*4704*M(9, 1), -q*560*M(9, 0)
    q = 154/3; p[4][1:7] = 35/16*358*M(11, 1)-231/8*820*M(10, 3)-q*34770*M(9, 5), 35/16*167*M(11, 0)-231/8*759*M(10, 2)-q*50115*M(9, 4), -231/8*256*M(10, 1)-q*39440*M(9, 3), 231/8*28*M(10, 0)-q*18060*M(9, 2), -q*4704*M(9, 1), -q*560*M(9, 0)
    from math import comb
    for i in range(1, 9): p[4][i] += 18480*comb(8, i)*2**(8-i)*M(8, 8-i)
    return [None]+[np.polynomial.Polynomial(x) for x in p[1:]]
def Nk(p):
    S = -p[1].coef[2]; t0 = -(-p[1].coef[1])/(2*S); t1 = p[2].deriv()(t0)/(2*S)
    return S, t0, t1, [p[1](t0), p[2](t0), p[3](t0)+S*t1**2, p[4](t0)+p[3].deriv()(t0)*t1+p[2].deriv(2)(t0)*t1**2/2]
half = lambda v: (16836-21348*v**2+15660*v**4-5292*v**6)/528
gb, wb = leggauss(6)
def B(v, wn): return sum(2*(1-(1+x)/2)*half(v+(1+x)/2*(wn-v))*y/2 for x, y in zip(gb, wb))
def test(A_, B_):
    hh = lambda t: 1+A_*np.cos(3*t)-B_*np.cos(6*t); h1 = lambda t: -3*A_*np.sin(3*t)+6*B_*np.sin(6*t); h2 = lambda t: -9*A_*np.cos(3*t)+36*B_*np.cos(6*t)
    th = np.pi/6*(1+g); ww = np.pi/6*w; y = th-np.pi/6; h, hp = hh(th), h1(th); xi = h*np.cos(y)-hp*np.sin(y); eta = h*np.sin(y)+hp*np.cos(y); de = np.cos(y)*(h+h2(th))*ww
    z = xi**2-3*eta**2; v = eta/xi; wn = np.tan(y); I = lambda f: (f*de).sum(); S, t0, t1, N = Nk(psi(z, eta, I))
    AK = U/16*I(z**9*(539*z**3+5024*z**2*eta**2+15840*z*eta**4+16896*eta**6)); PA = U/2*I(xi**6*z**8*(eta-xi*wn)**2*B(v, wn))
    s = Sect(hh, h1, h2); a00 = s.A(0, 0); d = .02; att = (s.A(0, d)+s.A(0, -d)-2*a00)/d**2; att2 = (s.A(0, d/2)+s.A(0, -d/2)-2*a00)/(d/2)**2; att = (4*att2-att)/3
    ate = lambda d: (s.A(d, d)-s.A(d, -d)-s.A(-d, d)+s.A(-d, -d))/(4*d*d); atee = (4*ate(.01)-ate(.02))/3
    r = [h+hp/np.tan(th-k*np.pi/3) for k in range(3)]; sK = (h+h2(th))*(r[0]*r[1]*r[2])**m; J = np.sin(3*th)**m*ww
    area = 2*np.pi**13/np.exp(gammaln(13)); gam = n*kapn/area; P0 = lambda k: (-1)**(k//2)*np.exp(gammaln((k+1)/2)+gammaln(n/2)-gammaln((n+k)/2))/np.sqrt(np.pi)
    P = sum(area/2*2*gam*P0(3*j)/(n-3*j*(3*j+n-1))*(J*eval_gegenbauer(j, m/2, np.cos(3*th))*sK).sum()/(J*eval_gegenbauer(j, m/2, np.cos(3*th))**2).sum()*eval_gegenbauer(j, m/2, 0.0) for j in range(0, 60, 2))
    print('A=%.3f B=%.3f: A_K(q) %.9f / %.9f | (P-A)(q) %.6e / %.6e | a_tt %.7f / %.7f | a_te %.7f / %.7f' % (A_, B_, AK, a00, PA, P-a00, -2*U*S, att, -U*I(Jden(z, eta)), atee))
    for e in (.1, .15, .2):
        si = np.sin(e)**2; t = t0*np.sin(e)
        for _ in range(6):
            dt = 1e-3; f0, fp, fm = s.A(e, t), s.A(e, t+dt), s.A(e, t-dt); t -= ((fp-fm)/(2*dt))/((fp+fm-2*f0)/dt**2)
        ser = [U*sum(N[k]*si**(k+1) for k in range(q)) for q in (1, 2, 3, 4)]
        print('     eps=%.2f: N = %.6e ; partial sums up to sigma^1..sigma^4: %s' % (e, s.A(e, t)-s.A(e, 0), ' '.join('%.6e' % x for x in ser)))
if __name__ == '__main__':
    test(.015, 0); test(.02, .001)

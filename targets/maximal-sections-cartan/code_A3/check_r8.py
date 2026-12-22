# Curated by Paata Ivanisvili
# Checks for constructor_A3.md (R^8, SU(3) on traceless Hermitian 3x3 matrices). Coordinates in the chamber: x = xi q + eta q', q = diag(1,0,-1)/sqrt2, q' = diag(-1,2,-1)/sqrt6.
# (1) f_*(x) = mean over SU(3) of |<x, g q g*>| = (7 xi + 3 eta^2/xi)/24, and d^2/de^2 of f^(e) at e = 0 equals 9 f_* - (8/3) xi   (Haar sampling, and exact moments)
# (2) for test bodies: A_K(q), (P_K-A_K)(q), A_tt(q,0), A_te(q,0) from the formulas with z(eta) = xi^2 - 3 eta^2, against independent quadrature over the 7-dimensional hyperplane
import numpy as np
rng = np.random.default_rng(1)
q, q1 = np.diag([1., 0, -1])/np.sqrt(2), np.diag([-1., 2, -1])/np.sqrt(6)
M = 400000
Z = rng.normal(size=(M, 3, 3))+1j*rng.normal(size=(M, 3, 3)); Q, R = np.linalg.qr(Z); d = np.einsum('mii->mi', R); Q = Q*(d/abs(d))[:, None, :]
W = abs(Q)**2                                               # <diag(a), g diag(b) g*> = a^T W b
def f(x, u): return np.abs(np.einsum('i,mij,j->m', np.diag(x), W, np.diag(u)))
for xi, eta in ((1, 0), (1, .3), (.9, -.45)):
    x = xi*q+eta*q1; v = f(x, q); print('f_*(%.2f,%.2f): sampling %.5f +- %.5f, formula %.5f' % (xi, eta, v.mean(), v.std()/M**.5, (7*xi+3*eta**2/xi)/24))
def fe(xi, eta, e):                                          # f^(e)(x) from the alternating sum, u_e = cos e q + sin e q'
    y = np.arctan2(eta, xi); r = np.hypot(xi, eta); s = 0
    for k in range(6):
        ang = k*np.pi/3+(e if k % 2 == 0 else -e); c = np.cos(y-ang); s += (-1)**k*c**3*abs(c)
    return r**4*s/(6*r**3*np.cos(3*y)*np.cos(3*e))
h = 1e-3
for xi, eta in ((1, 0), (1, .3), (.9, -.45)): print('second derivative in e: %.6f, 9 f_* - 8 xi/3 = %.6f' % ((fe(xi, eta, h)-2*fe(xi, eta, 0)+fe(xi, eta, -h))/h**2, 9*(7*xi+3*eta**2/xi)/24-8*xi/3))
e = .2; x = q+.3*q1; u = np.cos(e)*q+np.sin(e)*q1; v = f(x, u); print('f^(0.2)(1,0.3): sampling %.5f +- %.5f, formula %.5f' % (v.mean(), v.std()/M**.5, fe(1, .3, e)))
# (2) bodies h = 1 + A F - B (2F^2-1)
exec(open('../code_A/check_identity.py').read().split("poly = lambda")[0])
from numpy.polynomial import chebyshev as Ch
from numpy.polynomial.legendre import leggauss
from scipy.special import eval_gegenbauer, gammaln
kap7 = np.pi**3.5/np.exp(gammaln(4.5)); CW = 13.125*kap7
def test(A, B):
    hh = lambda t: 1+A*np.cos(3*t)-B*np.cos(6*t); h1 = lambda t: -3*A*np.sin(3*t)+6*B*np.sin(6*t); h2 = lambda t: -9*A*np.cos(3*t)+36*B*np.cos(6*t)
    g, w = leggauss(400); th = np.pi/6*(1+g); w = np.pi/6*w; y = th-np.pi/6
    # boundary point x = h u_th + h' u_th'; coordinates relative to q (angle pi/6)
    xi = hh(th)*np.cos(y)-h1(th)*np.sin(y); eta = hh(th)*np.sin(y)+h1(th)*np.cos(y); ds = (hh(th)+h2(th))*w; deta = np.cos(y)*ds; dxi = -np.sin(y)*ds
    z = xi**2-3*eta**2; half = (xi*dxi+eta*deta)/deta                                    # z'/2 + 4 eta = xi xi' + eta
    AK = CW/6*(z**3*deta).sum(); PA = CW/16*(z**2*half**2*deta).sum(); Att = -CW*(z**2*deta).sum(); Ate = -2*CW*(z**2*eta*deta).sum()
    # independent: quadrature over u^perp, u = u_{pi/6+e}; rho as a function of F
    D = 120; nd = np.cos(np.pi*(np.arange(D)+.5)/D); a = np.arccos(nd)/3; t = a.copy()
    for _ in range(100): t = t-np.clip((t+np.arctan2(h1(t), hh(t))-a)/(1+(h2(t)*hh(t)-h1(t)**2)/(hh(t)**2+h1(t)**2)), -.05, .05)
    co = Ch.chebfit(nd, np.hypot(hh(t), h1(t)), D-1); Rf = lambda F: Ch.chebval(np.clip(F, -1, 1), co); cd = Ch.chebder(co)
    data = setup(2, 44); F, dF, W_ = fields(data, 0.0); AK2 = kap7*(W_*Rf(F)**7).sum()
    n, m = 7, 2; r = [hh(th)+h1(th)/np.tan(th-k*np.pi/3) for k in range(3)]; sK = (hh(th)+h2(th))*(r[0]*r[1]*r[2])**2; J = np.sin(3*th)**2*w; Z_ = J.sum()
    area = 2*np.pi**4/np.exp(gammaln(4)); gam = 7*kap7/area; P0 = lambda k: (-1)**(k//2)*np.exp(gammaln((k+1)/2)+gammaln(n/2)-gammaln((n+k)/2))/np.sqrt(np.pi)
    P = sum(area/2*2*gam*P0(3*j)/(n-3*j*(3*j+n-1))*(J*eval_gegenbauer(j, 1, np.cos(3*th))*sK).sum()/(J*eval_gegenbauer(j, 1, np.cos(3*th))**2).sum()*eval_gegenbauer(j, 1, 0.0) for j in range(0, 80, 2))
    # A_t(u,0) = |C| mean of d_u Phi, Phi = rho^6/6: derivative in s at s = 0
    def At(s): F, dF, W_ = fields(data, s); return 7*kap7*(W_*Rf(F)**5*Ch.chebval(np.clip(F, -1, 1), cd)*dF).sum()
    ds_ = 1e-3; Ats = (At(ds_)-At(-ds_))/(2*ds_)
    print('A=%.3f B=%.3f: A_K(q) %.8f / %.8f | (P-A)(q) %.8f / %.8f | A_te %.6f / %.6f | ratio (A_te^2/|A_tt|)/(9(P-A)) = %.5f (<= 4/9 = 0.44444)' % (A, B, AK, AK2, PA, P-AK2, Ate, -3*Ats, Ate**2/abs(Att)/9/PA))
for A, B in ((.03, 0), (.05, .005), (.1, .02), (0, .01)): test(A, B)
# equality case: arcs of circles centred at (0, lam): z from xi^2 = R^2-(eta-lam)^2
for lam in (.05, .2):
    from scipy.optimize import brentq
    X = lambda e: np.sqrt(1-(e-lam)**2); e1 = brentq(lambda e: X(e)-np.sqrt(3)*e, 0, .9); e0 = brentq(lambda e: X(e)+np.sqrt(3)*e, -.75, 0)
    g, w = leggauss(60); e = (e0+e1)/2+(e1-e0)/2*g; w = w*(e1-e0)/2; z = X(e)**2-3*e**2; half = lam+0*e
    print('circle, centre (0,%.2f): ratio = %.8f' % (lam, 4*(w*z**2*e).sum()**2/(w*z**2).sum()/9/((w*z**2*half**2).sum()/16)))

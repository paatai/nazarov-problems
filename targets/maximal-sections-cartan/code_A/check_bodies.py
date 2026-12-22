# Curated by Paata Ivanisvili
# (1) closed evaluations (E1), (E2) of Lemma 4;  (2) exact identities for a G-invariant convex body that is not close to the ball:
#     int f1 dS_K = (1/n) int rho^n (Delta+n) f1   and   l_m(P_K - A_K) = 0   (A_K: central sections).
import numpy as np
from mpmath import mp, mpf, quad, cos, sin, pi, rf, factorial, gegenbauer, gamma, sqrt
from numpy.polynomial.legendre import leggauss
from scipy.special import eval_gegenbauer, gammaln
exec(open('check_identity.py').read().split("poly = lambda")[0])
mp.dps = 25
for m in (1, 2, 4, 8):
    L = mpf(m)/2; K = lambda i: quad(lambda x: cos(mpf(2)/3*(x-pi/2))*sin(x)**(m-1)*gegenbauer(2*i, L, cos(x)), [0, pi/2, pi]); K0 = K(0); e1 = e2 = 0
    for i in range(1, 6):
        E2 = rf(L, i)*rf(L+.5, i)*rf(mpf(1)/6, i)*rf(mpf(5)/6, i)/(factorial(i)*rf(mpf(1)/2, i)*rf(L+mpf(1)/6, i)*rf(L+mpf(5)/6, i)); e2 = max(e2, abs(K(i)/K0/E2-1))
        c_ = [(-1)**l*rf(L, 2*i-l)*mpf(2)**(2*i-2*l)/(factorial(l)*factorial(2*i-2*l)) for l in range(i+1)]                       # coefficients of s^(2i-2l)
        E1 = sum(c_[l]*rf(-L, i-l)/rf(mpf(1)/2, i-l) for l in range(i+1)); e1 = max(e1, abs(E1/((-1)**i*rf(L, i)/factorial(i)*(rf(L+.5, i)/rf(mpf(1)/2, i))**2)-1))
    print('m=%d: relative error of (E1) %s, (E2) %s' % (m, mp.nstr(e1, 2), mp.nstr(e2, 2)))
from numpy.polynomial import chebyshev as Ch
from scipy.interpolate import CubicSpline
xg, wg = leggauss(400); th = np.pi/6*(1+xg); w = np.pi/6*wg                                                      # theta in (0, pi/3)
def test(A, B):
    h  = lambda t: 1+A*np.cos(3*t)-B*np.cos(6*t)
    h1 = lambda t: -3*A*np.sin(3*t)+6*B*np.sin(6*t)
    h2 = lambda t: -9*A*np.cos(3*t)+36*B*np.cos(6*t)
    r = [h(th)+h1(th)/np.tan(th-k*np.pi/3) for k in range(3)]; r0 = h(th)+h2(th)
    print('body h = 1 + %.3f F - %.3f (2F^2-1): radii of curvature in [%.3f, %.3f]' % (A, B, min(r0.min(), min(x.min() for x in r)), max(r0.max(), max(x.max() for x in r))))
    al = th+np.arctan2(h1(th), h(th)); rho = np.hypot(h(th), h1(th))                                                  # direction angle and length of the boundary point
    # rho as an accurate function of F = cos(3 alpha): solve for the normal angle by Newton at Chebyshev nodes
    D = 120; z = np.cos(np.pi*(np.arange(D)+.5)/D); a = np.arccos(z)/3; t = a.copy()
    for _ in range(100): t = t-np.clip((t+np.arctan2(h1(t), h(t))-a)/(1+(h2(t)*h(t)-h1(t)**2)/(h(t)**2+h1(t)**2)), -.05, .05)
    co = Ch.chebfit(z, np.hypot(h(t), h1(t)), D-1); R = lambda F: Ch.chebval(np.clip(F, -1, 1), co)
    for m in (1, 2, 4):
        n = 3*m+1; J = np.sin(3*th)**m; Z = (w*J).sum(); s_K = r0*(r[0]*r[1]*r[2])**m
        lhs = (w*J*np.cos(th-np.pi/6)*s_K).sum()/Z; rhs = (w*J*R(np.cos(3*th))**n*3*m*np.sin(2*th+np.pi/6)/np.sin(3*th)).sum()/Z/n
        area = 2*np.pi**((n+1)/2)/np.exp(gammaln((n+1)/2)); areaC = 2*np.pi**(n/2)/np.exp(gammaln(n/2)); gam = areaC/area
        P0 = lambda k: (-1)**(k//2)*np.exp(gammaln((k+1)/2)+gammaln(n/2)-gammaln((n+k)/2))/np.sqrt(np.pi)
        data = setup(m, 44); NC = 26; sv = np.cos(np.pi*(np.arange(NC)+.5)/(2*NC)); Psi = []
        for s in sv:
            F, dF, W = fields(data, s); Ak = areaC/n*(W*R(F)**n).sum()
            P = sum(area/2*2*gam*P0(3*j)/(n-3*j*(3*j+n-1))*(w*J*eval_gegenbauer(j, m/2, np.cos(3*th))*s_K).sum()/(w*J*eval_gegenbauer(j, m/2, np.cos(3*th))**2).sum()*eval_gegenbauer(j, m/2, s) for j in range(0, 60, 2))
            Psi.append(P-Ak)
        cf = np.linalg.solve(np.vander(sv**2, NC, increasing=True)[:, :NC], np.array(Psi)) if NC <= 12 else np.linalg.lstsq(np.vander(sv**2, 12, increasing=True), np.array(Psi), rcond=None)[0]
        l = [1.0]
        for k in range(len(cf)-1): l.append(l[-1]*(-m/2+k)/(0.5+k))
        print('m=%d: int f1 dS_K = %.10f, (1/n) int rho^n (Delta+n) f1 = %.10f;  l_m(P_K-A_K) = %.1e, while P_K-A_K runs from %.4f to %.4f' % (m, lhs, rhs, np.dot(l, cf), min(Psi), max(Psi)))
for A, B in ((0.05, 0.005), (0.10, 0.02)): test(A, B)

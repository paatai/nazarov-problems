# Curated by Paata Ivanisvili
# Own test for the remark on C^{1,1} edges: the near potential N(s) = int (1-chi_z) log|gamma(s)-X| phi(X) dX at a jump of the curvature.
# Side D = image of the upper half-plane under F(x) = x + e x^2 log x: boundary = straight for x > 0, curvature about 2 pi e for x < 0.
# phi = normal derivative of a positive harmonic function that is 0 on the edge; phi'' is unbounded near the jump. Claim: N''(0) d/phi(z) stays near m_0.
import numpy as np
from scipy.integrate import quad
import warnings; warnings.filterwarnings('ignore')
e = .15; pi = np.pi; d = .2; cs = .5; xw = .25
lg = lambda x: np.log(abs(x))+(1j*pi if x < 0 else 0)
F = lambda x: x+e*x*x*lg(x) if x else 0.0
F1 = lambda x: 1+2*e*x*lg(x)+e*x if x else 1.0+0j
F2 = lambda x: 2*e*lg(x)+3*e
gx, gw = np.polynomial.legendre.leggauss(60); gx = (gx+1)/2; gw = gw/2
def S(x):                                                              # arclength from the jump
    if x >= 0: return (F(x)).real if x else 0.0
    y = -x*gx**3; return -np.sum(gw*3*gx**2*(-x)*np.abs(1-2*e*y*(np.log(y)+1j*pi)-e*y))
def inv(s):
    x = s
    for _ in range(30):
        dx = (S(x)-s)/abs(F1(x)); x -= dx
        if abs(dx) < 1e-16*max(1, abs(x)) or abs(dx) < 1e-13*abs(x): break
    return x
def chi(r):  y = np.clip((r-cs/2)/(cs/2), 0, 1); return y**3*(10-15*y+6*y*y)
def dchi(r): y = np.clip((r-cs/2)/(cs/2), 0, 1); return 30*y*y*(1-y)**2/(cs/2)
m0 = 2*quad(lambda r: dchi(r)/r, cs/2, cs)[0]
def phi(x, k):  return 1/abs(F1(x))/((x-xw)**2 if k else 1)
def dphi(x, k):                                                        # derivative in arclength
    a = abs(F1(x)); p1 = -(F2(x)*np.conj(F1(x))).real/a**3
    return (p1/(x-xw)**2-2/a/(x-xw)**3 if k else p1)/a
for k in (0, 1):
    for xz in (.05, 1e-2, 1e-3, 1e-4, 1e-5, 1e-6, -1e-6, -1e-5, -1e-4, -1e-3, -1e-2, -.05):
        s0 = S(xz); z = F(xz); g1 = F1(xz)/abs(F1(xz)); kap = (F2(xz)/F1(xz)).imag/abs(F1(xz)); g2 = 1j*kap*g1
        dm = lambda t: (lambda x: (1-chi(abs(t)/d))*dphi(x, k)-dchi(abs(t)/d)*np.sign(t)/d*phi(x, k))(inv(s0+t))
        a = abs(s0); br = sorted({b for b in (a*1e-3, a*.1, a*.5, a*.9, a*.999, a, a*1.001, a*1.1, a*2, a*10, cs*d/2) if b < cs*d})
        I = 0; P = [0]+br+[cs*d]
        for lo, hi in zip(P[:-1], P[1:]): I += quad(lambda u: (dm(-u)-dm(u))/u if u else 0, lo, hi, limit=200, epsabs=1e-9)[0]
        q = lambda t: (lambda X: (g1*g1/(z-X)**2-g2/(z-X)).real)(F(inv(s0+t)))
        Et = sum(quad(lambda t: (1/t**2-q(t))*(1-chi(abs(t)/d))*phi(inv(s0+t), k), lo, hi, limit=200, epsabs=1e-7)[0] for lo, hi in ((-cs*d, -2e-4), (2e-4, cs*d)))
        qmax = max(abs(1/t**2-q(t)) for t in np.concatenate([np.geomspace(3e-4, cs*d, 60), -np.geomspace(3e-4, cs*d, 60)]))
        h = abs(xz)*1e-3; d2 = (dphi(inv(s0+h), k)-dphi(inv(s0-h), k))/(2*h)
        print(f'phi_{k+1} x_z={xz:8.0e} curvature={kap:6.2f}: N"(0) d/phi = {(I+Et)*d/phi(xz,k):7.3f} (m_0 = {m0:.3f}), sup|q_z - t^-2| = {qmax:.2f}, phi\'/phi = {dphi(xz,k)/phi(xz,k):7.2f}, phi"/phi = {d2/phi(xz,k):10.1f}')

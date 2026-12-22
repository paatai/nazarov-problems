# Curated by Paata Ivanisvili
# Blind reconstruction A, test 1: the channel of Section 5 (lower bound in Theorem 1).
# f = G(z)(z - x1 + g1(z))/x1 with |g1| <= kappa on the rectangle; -grad U = z - conj(f'/f), f'/f = (z-s) + J'/J + (1+g1')/(z-x1+g1).
# Checked: the zero, the disc D(a,r0), the flux through the section, |Y| <= 1, |X| >= R for t1 <= t <= t2, the rectangle, the area (Liouville formula against polygon area).
import numpy as np
from math import log, sqrt, pi, exp
from scipy.special import erf
from scipy.integrate import solve_ivp
rng = np.random.default_rng(7)
def run(R, T):
    s = 8*R/T; th = min(1, s)/(1+s); ka = th/70; rho = 2+sqrt(4+2*log(1/ka)); xa = s+rho; x1 = xa+2*R+2*s+4; b = x1-s+rho
    ph = rng.uniform(0, 2*pi, 3); om = rng.uniform(.3, 1.5, 3); amp = rng.dirichlet(np.ones(3))
    def g1(z):  # |g1| <= kappa for |y| <= 2, x <= x1+2 : sums of e^{om (z-x1-2)} e^{i ph}
        e = np.exp(om*(np.asarray(z)[..., None]-x1-2)+1j*ph); return ka*(amp*e).sum(-1), ka*(amp*om*e).sum(-1)
    def J(z):
        w = np.asarray(z)-s; r = sqrt(.5)
        with np.errstate(over='ignore', invalid='ignore'):
            v = .5*(erf(w*r)-erf((w-b)*r)); d = (np.exp(-w*w/2)-np.exp(-(b-w)**2/2))/sqrt(2*pi)
        return v, d
    def field(z):  # -grad U
        h, dh = g1(z); v, d = J(z); return z-np.conj((z-s)+d/v+(1+dh)/(z-x1+h))
    X = np.linspace(xa-2, x1+2, 400); Y = np.linspace(-2, 2, 9); Z = (X[:, None]+1j*Y[None]).ravel()
    v, d = J(Z); eJ = max(abs(v-1).max(), abs(d).max())/ka
    a = x1+0j
    for _ in range(50): h, dh = g1(a); a = a-(a-x1+h)/(1+dh)
    r0 = 1/(4*(1+s)); dd = r0/2
    u = np.exp(2j*pi*np.arange(200)/200); rad = max((np.real(np.conj(u)*field(a+r*u))*r).max() for r in np.geomspace(1e-3*r0, r0, 30))     # r*rdot, must be <= -3/4
    y0 = np.linspace(-dd, dd, 41); p = a-dd+1j*y0; vx = field(p).real; flux = np.trapezoid(vx, y0)
    t1 = R/(.9*s); t2 = t1+1
    rhs = lambda t, q: (lambda w: np.concatenate([w.real, w.imag]))(-field(q[:41]+1j*q[41:]))
    sol = solve_ivp(rhs, (0, t2), np.concatenate([p.real, p.imag]), rtol=1e-9, atol=1e-11, dense_output=True, method='DOP853')
    tt = np.concatenate([np.linspace(0, t1, 200), np.linspace(t1, t2, 201)[1:]]); Q = sol.sol(tt); W = Q[:41]+1j*Q[41:]-a
    mY = abs(W.imag).max(); far = abs(W[:, 199:]).min()/R; left = (W.real.min()+a.real-(xa-1.5)); mono = (np.diff(W.real, axis=1) < 0).all()
    S = W[:, 199:]; poly = np.concatenate([S[:, 0], S[-1, 1:], S[::-1, -1][1:], S[0, ::-1][1:]]); area_p = abs(np.sum(poly.real*np.roll(poly.imag, -1)-np.roll(poly.real, -1)*poly.imag))/2
    larea = log(flux*(1-exp(-2))/2)-2*t1; area = exp(larea) if larea > -600 else 0.
    ok = eJ <= 1 and abs(a-x1) <= ka*(1+1e-9) and rad <= -.75 and flux >= pi/2-1e-3 and mY <= 1 and far >= 1 and left >= 0 and mono and larea >= -T
    return s, eJ, abs(a-x1)/ka, rad, flux, mY, far, left, larea+T, (area_p/area if larea > -25 else None), ok
print('   R      T        s    |J-1|,|J\'|/kap  |a-x1|/kap  r*rdot   flux   max|Y|  min dist/R  margin left  log(area)+T  polygon/formula  all ok')
allok = True
for R in (2, 3, 5, 10, 30, 100, 400):
    for T in sorted({1., 1.5, 3., R**.8, R**1.6, .5*R*R/log(R), R*R/log(R)}):
        if not 1 <= T <= R*R/log(R): continue
        r = run(R, T); allok &= bool(r[-1])
        print('%5d %9.2f %8.3f %12.3f %12.3f %9.3f %8.3f %7.3f %9.3f %12.2f %11.3f %12s   %s' % (R, T, *r[:9], ('%.6f' % r[9]) if r[9] else '-', r[-1]))
print('all inequalities of Section 5 hold in all cases:', allok)

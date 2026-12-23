"""Lemma 3.1, Lemma 3.2 (formula (3.4) against finite differences of the maximal section function), identities at x=1, formulas (5.1),(5.2)."""
import numpy as np
from fractions import Fraction as Fr
from scipy.special import beta as Beta
from lin import *
rng = np.random.default_rng(5)
gx, gw = np.polynomial.legendre.leggauss(60)
print('Lemma 3.1: (1/Gamma(al)) int k(t)(Y-t)^(al-1) eta = k(Y)E(Y) + int varkappa E, E = I^al eta')
for d in (3, 4, 5, 6, 7):
    L = Lin([1, 0, 0, .05], d); m = L.m; al = m+1; y0, Y = .5, .93
    k = lambda t: np.exp(np.sin(3*t))/(1+t)
    vk = L.varkappa(k, Y, y0)
    r = 4                                                   # eta=(t-y0)^r -> E = Gamma(r+1)/Gamma(r+1+al) (t-y0)^(r+al)
    E = lambda t: gamma(r+1)/gamma(r+1+al)*(t-y0)**(r+al)
    a, w = roots_jacobi(40, al-1, r); t = y0+(Y-y0)*(1+a)/2
    lhs = np.sum(w*k(t))*((Y-y0)/2)**(al-1+r+1)/gamma(al)
    s = y0+(Y-y0)*(1+gx)/2
    rhs = k(Y)*E(Y)+np.sum(gw*vk(s)*E(s))*(Y-y0)/2
    print('  d=%d  %.14f %.14f   diagonal: varkappa(Y,Y) = %.8f, -al k\'(Y) = %.8f' % (d, lhs, rhs, vk(Y), -al*(k(Y+1e-6)-k(Y-1e-6))/2e-6))


class ZetaH:
    """H_zeta of (2.1), zeta = r*eta, eta(t) = (t-y0)^6*(polynomial) on [y0,1]; exact primitive by quadrature"""
    def __init__(self, coef, d, y0, r, pol):
        self.b, self.d, self.y0, self.r, self.pol = PolyH(coef), d, y0, r, np.asarray(pol, float)

    def eta(self, t): return np.where(t > self.y0, np.maximum(t-self.y0, 0)**6*P.polyval(t, self.pol), 0)
    def deta(self, t):
        s = np.maximum(t-self.y0, 0); return 6*s**5*P.polyval(t, self.pol)+s**6*P.polyval(t, P.polyder(self.pol))

    def pp(self, y):
        """p_zeta and derivative"""
        y = np.asarray(y, float); a = np.abs(y); sg = np.sign(y)
        p1 = pqX(self.b, y)[0]; dp1 = -y*self.b.d2H(y); n = self.d-1
        th = p1**n+self.r*sg*self.eta(a)
        dth = n*p1**(n-1)*dp1+self.r*self.deta(a)
        p = th**(1/n)
        return p, dth/(n*p**(n-1)), p1

    def H(self, y):
        y = np.atleast_1d(np.asarray(y, float)); out = self.b.H(y).copy()
        i = np.abs(y) > self.y0
        if i.any():
            yy = y[i]; a = np.abs(yy); sg = np.sign(yy)
            t = self.y0+(a-self.y0)[:, None]*(1+gx)/2
            p, dp, p1 = self.pp(sg[:, None]*t)
            out[i] -= yy*sg*((p-p1)/t**2@gw)*(a-self.y0)/2
        return out

    def dH(self, y):
        y = np.atleast_1d(np.asarray(y, float))
        out = self.b.dH(y).copy(); i = np.abs(y) > self.y0
        if i.any(): out[i] = (self.H(y[i])-self.pp(y[i])[0])/y[i]
        return out

    def d2H(self, y):
        y = np.atleast_1d(np.asarray(y, float))
        out = self.b.d2H(y).copy(); i = np.abs(y) > self.y0
        if i.any(): out[i] = -self.pp(y[i])[1]/y[i]
        return out


print('Lemma 3.2: derivative of zeta -> max section, finite differences against formula (3.4)')
H1 = np.array([1, 0, .02, -.10, 0, .05, 0, .02])
pol = np.array([1., -2., 1.5]); y0 = .45
for d in (3, 4, 5, 6, 7):
    L = Lin(H1, d); m = L.m
    for x in (.45, .75, .97, 1.0):
        e = 2e-3
        def Mz(r):
            S = Section(ZetaH(H1, d, y0, r, pol), d, 240 if d == 3 else 160)
            return np.asarray(S.A(x, S.tau(x)) if x < 1 else S.A(1.0, 0.0)).item()
        num = (8*(Mz(e)-Mz(-e))-(Mz(2*e)-Mz(-2*e)))/(12*e)
        tau, yp, ym = L.at_x(x) if x < 1 else (0., 1., 1.)
        kp, km = L.side(x, tau, 1, yp), L.side(x, tau, -1, ym)
        # E = I^(m+1) eta, eta = (t-y0)^6 pol(t), expand pol around y0
        po = P.polyval(0, pol); cc = [P.polyval(y0, P.polyder(pol, j))/gamma(j+1) if j else P.polyval(y0, pol) for j in range(3)]
        E = lambda t: sum(cc[j]*gamma(7+j)/gamma(8+j+m)*np.maximum(t-y0, 0)**(7+j+m) for j in range(3))
        def part(k, Y):
            vk = L.varkappa(k, Y, y0); s = y0+(Y-y0)*(1+gx)/2
            return k(Y)[0]*E(Y)+np.sum(gw*vk(s)*E(s))*(Y-y0)/2
        th = 2*m*kappa(d)*x**((3-d)/2)*(-part(kp, yp)+part(km, ym))
        print('  d=%d x=%.2f  y+=%.4f y-=%.4f   %.10e  %.10e' % (d, x, yp, ym, num, th))
print('k_pm at the end point: definition against (3.1); identities at x=1: nu(1)-1, max |(L1+L2)(1,t)|')
for d in (3, 5, 6, 7):
    L = Lin(H1, d); x = .7; tau, yp, ym = L.at_x(x)
    D1 = L.data(1.0, .5); t = np.linspace(.5, 1, 51)
    print('  d=%d' % d, '%.2e %.2e' % (L.side(x, tau, 1, yp)(yp)[0]/L.kend(x, tau, 1, yp)-1, L.side(x, tau, -1, ym)(ym)[0]/L.kend(x, tau, -1, ym)-1),
          '| %.1e %.1e (size of L1: %.2f)' % (D1['nu']-1, np.max(np.abs(D1['L1'](t)+D1['L2'](t))), np.max(np.abs(D1['L1'](t)))))
print('first order formulas (5.1), (5.2): symmetric quotients in eps')
a = np.array([0, .7, 0, -1.1, 0, .4, 0, .9]); A = P.polyder(a)
for d in (3, 5, 6, 7):
    m = (d-2)/2
    cj = [np.prod([(2*i+1)/(2*i+d-1) for i in range(j)]) for j in range(8)]
    Ab = np.array([A[i]*cj[i//2] if i % 2 == 0 else 0 for i in range(len(A))])
    for z in (.6, .85):
        e = 1e-3; r = []
        for s in (e, -e):
            L = Lin(P.polyadd([1.], s*a), d); D = L.data(z, .5); r.append((D['T'], D['nu']))
        X0 = -2*(1-z*z)*(P.polyval(z, A)-P.polyval(z, Ab))
        n0 = -2*(1-z*z)*(m*P.polyval(z, P.polyder(A))+(P.polyval(z, A)-P.polyval(z, Ab))/z)
        print('  d=%d z=%.2f  X0: %.7f %.7f   n0: %.7f %.7f' % (d, z, (r[0][0]-r[1][0])/(2*e), X0, (r[0][1]-r[1][1])/(2*e), n0))
print('sigma_d in exact arithmetic')


def sigma(d, delta):
    c = [Fr(1)]
    for i in range(len(delta)): c.append(c[-1]*Fr(2*i+1, 2*i+d-1))
    return sum(j*Fr(dj)*c[j]/(1-c[j]) for j, dj in enumerate(delta) if j)


d3 = [0, Fr(-4, 5), Fr(13, 5), Fr(-14, 5), 1]; d5 = [0, 0, 1, -2, 1]
print('  d=3:', sigma(3, d3), '= 184/25575:', sigma(3, d3) == Fr(184, 25575))
ok = True
for d in range(5, 60):
    D = d-1; f = Fr(6*D*(D-3)*(D+1)*(D+2)*(D+5), (D-1)*(D+3)*(D+7)*(D*D+7*D+15)*(D*D+6*D+15))
    ok &= (sigma(d, d5) == f and f > 0)
print('  formula (5.3) for d=5..59:', ok, ' sigma_5..8 =', [round(float(sigma(d, d5)), 6) for d in (5, 6, 7, 8)])
print('  d=4: sigma for delta = w^k (w-1)^2, k=1..6:', [str(sigma(4, [0]*k+[1, -2, 1])) for k in range(1, 7)])
print('  d=3: sigma for delta = w^k (w-1)^2, k=1..4:', [str(sigma(3, [0]*k+[1, -2, 1])) for k in range(1, 5)])
